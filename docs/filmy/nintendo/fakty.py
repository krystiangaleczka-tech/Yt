"""Fakty i źródła filmu o Nintendo (jedno miejsce: stąd biorą je FAKTY.md i projekt w Studio).

Status: VERIFIED — co najmniej dwa niezależne źródła albo wypowiedź samego uczestnika u wydawcy;
UNVERIFIED — jedno źródło albo źródła rozbieżne: lektor mówi „reportedly” albo fakt czeka na potwierdzenie przed nagraniem;
DISPUTED — legenda, w filmie tylko jako legenda.
Sprawdzone 21.12.2026 przez wyszukiwarkę (treść stron podana w wynikach); samych stron nie dało się otworzyć (sieć środowiska).
"""

ZRODLA = {  # id: (tytuł, autor albo wydawca, rodzaj, adres)
    "src_kotaku_yakuza": ("The Nintendo They've Tried to Forget: Gambling, Gangsters and Love Hotels", "Brian Ashcraft, Kotaku, 2011; za: F. Gorges, I. Yamazaki, The History of Nintendo", "książka przez prasę, relacja Yokoia", "https://kotaku.com/the-nintendo-theyve-tried-to-forget-gambling-gangster-5784314"),
    "src_vice_yokoi": ("How Gunpei Yokoi Reinvented Nintendo", "Vice; za autobiografią Yokoia z 1997 r.", "relacja człowieka", "https://www.vice.com/en/article/how-gunpei-yokoi-reinvented-nintendo/"),
    "src_beforemario": ("Nintendo Ultra Hand (1966)", "Erik Voskuil, Before Mario", "archiwum kolekcjonera", "https://blog.beforemario.com/2011/03/nintendo-ultra-hand-1966.html"),
    "src_automaton": ("Nintendo love hotel urban myth", "Automaton", "prasa", "https://automaton-media.com/en/news/nintendos-rare-commercial-only-famicom-model-found-in-fully-working-condition-in-a-japanese-love-hotel-rekindling-the-nintendo-love-hotel-urban-myth/"),
    "src_inc": ("Nintendo Used to Operate a Taxi Company, and Allegedly a Love Hotel", "Inc.", "prasa", "https://www.inc.com/sarah-sicard/nintendo-used-to-operate-a-taxi-company-and-allegedly-a-love-hotel/91109471"),
    "src_toyokeizai": ("Historia Nintendo sprzed gier (po japońsku)", "Toyo Keizai Online", "prasa japońska", "https://toyokeizai.net/articles/-/865526"),
    "src_shashi": ("Nintendo, 7974: historia spółki (po japońsku)", "the-shashi", "historia spółki ze sprawozdań", "https://the-shashi.com/tse/7974/"),
    "src_spacegroup": ("5 Billion Yen Debt in 1973", "Spacegroup", "prasa", "https://www.spacegroup.no/5-billion-yen-debt-in-1973-how-a-card-manufacturers-laser-ball-trap-reached-our-living-rooms/"),
    "src_nin_history": ("Company History", "Nintendo, historia firmy", "dokument spółki", "https://www.nintendo.co.jp/corporate/en/history/index.html"),
    "src_wiki_history": ("History of Nintendo", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/History_of_Nintendo"),
    "src_laser_jp": ("Tajemnice Laser Clay: streszczenie wykładu Isao Yamazakiego (po japońsku)", "michsuzuki, 2016", "relacja badacza", "https://michsuzuki.hatenablog.com/entry/2016/04/17/202031"),
    "src_atwiki": ("Laser Clay (1973), po japońsku", "atwiki, archiwum zaginionych mediów", "archiwum", "https://w.atwiki.jp/lostmediatranslation/pages/104.html"),
    "src_why_left": ("Gunpei Yokoi Reveals the Reason He Left Nintendo", "Siliconera; za esejem Yokoia w Bungeishunju, 1996", "relacja człowieka", "https://www.siliconera.com/gunpei-yokoi-reveals-reason-left-nintendo/"),
    "src_engadget_gw": ("Nintendo Game & Watch Explained", "Engadget", "prasa", "https://www.engadget.com/2260782/nintendo-game-watch-explained/"),
    "src_iwata_nsmb": ("Iwata Asks: New Super Mario Bros. Wii, Volume 1", "Nintendo; Satoru Iwata rozmawia z Shigeru Miyamoto", "relacja człowieka", "https://iwataasks.nintendo.com/interviews/wii/nsmb/0/0/"),
    "src_nin_classic": ("Nintendo Classic Mini: NES special interview, Volume 1: Donkey Kong", "Nintendo, 2016; rozmowa z Shigeru Miyamoto", "relacja człowieka", "https://www.nintendo.com/en-gb/News/2016/November/Nintendo-Classic-Mini-NES-special-interview-Volume-1-Donkey-Kong-1160048.html"),
    "src_avclub": ("Why Radar Scope Is One of the Most Important Failures in Gaming History", "AV Club", "prasa", "https://www.avclub.com/nintensive-care-why-radar-scope-is-one-of-the-most-important-failures-in-gaming-history"),
    "src_wiki_radar": ("Radar Scope", "Wikipedia (mapa do źródeł: D. Sheff, S. Kent)", "encyklopedia", "https://en.wikipedia.org/wiki/Radar_Scope"),
    "src_ikegami": ("Meet Ikegami Tsushinki, the Donkey Kong Developer That Sued Nintendo", "Time Extension", "prasa branżowa", "https://www.timeextension.com/features/flashback-meet-ikegami-tsushinki-the-donkey-kong-developer-that-sued-nintendo-and-won"),
    "src_seattletimes": ("Mario Segale, developer who inspired Nintendo's Super Mario, dies at 84", "The Seattle Times, 2018", "gazeta", "https://www.seattletimes.com/nation-world/mario-segale-developer-who-inspired-nintendos-super-mario-dies-at-84/"),
    "src_stanford": ("Does Your Business Hire Enough Unusual Suspects?", "Stanford Graduate School of Business", "uczelnia, wtórne", "https://www.gsb.stanford.edu/insights/ori-brafman-does-your-business-hire-enough-unusual-suspects"),
    "src_nvm_dpad": ("Donkey Kong Game & Watch", "National Videogame Museum", "muzeum", "https://thenvm.org/objects/donkey-kong-game-watch/"),
    "src_ir": ("Dedicated Video Game Sales Units", "Nintendo, relacje inwestorskie", "dokument spółki", "https://www.nintendo.co.jp/ir/en/finance/hard_soft/index.html"),
    "src_kotaku_death": ("The Father of the Game Boy Was Not Killed by Yakuza", "Kotaku", "prasa", "https://kotaku.com/the-father-of-the-game-boy-was-not-killed-by-yakuza-5789740"),
    "src_smithsonian_y": ("Former Nintendo President Hiroshi Yamauchi Dies at 85", "Smithsonian Magazine, 2013", "magazyn", "https://www.smithsonianmag.com/smart-news/game-over-former-nintendo-president-hiroshi-yamauchi-dies-at-85-9619285/"),
    "src_fortune93": ("Why Nintendo Rules: recenzja książki D. Sheffa Game Over", "Fortune, 1993", "magazyn z epoki", "https://fortune.com/article/why-nintendo-rules-game-over-book/"),
    "src_museum": ("Nintendo Museum", "nippon.com", "prasa", "https://www.nippon.com/en/guide-to-japan/gu900287/"),
    "src_soranews": ("Nintendo to convert former Kyoto factory into museum", "SoraNews24, 2021", "prasa", "https://soranews24.com/2021/06/02/nintendo-to-convert-former-kyoto-factory-into-museum-of-the-companys-history/"),
}

V, U, D = "VERIFIED", "UNVERIFIED", "DISPUTED"
FAKTY = [  # (id, ujęcia, twierdzenie, źródła, status, uwaga i jak mówi to lektor)
    ("karty_1889", "plan_nora", "Od 1889 r. firma robiła karty hanafuda ręcznie; najlepszymi klientami byli hazardziści.", ["src_kotaku_yakuza", "src_shashi"], V, "„Ręcznie malowane” się nie potwierdza: były drukowane z klocka i barwione. Lektor mówi „handmade”."),
    ("nos", "plan_talia", "W szulerniach Osaki i Kioto chęć gry pokazywano, pocierając nos.", ["src_kotaku_yakuza"], U, "Jedna książka (Gorges, Yamazaki), cytowana przez Kotaku."),
    ("nowa_talia", "plan_talia", "Zawodowcy otwierali nową talię na każdą grę.", ["src_kotaku_yakuza", "src_inc"], V, "Kilka źródeł wtórnych, zgodnych ze sobą."),
    ("yakuza_1965", "gang_brama, gang_karty, gang_yokoi", "Ludzie z miejscowej mafii przychodzili do Nintendo bardzo źli, bo wadliwe karty kosztowały ich dużo pieniędzy; Yokoi pilnował maszyn, żeby wad nie było.", ["src_kotaku_yakuza"], U, "Wspomnienie samego Yokoia, ale znam je tylko z jednego miejsca (Kotaku za The History of Nintendo). To hak filmu: przed nagraniem lektora warto sprawdzić w książce. Szturm na bramę w deszczu to inscenizacja."),
    ("yamauchi_22", "plan_rodzina, c_prezes", "Hiroshi Yamauchi przejął firmę w 1949 r., mając 22 lata, i odszedł w 2002 r.", ["src_smithsonian_y", "src_shashi"], V, ""),
    ("disney", "plan_rodziny", "Karty z postaciami Disneya (1959) trafiły do rodzin i dobrze się sprzedawały.", ["src_nin_history", "src_wiki_history"], V, "W kadrze talie tylko rewersem, bez postaci."),
    ("taksowki", "plan_taxi", "Firma taksówkowa z lat 60. miała się dobrze, dopóki związek kierowców nie zażądał podwyżek.", ["src_inc", "src_wiki_history"], V, "Poprawka do pomysłu: taksówki nie zatopiły firmy. Lektor: „reportedly”."),
    ("ryz", "plan_ryz", "Ryż błyskawiczny okazał się szybką klapą.", ["src_inc", "src_toyokeizai"], V, ""),
    ("hotele", "plan_hotel", "Hotele na godziny.", ["src_automaton", "src_kotaku_yakuza"], D, "Legenda: jedno zdanie w książce D. Sheffa z 1993 r. Badacz Isao Yamazaki uważa to za bardzo mało prawdopodobne, a sprawozdania spółki od 1962 r. nic takiego nie pokazują. Lektor mówi o tym jednym zdaniem, jako o micie z internetu; można też wyciąć."),
    ("kryzys_1964", "plan_1964, plan_upadek", "Po 1964 r. sprzedaż kart stanęła, firma miała straty, a Yamauchi liczył się z bankructwem.", ["src_shashi", "src_toyokeizai"], V, "To załamanie kart i straty, a nie same taksówki i ryż, postawiły firmę pod ścianą."),
    ("ramie", "reka_*", "Konserwator Yokoi zbudował w pracy składane ramię; wezwany do prezesa spodziewał się bury, a dostał polecenie zrobić z niego zabawkę na święta.", ["src_vice_yokoi", "src_beforemario"], V, "Escapist ma inną wersję (prezes sam poprosił o coś na święta). Idziemy za autobiografią Yokoia. Zabranie kanapki brygadziście to nasz gag."),
    ("milion", "reka_milion", "Ultra Hand (1966) to pierwszy produkt firmy sprzedany w ponad milionie sztuk.", ["src_beforemario", "src_vice_yokoi"], V, "Inne źródła: 1,2–1,4 mln. Lektor mówi tylko „million-seller”."),
    ("love_tester", "reka_milosc", "Yokoi zrobił miernik miłości dla par (Love Tester, 1969).", ["src_vice_yokoi", "src_beforemario"], V, ""),
    ("laser", "dlug_*", "Strzelnice laserowe w dawnych kręgielniach, 1973: tłumy, inwestycje, kryzys naftowy, anulowane zamówienia i dług.", ["src_laser_jp", "src_atwiki", "src_shashi"], V, ""),
    ("dlug_kwota", "dlug_suma, dlug_lata", "Dług wynosił ok. 5 mld jenów i ciągnął się ok. 7 lat.", ["src_spacegroup"], U, "Kwoty nie ma w dokumentach spółki, które znam. Lektor: „a reported five billion yen”, „about seven years”."),
    ("grypa", "auto_*", "Szofer zachorował na grypę, Yokoi prowadził auto prezesa i opowiedział mu o kieszonkowej grze; wpadł na nią, widząc w pociągu znudzonego biznesmena z kalkulatorem; na spotkaniu prezes siedział obok szefa Sharpa.", ["src_vice_yokoi", "src_engadget_gw"], V, "Relacja Yokoia. Próba wyjścia prezesa z auta to nasz gag."),
    ("splata", "auto_splata", "Game & Watch spłacił dług i dał kilka miliardów jenów nadwyżki.", ["src_atwiki"], U, "Jedno źródło japońskie (ok. 4 mld jenów). Lektor: „reportedly”."),
    ("radar", "usa_*", "Arakawa, zięć prezesa, zamówił 3000 automatów Radar Scope; rejs trwał 4 miesiące; ok. 2000 zostało w magazynie; poprosił Kioto o nową grę do tych samych szaf.", ["src_wiki_radar", "src_avclub", "src_nin_classic"], V, "Niesprzedane automaty potwierdza też sam Miyamoto w wywiadzie Nintendo."),
    ("miyamoto", "art_malarz, art_wolny", "Miyamoto, grafik firmy, dostał zadanie, bo nikt inny nie był wolny (jego żart).", ["src_iwata_nsmb", "src_nin_classic"], V, ""),
    ("malarze", "art_zart", "Yamauchi miał powiedzieć, że potrzebuje inżynierów, nie malarzy.", ["src_stanford"], U, "Anegdota wtórna. Lektor: „reportedly”."),
    ("szkice", "art_niesie, art_yokoi, b_ryzyko", "Yokoi zaniósł pomysły Miyamoto do prezesa i jeden z nich zatwierdzono.", ["src_iwata_nsmb"], V, "Słowa Miyamoto: „Yokoi-san brought these ideas to the President's attention”. To najważniejszy fakt filmu, mało kto go zna. Że Yokoi ryzykował własnym nazwiskiem (szkic B), to nasza interpretacja: nadzorował projekt."),
    ("popeye", "art_popeye, art_goryl", "Zatwierdzona gra miała być o Popeye'u, ale nie można było go użyć.", ["src_iwata_nsmb", "src_nin_classic"], V, ""),
    ("guzik", "art_guzik", "Pulpit miał jeden guzik, więc został skok.", ["src_iwata_nsmb"], V, ""),
    ("ikegami", "art_kod", "Kod napisała firma Ikegami Tsushinki.", ["src_ikegami"], V, "Potwierdza to też spór sądowy obu firm od 1983 r., zakończony ugodą."),
    ("ekipa", "usa_srubki", "Automaty przerabiało ręcznie kilka osób, w tym żona Arakawy.", ["src_wiki_radar", "src_avclub"], V, ""),
    ("czynsz", "usa_czynsz, usa_mario", "Właściciel magazynu Mario Segale przyszedł po zaległy czynsz; jego imieniem nazwano bohatera gry.", ["src_seattletimes"], V, "Imię po Segalem jest pewne; scena awantury o czynsz pochodzi z książki D. Sheffa, dlatego „reportedly”."),
    ("bary", "usa_nienawisc, usa_bar", "Szef sprzedaży nie znosił gry; w dwóch barach pod Seattle automat zarabiał ok. 30 dolarów dziennie.", ["src_wiki_radar"], U, "Powtarzane za książkami; Arakawa wspominał ok. 35 dolarów pierwszego dnia. Lektor: „about thirty”."),
    ("sprzedaz_dk", "usa_kolejka", "Donkey Kong sprzedał się w dziesiątkach tysięcy automatów i uratował oddział w USA.", ["src_avclub", "src_nin_classic"], V, "Źródła się różnią (ok. 60 tys. i 132 tys.), więc lektor nie podaje liczby."),
    ("krzyzak", "kz_kieszen, kz_krzyz", "Do kieszonkowej wersji Donkey Konga (1982) Yokoi wymyślił płaski krzyżak zamiast drążka.", ["src_nvm_dpad", "src_vice_yokoi"], V, ""),
    ("gameboy", "gb_*", "Game Boy: szary ekran, stare tanie części; z wersją Color 118,69 mln sztuk.", ["src_ir", "src_vice_yokoi"], V, "Liczba od Nintendo obejmuje Game Boya Color, dlatego lektor mówi „the family”."),
    ("odejscie", "vb_klapa, yo_odejscie", "Virtual Boy (1995) okazał się klapą; Yokoi odszedł w 1996 r. po 31 latach i pisał, że nie z tego powodu.", ["src_why_left", "src_vice_yokoi"], V, ""),
    ("smierc", "yo_droga", "Yokoi zginął w wypadku drogowym 4.10.1997, miał 56 lat.", ["src_kotaku_death", "src_vice_yokoi"], V, "Plotka o yakuzie to bajka, w filmie jej nie ma. Scena poważna: bez aut i ludzi w kadrze."),
    ("nie_gral", "c_gra", "Yamauchi podobno nigdy nie zagrał w grę wideo.", ["src_fortune93"], U, "Za książką D. Sheffa. Tylko w szkicu C, z „reportedly”."),
    ("muzeum", "mu_*", "Muzeum Nintendo (od 2.10.2024) działa w dawnej fabryce kart w Uji; goście łapią tam piłki składanym ramieniem.", ["src_museum", "src_soranews"], V, "To inna fabryka niż ta z 1965 r. (postawiono ją w 1969 r.), dlatego „one of the old card factories”."),
]


def tabela():
    ST = {V: "potwierdzone", U: "jedno źródło", D: "legenda"}
    L = ["# Fakty filmu o Nintendo", "", "Plik tworzy `python3 docs/filmy/nintendo/fakty.py`; poprawki wpisuj w `fakty.py`.", "",
         "Sprawdzone 21.12.2026 przez wyszukiwarkę. Samych stron nie dało się otworzyć, bo sieć tego środowiska je blokuje; "
         "fakty z oznaczeniem „jedno źródło” trzeba potwierdzić przed nagraniem lektora.", "",
         "| Fakt | Status | Źródła | Jak mówi to lektor, uwagi | Ujęcia |", "|---|---|---|---|---|"]
    for _id, uj, tw, zr, st, uw in FAKTY:
        L.append(f"| {tw} | {ST[st]} | {', '.join(f'[{ZRODLA[z][1].split(';')[0].split(',')[0]}]({ZRODLA[z][3]})' for z in zr)} | {uw} | `{uj}` |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    from pathlib import Path
    Path(__file__).with_name("FAKTY.md").write_text(tabela(), encoding="utf-8")
    print({s: sum(f[4] == s for f in FAKTY) for s in (V, U, D)}, len(ZRODLA), "źródeł")
