"""Fakty i źródła filmu o Nintendo (jedno miejsce: stąd biorą je FAKTY.md i projekt w Studio).

Status: VERIFIED — co najmniej dwa niezależne źródła albo wypowiedź samego uczestnika u wydawcy;
UNVERIFIED — tylko źródła wtórne albo rozbieżne: lektor mówi to z zastrzeżeniem albo fakt czeka na potwierdzenie przed nagraniem;
DISPUTED — legenda, w filmie tylko jako legenda.
Sprawdzone 21.12.2026. Źródła z OTWARTE przeczytane wprost (strona pobrana i przeszukana); reszta z treści podanej przez wyszukiwarkę.
"""

ZRODLA = {  # id: (tytuł, autor albo wydawca, rodzaj, adres)
    "src_kotaku_yakuza": ("The Nintendo They've Tried to Forget: Gambling, Gangsters and Love Hotels", "Brian Ashcraft, Kotaku, 2011; za: F. Gorges, I. Yamazaki, The History of Nintendo", "książka przez prasę, relacja Yokoia", "https://kotaku.com/the-nintendo-theyve-tried-to-forget-gambling-gangster-5784314"),
    "src_vice_yokoi": ("How Gunpei Yokoi Reinvented Nintendo", "Vice; za autobiografią Yokoia z 1997 r.", "relacja człowieka", "https://www.vice.com/en/article/how-gunpei-yokoi-reinvented-nintendo/"),
    "src_beforemario": ("Nintendo Ultra Hand (1966)", "Erik Voskuil, Before Mario", "archiwum kolekcjonera", "https://blog.beforemario.com/2011/03/nintendo-ultra-hand-1966.html"),
    "src_automaton": ("Nintendo love hotel urban myth", "Automaton", "prasa", "https://automaton-media.com/en/news/nintendos-rare-commercial-only-famicom-model-found-in-fully-working-condition-in-a-japanese-love-hotel-rekindling-the-nintendo-love-hotel-urban-myth/"),
    "src_inc": ("Nintendo Used to Operate a Taxi Company, and Allegedly a Love Hotel", "Inc.", "prasa", "https://www.inc.com/sarah-sicard/nintendo-used-to-operate-a-taxi-company-and-allegedly-a-love-hotel/91109471"),
    "src_toyokeizai": ("Historia Nintendo sprzed gier (po japońsku)", "Toyo Keizai Online", "prasa japońska", "https://toyokeizai.net/articles/-/865526"),
    "src_shashi": ("Nintendo, 7974: historia spółki (po japońsku)", "the-shashi", "historia spółki ze sprawozdań", "https://the-shashi.com/tse/7974/"),
    "src_nin_history": ("Company History", "Nintendo, historia firmy", "dokument spółki", "https://www.nintendo.co.jp/corporate/en/history/index.html"),
    "src_wiki_history": ("History of Nintendo", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/History_of_Nintendo"),
    "src_laser_jp": ("Tajemnice Laser Clay: streszczenie wykładu Isao Yamazakiego (po japońsku)", "michsuzuki, 2016", "relacja badacza", "https://michsuzuki.hatenablog.com/entry/2016/04/17/202031"),
    "src_atwiki": ("Laser Clay (1973), po japońsku", "atwiki, archiwum zaginionych mediów", "archiwum", "https://w.atwiki.jp/lostmediatranslation/pages/104.html"),
    "src_why_left": ("Gunpei Yokoi Reveals the Reason He Left Nintendo", "Siliconera; za esejem Yokoia w Bungeishunju, 1996", "relacja człowieka", "https://www.siliconera.com/gunpei-yokoi-reveals-reason-left-nintendo/"),
    "src_iwata_nsmb": ("Iwata Asks: New Super Mario Bros. Wii, Volume 1", "Nintendo; Satoru Iwata rozmawia z Shigeru Miyamoto", "relacja człowieka", "https://iwataasks.nintendo.com/interviews/wii/nsmb/0/0/"),
    "src_nin_classic": ("Nintendo Classic Mini: NES special interview, Volume 1: Donkey Kong", "Nintendo, 2016; rozmowa z Shigeru Miyamoto", "relacja człowieka", "https://www.nintendo.com/en-gb/News/2016/November/Nintendo-Classic-Mini-NES-special-interview-Volume-1-Donkey-Kong-1160048.html"),
    "src_avclub": ("Why Radar Scope Is One of the Most Important Failures in Gaming History", "AV Club", "prasa", "https://www.avclub.com/nintensive-care-why-radar-scope-is-one-of-the-most-important-failures-in-gaming-history"),
    "src_wiki_radar": ("Radar Scope", "Wikipedia (mapa do źródeł: D. Sheff, S. Kent)", "encyklopedia", "https://en.wikipedia.org/wiki/Radar_Scope"),
    "src_ikegami": ("Meet Ikegami Tsushinki, the Donkey Kong Developer That Sued Nintendo", "Time Extension", "prasa branżowa", "https://www.timeextension.com/features/flashback-meet-ikegami-tsushinki-the-donkey-kong-developer-that-sued-nintendo-and-won"),
    "src_seattletimes": ("Mario Segale, developer who inspired Nintendo's Super Mario, dies at 84", "The Seattle Times, 2018", "gazeta", "https://www.seattletimes.com/nation-world/mario-segale-developer-who-inspired-nintendos-super-mario-dies-at-84/"),
    "src_npr_miyamoto": ("The Legendary Mr. Miyamoto, Father of Mario and Donkey Kong", "NPR, 2015; rozmowa z Shigeru Miyamoto", "relacja człowieka", "https://www.npr.org/sections/alltechconsidered/2015/06/19/415456813/the-legendary-mr-miyamoto-father-of-mario-and-donkey-kong"),
    "src_wiki_segale": ("Mario Segale", "Wikipedia (mapa do źródeł: Don James, 2012 i 2018)", "encyklopedia", "https://en.wikipedia.org/wiki/Mario_Segale"),
    "src_stanford": ("Does Your Business Hire Enough Unusual Suspects?", "Stanford Graduate School of Business", "uczelnia, wtórne", "https://www.gsb.stanford.edu/insights/ori-brafman-does-your-business-hire-enough-unusual-suspects"),
    "src_nvm_dpad": ("Donkey Kong Game & Watch", "National Videogame Museum", "muzeum", "https://thenvm.org/objects/donkey-kong-game-watch/"),
    "src_ir": ("Dedicated Video Game Sales Units", "Nintendo, relacje inwestorskie", "dokument spółki", "https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html"),
    "src_kotaku_death": ("The Father of the Game Boy Was Not Killed by Yakuza", "Kotaku", "prasa", "https://kotaku.com/the-father-of-the-game-boy-was-not-killed-by-yakuza-5789740"),
    "src_smithsonian_y": ("Former Nintendo President Hiroshi Yamauchi Dies at 85", "Smithsonian Magazine, 2013", "magazyn", "https://www.smithsonianmag.com/smart-news/game-over-former-nintendo-president-hiroshi-yamauchi-dies-at-85-9619285/"),
    "src_fortune93": ("Why Nintendo Rules: recenzja książki D. Sheffa Game Over", "Fortune, 1993", "magazyn z epoki", "https://fortune.com/article/why-nintendo-rules-game-over-book/"),
    "src_museum": ("Nintendo Museum", "nippon.com", "prasa", "https://www.nippon.com/en/guide-to-japan/gu900287/"),
    "src_soranews": ("Nintendo to convert former Kyoto factory into museum", "SoraNews24, 2021", "prasa", "https://soranews24.com/2021/06/02/nintendo-to-convert-former-kyoto-factory-into-museum-of-the-companys-history/"),
    "src_bunshun": ("Dlaczego odszedłem z Nintendo (私はなぜ任天堂を辞めたか)", "Gunpei Yokoi, Bungeishunju, listopad 1996; przedruk Bunshun Online", "relacja człowieka, pierwotne", "https://bunshun.jp/articles/-/6659"),
    "src_iwata_jp": ("Iwata Asks: New Super Mario Bros. Wii, tom 1, oryginał japoński (社長が訊く)", "Nintendo, wersja japońska; Satoru Iwata rozmawia z Shigeru Miyamoto", "relacja człowieka, pierwotne", "https://www.nintendo.co.jp/wii/interview/smnj/vol1/index.html"),
    "src_makino": ("Nintendo Nostalgia: Gunpei Yokoi i jego czasy (任天堂ノスタルジー)", "Takefumi Makino, Kadokawa; fragment w księgarni BookLive", "książka o Yokoiu", "https://booklive.jp/product/index/title_id/319899/vol_no/001"),
    "src_nikkei": ("Jak Nintendo potknęło się o obce branże (po japońsku)", "Nikkei Business, 2022; Isao Yamazaki", "prasa gospodarcza, badacz historii firmy", "https://business.nikkei.com/atcl/plus/00003/033100016/"),
    "src_gw_jp": ("Iwata Asks: Game & Watch, oryginał japoński (社長が訊く)", "Nintendo, wersja japońska; rozmowa z dawnymi konstruktorami", "relacja ludzi, pierwotne", "https://www.nintendo.co.jp/n10/interview/game_and_watch/vol1/index2.html"),
    "src_nico_gw": ("Jak powstało Game & Watch (po japońsku)", "Niconico News", "prasa japońska", "https://news.nicovideo.jp/watch/nw4035903"),
    "src_gamedev_dk": ("The Secret History of Donkey Kong", "Game Developer", "prasa branżowa", "https://www.gamedeveloper.com/business/the-secret-history-of-i-donkey-kong-i-"),
    "src_wiki_dk_jp": ("Donkey Kong (po japońsku)", "Wikipedia japońska (mapa do źródeł)", "encyklopedia", "https://ja.wikipedia.org/wiki/ドンキーコング"),
}

OTWARTE = ("src_iwata_jp", "src_gw_jp", "src_bunshun", "src_makino", "src_nikkei")  # przeczytane wprost 21.12.2026

V, U, D = "VERIFIED", "UNVERIFIED", "DISPUTED"
FAKTY = [  # (id, ujęcia, twierdzenie, źródła, status, uwaga i jak mówi to lektor)
    ("karty_1889", "plan_nora", "Od 1889 r. firma robiła karty hanafuda ręcznie; najlepszymi klientami byli hazardziści.", ["src_kotaku_yakuza", "src_shashi"], V, "„Ręcznie malowane” się nie potwierdza: były drukowane z klocka i barwione. Lektor mówi „handmade”."),
    ("nowa_talia", "plan_talia", "Zawodowcy otwierali nową talię na każdą grę.", ["src_kotaku_yakuza", "src_inc"], V, "Kilka źródeł wtórnych, zgodnych ze sobą."),
    ("yakuza_1965", "tylko A, B i C: gang_brama, gang_karty, gang_yokoi", "Yokoi opowiadał, że do Nintendo wpadali groźnie wyglądający ludzie z szulerni i obwiniali karty firmy.", ["src_makino", "src_kotaku_yakuza"], V, "Pewne jest tyle, że Yokoi tak opowiadał: książka podaje jego słowa. Czy tak było, nie wiadomo, bo sam autor pisze, że mogło to być ubarwienie. Słowo „yakuza” nie pada u Yokoia, tylko w Kotaku. Wycięte ze szkicu D decyzją reżysera (21.12.2026). W szkicu A to nadal hak bez zastrzeżenia, więc A w tej postaci odpada."),
    ("klej", "d_klej", "Karty się rozklejały; Yokoi znalazł przyczynę w mieszadle kleju i narysował nowe łopatki.", ["src_makino"], V, "Słowa Yokoia w książce; autor uważa kłopoty z produkcją za prawdziwe. Pierwsza naprawa konserwatora w filmie."),
    ("elektryk", "d_start, plan_zasiew, reka_dyplom, reka_warsztat, yo_stol", "Yokoi sądził, że przyjęto go, bo nowe przepisy wymagały w firmie elektryka z uprawnieniami; pracy miał tak mało, że zaczął robić zabawki.", ["src_bunshun", "src_nikkei"], V, "Jego własne słowa. Najlepsze potwierdzenie idei filmu: nikt na niego nie liczył."),
    ("mala_fabryka", "d_mala", "W 1956 r. Yamauchi zwiedził U.S. Playing Card, największą firmę karcianą świata, i rozczarowała go jej skala; potem szukał innych branż.", ["src_nikkei"], V, "Zastępuje cztery ujęcia o kartach i tłumaczy, skąd taksówki i ryż."),
    ("yamauchi_22", "plan_rodzina, c_prezes (nie ma w D)", "Hiroshi Yamauchi przejął firmę w 1949 r., mając 22 lata, i odszedł w 2002 r.", ["src_smithsonian_y", "src_shashi"], V, ""),
    ("disney", "plan_rodziny (nie ma w D)", "Karty z postaciami Disneya (1959) trafiły do rodzin i dobrze się sprzedawały.", ["src_nin_history", "src_wiki_history"], V, "W kadrze talie tylko rewersem, bez postaci."),
    ("taksowki", "plan_taxi", "Nintendo miało w latach 60. udziały w firmie taksówkowej Daiya; skończyło się sporem ze związkiem kierowców i oddaniem firmy w 1969 r.", ["src_nikkei", "src_shashi"], V, "Tego, czy taksówki zarabiały, nie potwierdza żadne porządne źródło, więc zdanie o ich sukcesie wypadło."),
    ("ryz", "plan_ryz", "Ryż błyskawiczny się nie przyjął i w 1965 r. firma się wycofała.", ["src_nikkei", "src_shashi", "src_toyokeizai"], V, "Trwało to cztery lata, więc „failed faster than it boiled” wypadło."),
    ("hotele", "nie ma w filmie", "Hotele na godziny.", ["src_automaton", "src_kotaku_yakuza"], D, "Wycięte decyzją reżysera 21.12.2026. Legenda: jedno zdanie w książce D. Sheffa z 1993 r.; sprawozdania spółki nic takiego nie pokazują. Zostaje tu na wypadek pytań w komentarzach."),
    ("kryzys_1964", "gang_bankrut, plan_1964, plan_upadek", "Po 1964 r. sprzedaż kart stanęła, firma miała straty, a Yamauchi liczył się z bankructwem.", ["src_shashi", "src_nikkei", "src_toyokeizai"], V, "To załamanie kart i straty, a nie same taksówki i ryż, postawiły firmę pod ścianą."),
    ("ramie", "reka_*, d_regal, art_rym", "Konserwator Yokoi zbudował w pracy składane ramię; prezes je zobaczył i kazał przynieść do gabinetu. Yokoi spodziewał się bury, a usłyszał, że prezes chce je sprzedawać.", ["src_bunshun", "src_nikkei", "src_vice_yokoi"], V, "Słowa samego Yokoia. Zabranie kanapki brygadziście i złapanie prezesa za krawat to nasze gagi."),
    ("milion", "reka_milion", "Ultra Hand (1966) to pierwszy produkt firmy sprzedany w ponad milionie sztuk.", ["src_bunshun", "src_beforemario", "src_vice_yokoi"], V, "Yokoi pisze o 1,4 mln, inne źródła o 1,2 mln. Lektor mówi tylko „million-seller”."),
    ("love_tester", "reka_milosc", "Yokoi zrobił miernik miłości dla par (Love Tester, 1969).", ["src_vice_yokoi", "src_beforemario", "src_nikkei"], V, "Nikkei pisze, że się nie sprzedał, więc lektor nie mówi o sukcesie."),
    ("laser", "dlug_*", "Strzelnice laserowe w dawnych kręgielniach, 1973: fala zamówień, inwestycje, kryzys naftowy, anulowane zamówienia i dług.", ["src_nikkei", "src_laser_jp", "src_atwiki"], V, ""),
    ("dlug_kwota", "dlug_suma, dlug_lata", "W 1974 r. dług sięgnął 5 mld jenów, a przed Game & Watch w 1980 r. wynosił ok. 7 mld (Yokoi: „siedem albo osiem”).", ["src_nikkei", "src_bunshun"], V, "Obie kwoty są prawdziwe, tylko z różnych lat. Dług rósł, co podnosi stawkę."),
    ("grypa", "auto_*", "Szofer prezesa się rozchorował, Yokoi prowadził auto i opowiedział prezesowi o kieszonkowej grze; wpadł na nią, widząc biznesmena bawiącego się kalkulatorem; na spotkaniu prezes siedział obok szefa Sharpa.", ["src_vice_yokoi", "src_nico_gw", "src_gw_jp"], V, "Wspomnienie Yokoia. Źródła japońskie piszą o przeziębieniu, więc zamiast „flu” jest „called in sick”. Pociąg potwierdza rozmowa wydana przez Nintendo. Próba wyjścia prezesa z auta to nasz gag."),
    ("sprzeciw", "d_zebranie, d_natychmiast", "Ponad połowa sprzedaży i reklamy mówiła o Game & Watch „coś takiego się nie sprzeda”, ale prezes powiedział „rób od razu” i nikt nie mógł się sprzeciwić.", ["src_bunshun"], V, "Słowa Yokoia. Dodaje, że w zwykłej firmie pomysł przepadłby na zebraniach, a uratowały go jednoosobowe rządy prezesa."),
    ("zaufanie", "d_zaufanie", "Opinie Yokoia omijały dyrektorów i trafiały prosto do prezesa; czasem czuł się w firmie numerem dwa.", ["src_bunshun"], V, "Słowa Yokoia o całym okresie pracy. Nie pisze, że to skutek sukcesu Game & Watch ani że w 1981 r. inaczej nikt by go nie posłuchał, więc lektor tego nie mówi. Samo uchylone drzwi to nasza inscenizacja."),
    ("sto_tysiecy", "d_miliony", "Yokoi liczył na 100 tys. sztuk, sprzedało się w dziesiątkach milionów.", ["src_bunshun"], V, "Yokoi pisze o prawie 50 mln, inne źródła o ok. 43 mln, dlatego lektor mówi „tens of millions”."),
    ("splata", "auto_splata", "Rok po premierze Game & Watch dług był spłacony, a w banku leżało ok. 4 mld jenów.", ["src_bunshun", "src_nikkei"], V, "Słowa Yokoia, zgodne z Nikkei; lektor: „Yokoi wrote”."),
    ("radar", "usa_*, b_magazyn, b_rodzina, d_magazyn, d_licznik", "Arakawa, zięć prezesa, zamówił 3000 automatów Radar Scope; rejs trwał 4 miesiące; ok. 2000 zostało w magazynie; poprosił Kioto o nową grę do tych samych szaf.", ["src_wiki_radar", "src_gamedev_dk", "src_nin_classic"], V, "Źródła angielskie mówią o 2000, jedno japońskie o 1800, dlatego lektor mówi „nearly two thousand”. Niesprzedane automaty potwierdza rozmowa z Miyamoto wydana przez Nintendo."),
    ("miyamoto", "art_malarz, art_wolny, d_wybor", "Miyamoto był grafikiem firmy, jego pomysły zwykle odrzucano, a całą grę dostał przypadkiem.", ["src_iwata_jp", "src_iwata_nsmb"], V, "Jego własne słowa. Żart „nikt inny nie był wolny” się nie potwierdził i wypadł."),
    ("slawa", "sl_slawa", "Miyamoto uchodzi za najsłynniejszego twórcę gier na świecie.", ["src_npr_miyamoto"], V, "To powszechna opinia, nie ranking; NPR nazywa go „legendary”. Lektor mówi „the most famous game maker in the world”; łagodniejsza wersja: „one of the most famous”."),
    ("moneta", "d_moneta", "Yokoi tłumaczył Miyamoto, jak zbudowane są gry; Miyamoto rozmyślał wtedy, dlaczego przegrany wrzuca następną monetę.", ["src_iwata_jp"], V, "Pytanie o monetę stawia w rozmowie Miyamoto, a Yokoi mu to objaśniał."),
    ("zajeci", "tylko A, B i C: usa_zajeci", "Główni projektanci byli zajęci serią Game & Watch.", ["src_wiki_dk_jp"], U, "Tylko źródła wtórne, dlatego w szkicu D tego nie ma, także w haku."),
    ("malarze", "art_zart (nie ma w D)", "Yamauchi miał powiedzieć, że potrzebuje inżynierów, nie malarzy.", ["src_stanford"], U, "Anegdota wtórna. Lektor: „reportedly”."),
    ("szkice", "d_niesie, d_pytanie, art_szkice, d_drzwi, d_trzeci, art_niesie, art_yokoi, b_ryzyko", "Yokoi pośredniczył między Miyamoto a prezesem i jeden z pomysłów zatwierdzono.", ["src_iwata_jp", "src_iwata_nsmb"], V, "Słowa Miyamoto w obu wersjach językowych. To najważniejszy fakt filmu. Korytarz i kartki pod pachą to nasza inscenizacja tego pośrednictwa. Że Yokoi ryzykował własnym nazwiskiem (szkic B), to interpretacja, w D jej nie ma."),
    ("popeye", "art_popeye, art_goryl", "Zatwierdzona gra miała być o Popeye'u, ale nie można było go użyć.", ["src_iwata_jp", "src_iwata_nsmb", "src_nin_classic"], V, ""),
    ("guzik", "art_guzik", "Pulpit miał jeden guzik, więc został skok.", ["src_iwata_nsmb"], V, ""),
    ("ikegami", "art_kod", "Kod napisała firma Ikegami Tsushinki.", ["src_ikegami"], V, "Potwierdza to też spór sądowy obu firm od 1983 r., zakończony ugodą."),
    ("ekipa", "usa_srubki", "Automaty przerabiało ręcznie kilka osób, w tym Yoko Arakawa, żona Arakawy i córka prezesa.", ["src_wiki_radar", "src_avclub"], V, ""),
    ("czynsz_imie", "usa_mario", "Bohatera gry nazwano po właścicielu magazynu, Mario Segalem.", ["src_seattletimes", "src_npr_miyamoto", "src_wiki_segale"], V, "Miyamoto potwierdził to w 2015 r. Jak doszło do nazwania, źródła mówią różnie, więc lektor mówi tylko, po kim."),
    ("czynsz", "tylko A, B i C: usa_czynsz", "Segale miał wpaść do magazynu z awanturą o zaległy czynsz.", ["src_wiki_segale"], D, "Wycięte ze szkicu D (reżyser, 21.12.2026). Don James, były szef magazynu, zaprzeczył tej wersji w 2012 r.: imię było żartem, bo właściciela nikt z pracowników nigdy nie spotkał."),
    ("bary", "tylko A, B i C: usa_nienawisc, usa_bar", "Szef sprzedaży nie znosił gry, ale automat wystawiony na próbę w dwóch barach pod Seattle zarabiał.", ["src_wiki_radar"], U, "Powtarzane za książkami D. Sheffa i S. Kenta, samych książek nie czytałem. Wycięte ze szkicu D (reżyser, 21.12.2026)."),
    ("sprzedaz_dk", "usa_kolejka", "Donkey Kong sprzedał się w dziesiątkach tysięcy automatów i uratował oddział w USA.", ["src_avclub", "src_nin_classic"], V, "Źródła się różnią (ok. 60 tys. i 132 tys.), więc lektor nie podaje liczby."),
    ("krzyzak", "kz_kieszen, kz_krzyz", "Do kieszonkowej wersji Donkey Konga (1982) Yokoi wymyślił płaski krzyżak zamiast drążka.", ["src_bunshun", "src_nvm_dpad", "src_vice_yokoi"], V, "Yokoi: chodziło o to, żeby drążek dało się zrobić cienkim."),
    ("gameboy", "gb_*", "Game Boy: szary ekran, stare tanie części; z wersją Color 118,69 mln sztuk.", ["src_ir", "src_vice_yokoi"], V, "Liczba od Nintendo obejmuje Game Boya Color, dlatego lektor mówi „the family”."),
    ("odejscie", "vb_klapa, yo_odejscie", "Virtual Boy (1995) okazał się klapą; Yokoi odszedł w 1996 r. po 31 latach i pisał, że nie z tego powodu.", ["src_bunshun", "src_why_left", "src_vice_yokoi"], V, ""),
    ("smierc", "yo_droga", "Yokoi zginął w wypadku drogowym 4.10.1997, miał 56 lat.", ["src_kotaku_death", "src_vice_yokoi"], V, "Plotka o yakuzie to bajka, w filmie jej nie ma. Scena poważna: bez aut i ludzi w kadrze."),
    ("nie_gral", "c_gra", "Yamauchi podobno nigdy nie zagrał w grę wideo.", ["src_fortune93"], U, "Za książką D. Sheffa. Tylko w szkicu C, z „reportedly”."),
    ("muzeum", "mu_*", "Muzeum Nintendo (od 2.10.2024) działa w dawnej fabryce kart w Uji; goście łapią tam piłki składanym ramieniem.", ["src_museum", "src_soranews"], V, "To inna fabryka niż ta z 1965 r. (postawiono ją w 1969 r.), dlatego „one of the old card factories”."),
]


NOSNE = [  # fakty, na których stoi film: (co mówimy, zdanie w źródle, po polsku, źródło, wniosek)
    ("Yokoi zaniósł prezesowi pomysły Miyamoto", "そのとき、横井さんが社長との窓口となってくれて、そのうちの１点に会社の承認が下りました。", "Yokoi został wtedy naszym pośrednikiem u prezesa i firma zatwierdziła jeden ze szkiców.", "src_iwata_jp",
     "Potwierdzone słowami Miyamoto."),
    ("Miyamoto dostał grę przypadkiem", "ネタを提案してもなかなか採用はされない・・・。ところが偶然にも１本のソフトをまるごと任されることになったわけです。", "Moje pomysły rzadko przyjmowano. I nagle, przypadkiem, powierzono mi całą grę.", "src_iwata_jp",
     "Potwierdzone słowami Miyamoto."),
    ("Yokoia przyjęto dla przepisu", "30KVA以上の受電設備を有する企業は電気主任技術者を置かねばならないことになったそうなのですが、どうも、そのために採用されたようです。", "Firmy z większą instalacją elektryczną musiały mieć głównego elektryka i chyba dlatego mnie przyjęto.", "src_bunshun",
     "Potwierdzone słowami Yokoia."),
    ("Dług: 5 mld jenów, potem ponad 7", "負債は50億円にも膨れ上がった", "Zadłużenie urosło do 5 mld jenów (rok 1974).", "src_nikkei",
     "Potwierdzone. Dla 1980 r. ten sam artykuł podaje ok. 7 mld."),
    ("Dług spłacony w rok", "70億とも80億とも言われる借金があったそうです。それが「ゲーム・アンド・ウォッチ」を売り出して1年後には借金を全部返済し、40億ぐらいの銀行預金ができました。", "Mówiło się o 7 czy 8 mld długu. Rok po premierze Game & Watch wszystko było spłacone, a w banku leżało ok. 4 mld.", "src_bunshun",
     "Potwierdzone słowami Yokoia; zaznacza, że na finansach się nie znał."),
    ("Sprzedawcy byli przeciw, prezes kazał robić", "営業も宣伝も半数以上が「そんなもの売れるものか」という否定的な意見なのです。", "Ponad połowa sprzedaży i reklamy była na nie: „coś takiego się nie sprzeda”.", "src_bunshun",
     "Potwierdzone słowami Yokoia. Dalej: „prezes kazał, więc nikt nie mógł się sprzeciwić”."),
    ("Yokoi miał otwarte drzwi do prezesa", "私の意見が役員を通り越して社長に直接に繫がりますから、ナンバーツーのような感覚を持つときもありました。", "Moje opinie szły ponad dyrektorami prosto do prezesa, więc czasem czułem się numerem dwa.", "src_bunshun",
     "Potwierdzone słowami Yokoia."),
    ("Zepsuł się klej, naprawił go Yokoi", "攪拌機の羽根の形状に問題があることはすぐわかりましたから、すぐに図面を引いて、新しい羽根を作りました。", "Od razu widziałem, że zły jest kształt łopatki mieszadła, więc narysowałem i zrobiłem nową.", "src_makino",
     "Potwierdzone słowami Yokoia."),
]


def zrodlo(z):
    link = f"[{ZRODLA[z][1].split(';')[0].split(',')[0]}]({ZRODLA[z][3]})"
    return f"**{link}**" if z in OTWARTE else link


def tabela():
    ST = {V: "potwierdzone", U: "niepewne", D: "legenda"}
    L = ["# Fakty filmu o Nintendo", "", "Plik tworzy `python3 docs/filmy/nintendo/fakty.py`; poprawki wpisuj w `fakty.py`.", "",
         "Sprawdzone 21.12.2026. Pogrubione źródła przeczytałem wprost, na stronie wydawcy. Pozostałe znam z treści podanej przez wyszukiwarkę; "
         "fakty z oznaczeniem „niepewne” trzeba potwierdzić przed nagraniem lektora.", "",
         "## Fakty, na których stoi film", "",
         "| W filmie | Zdanie w źródle | Po polsku | Gdzie | Wniosek |", "|---|---|---|---|---|",
         *(f"| {a} | {b} | {c} | [{ZRODLA[d][1].split(';')[0]}]({ZRODLA[d][3]}) | {e} |" for a, b, c, d, e in NOSNE), "",
         "## Wszystkie fakty", "",
         "| Fakt | Status | Źródła | Jak mówi to lektor, uwagi | Ujęcia |", "|---|---|---|---|---|"]
    for _id, uj, tw, zr, st, uw in FAKTY:
        L.append(f"| {tw} | {ST[st]} | {', '.join(zrodlo(z) for z in zr)} | {uw} | `{uj}` |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    from pathlib import Path
    Path(__file__).with_name("FAKTY.md").write_text(tabela(), encoding="utf-8")
    print({s: sum(f[4] == s for f in FAKTY) for s in (V, U, D)}, len(ZRODLA), "źródeł")
