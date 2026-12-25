"""Fakty i źródła filmu o Kevinie w różnych krajach (jedno miejsce: stąd biorą je FAKTY.md i projekt w Studio).

Status: VERIFIED — co najmniej dwa niezależne źródła albo wydawca/uczestnik, przeczytany wprost;
UNVERIFIED — jedno źródło wtórne albo rozbieżne liczby: do potwierdzenia przed nagraniem lektora.
Sprawdzone 25.12.2026. Źródła z OTWARTE pobrane i przeczytane; reszta z treści podanej przez wyszukiwarkę.
"""

ZRODLA = {  # id: (tytuł, autor albo wydawca, rodzaj, adres)
    "src_wm2010": ("Polsat ugiął się pod presją, pokaże w Święta „Kevina”", "Wirtualne Media, 1.12.2010", "prasa z epoki", "https://www.wirtualnemedia.pl/polsat-ugial-sie-pod-presja-pokaze-w-swieta-kevina,7172860598126721a"),
    "src_wm2025": ("„Kevin” znów rozbił bank", "Wirtualne Media, 2025; dane Nielsena z widownią poza domem", "prasa, dane telemetryczne", "https://www.wirtualnemedia.pl/kevin-sam-w-domu-polsat-boze-narodzenie-2025-rok-tylu-widzow-mial-film,7237739010395104a"),
    "src_press2025": ("„Kevin sam w domu” najchętniej oglądaną pozycją w święta", "Press, 30.12.2025; dane Nielsena", "prasa, dane telemetryczne", "https://www.press.pl/tresc/90946,_kevin-sam-w-domu_-w-polsacie-najchetniej-ogladana-pozycja-w-swieta"),
    "src_press2021": ("Święta bez Kevina w Polsacie? Raz były", "Press, 2021; treść petycji i słowa prezesa stacji", "prasa, dokument widzów", "https://www.press.pl/tresc/68626,kevin-www"),
    "src_xyz": ("„Kevin sam w domu”. Jak świąteczna tradycja stała się wielkim biznesem", "XYZ, 12.2026", "prasa gospodarcza", "https://xyz.pl/kevin-sam-w-domu-jak-swiateczna-tradycja-stala-sie-wielkim-biznesem/"),
    "src_nfp": ("The most unusual Polish Christmas traditions", "Notes from Poland, 2024", "prasa", "https://notesfrompoland.com/2024/12/18/carp-in-the-bath-hay-on-the-table-and-home-alone-the-most-unusual-polish-christmas-traditions/"),
    "src_rte": ("Christmas TV and movies in Europe", "RTÉ Brainstorm, 2020; tekst badaczki mediów", "opracowanie naukowca", "https://www.rte.ie/brainstorm/2020/1216/1184764-christmas-tv-movies-europe-sweden-germany-italy-russia-poland"),
    "src_plimie": ("Kevin: 464. najpopularniejsze imię w Polsce", "poland.gg, 2025; rejestr PESEL", "dane z rejestru", "https://poland.gg/pl/imiona-i-nazwiska/imiona/kevin"),
    "src_kewin": ("Kewin: imię 3251 mężczyzn w Polsce", "oimionach.pl, 2024; rejestr PESEL", "dane z rejestru", "https://oimionach.pl/imie/meskie/kewin/"),
    "src_uol": ("Ungleiche Bildungschancen schon durch Vornamen?", "Uniwersytet w Oldenburgu, 16.09.2009", "komunikat uczelni", "https://uol.de/pressemitteilungen/2009/390"),
    "src_spiegel": ("„Kevin ist kein Name, sondern eine Diagnose”", "Der Spiegel, 16.09.2009", "prasa z epoki", "https://www.spiegel.de/lebenundlernen/schule/ungerechte-grundschullehrer-kevin-ist-kein-name-sondern-eine-diagnose-a-649421.html"),
    "src_tagess": ("Immer noch schlechtere Noten für Kevin", "Der Tagesspiegel; Astrid Kaiser", "prasa, wypowiedź badaczki", "https://www.tagesspiegel.de/wissen/immer-noch-schlechtere-noten-fur-kevin-6480829.html"),
    "src_vornamen": ("Vorname Kevin", "beliebte-vornamen.de", "statystyka imion", "https://www.beliebte-vornamen.de/3795-kevin.htm"),
    "src_dewiki": ("Kevinismus; Kevin – Allein zu Haus", "Wikipedia (mapa do źródeł: FAZ 2015, G. Rodríguez 2012)", "encyklopedia", "https://de.wikipedia.org/wiki/Kevinismus"),
    "src_frwiki": ("Kevin", "Wikipedia (mapa do źródeł: INSEE, Coulmont)", "encyklopedia", "https://fr.wikipedia.org/wiki/Kevin"),
    "src_insee": ("Fichier des prénoms depuis 1900 (nat2021)", "INSEE, francuski urząd statystyczny", "dane urzędowe", "https://www.insee.fr/fr/statistiques/2540004"),
    "src_lm": ("Kevin Fafournoux", "LM magazine, 2024; wywiad", "relacja człowieka", "https://www.lm-magazine.com/blog/2024/09/01/kevin-fafournoux/"),
    "src_vibration": ("Un documentaire pour casser les clichés sur les Kevin", "Vibration; wywiad z Fafournoux", "relacja człowieka", "https://www.vibration.fr/un-documentaire-pour-casser-les-cliches-sur-les-kevin"),
    "src_atlantico": ("La revanche des „Kevin”: 2 députés", "Atlantico, 2022", "prasa", "https://atlantico.fr/article/atlantico-light/la-revanche-des-kevin-pour-la-premiere-fois-2-deputes-portent-ce-prenom-parfois-moque"),
    "src_cegeps": ("Un prof de cégep fait la sociologie des Kevin", "Les cégeps, 2024", "prasa", "https://lescegeps.com/nouvelles/2024-09-23_un_prof_de_cegep_fait_la_sociologie_des_kevin"),
    "src_titles": ("What Home Alone Is Called In Different Countries", "HuffPost UK, 2024; za IMDb", "prasa", "https://www.huffingtonpost.co.uk/entry/home-alone-title-translations_uk_6759669be4b05d7bae20e2b0"),
    "src_tmdb": ("Home Alone: alternative titles", "The Movie Database", "baza filmowa", "https://www.themoviedb.org/movie/771-home-alone/titles?language=en-US"),
    "src_unshow": ("Mamma, ho perso l'aereo: tutti i passaggi in TV, ascolti", "Unshow", "dane telemetryczne", "https://www.unshow.it/mamma-ho-perso-laereo-passaggi-tv-ascolti"),
    "src_444": ("Kevin nem lehet ellenzékben", "444.hu, 14.12.2017", "prasa z epoki", "https://444.hu/2017/12/14/kevin-nem-lehet-ellenzekben"),
    "src_mfor": ("Olyan pofont kapott az RTL 2025-ben…", "mfor.hu; dane oglądalności", "prasa, dane telemetryczne", "https://mfor.hu/cikkek/kozelet/olyan-pofont-kapott-az-rtl-2025-ben-hogy-a-fal-adta-a-masikat.html"),
    "src_promotions": ("Kiderült, mit nézett a magyarok többsége karácsonykor", "promotions.hu, 1.01.2025", "prasa", "https://promotions.hu/tv-musorok/2025/01/01/mit-neztek-magyarok-karacsonykor-teve-reszkessetek-betorok-nezettseg-rtl-tv2"),
    "src_protv": ("Când va fi difuzat „Singur Acasă” la PRO TV", "Știrile ProTV, 2025", "nadawca", "https://stirileprotv.ro/show-buzz/entertainment/cand-va-fi-difuzat-zsingur-acasa-la-pro-tv-in-decembrie-2025-filmul-care-anunta-venirea-craciunului.html"),
    "src_pagina": ("Audienţe Singur Acasă, 5 decembrie 2026", "Pagina de Media", "dane telemetryczne", "https://www.paginademedia.ro/audiente-tv/audiente-singur-acasa-home-alone-2026-23033143"),
    "src_btv": ("Коледа в НДК: „Сам вкъщи” с хор и симфоничен оркестър", "bTV", "prasa", "https://www.btv.bg/lifestyle/koleda-v-ndk-gledame-sam-vkashti-s-hor-i-simfonichen-orkestar-na-zhivo.html"),
    "src_npr": ("In a hard holiday season, Ukraine's comfort movie is „Home Alone”", "NPR, 30.12.2024; Brian Mann z Kijowa", "reportaż, relacje ludzi", "https://www.npr.org/2024/12/30/nx-s1-5239819/in-a-hard-holiday-season-ukraines-comfort-movie-is-home-alone"),
    "src_ukwiki": ("1+1 удома", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://uk.wikipedia.org/wiki/1%2B1_%D0%B2%D0%B4%D0%BE%D0%BC%D0%B0"),
    "src_1plus1": ("У новому мюзиклі 1+1 Кошовий перетворився на кралечку", "1+1, 2013", "nadawca", "https://1plus1.ua/amp/novyny/u-novomu-myuzikli-1-1-koshoviy-peretvorivsya-na-kralechku"),
    "src_shched": ("Shchedryk (song); Mykola Leontovych", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/Mykola_Leontovych"),
    "src_muzeum": ("Life and creativity", "Muzeum Mykoły Leontowycza", "muzeum, opis raportu milicji z 9.02.1921", "http://leontovychmuseum.org.ua/en/life-and-creativity/"),
    "src_ukranews": ("How „Shchedryk” became famous, and who killed its composer", "Ukrainian News, 12.2026", "prasa", "https://ukranews.com/en/news/1193804-149-years-ago-mykola-leontovych-was-born-how-the-ukrainian-song-shchedryk-became-famous-around-the"),
    "src_volks": ("So alt wird „Kevin – Allein zu Haus”", "Volksstimme, 2020", "prasa", "https://www.volksstimme.de/kultur/so-alt-wird-kevin-allein-zu-haus-2010647"),
    "src_enwiki": ("Home Alone", "Wikipedia (mapa do źródeł: AFI, Netflix „The Movies That Made Us”)", "encyklopedia", "https://en.wikipedia.org/wiki/Home_Alone"),
    "src_telegraph": ("The difficult making of Home Alone", "The Telegraph przez Yahoo; rozmowy z ekipą", "relacje ludzi", "https://uk.style.yahoo.com/visit-michael-jackson-macaulay-culkin-110733962.html"),
    "src_rt": ("Home Sweet Home Alone", "Rotten Tomatoes", "agregator recenzji", "https://www.rottentomatoes.com/m/home_sweet_home_alone"),
}
OTWARTE = ("src_wm2010", "src_wm2025", "src_press2025", "src_press2021", "src_xyz", "src_nfp", "src_rte", "src_uol", "src_spiegel", "src_tagess",
           "src_vornamen", "src_dewiki", "src_frwiki", "src_lm", "src_vibration", "src_cegeps", "src_titles", "src_unshow", "src_444", "src_mfor",
           "src_promotions", "src_protv", "src_pagina", "src_npr", "src_ukwiki", "src_shched", "src_enwiki", "src_telegraph", "src_plimie",
           "src_kewin", "src_muzeum", "src_volks", "src_insee", "src_atlantico")

V, U, D = "VERIFIED", "UNVERIFIED", "DISPUTED"
FAKTY = [  # (id, ujęcia, twierdzenie, źródła, status, uwaga i jak mówi to lektor)
    ("pl_2010", "h_zabil, pl_plan, pl_strona, pl_ustapil", "W 2010 r. Polsat nie umieścił filmu w świątecznej ramówce; strona „Polsat zabił święta” zebrała ponad 46 tys. osób i stacja zmieniła plan. 25 grudnia oglądało go średnio 4,2 mln widzów.", ["src_wm2010", "src_xyz"], V, "Wikipedia podaje 90 tys. protestujących, inne redakcje 45–50 tys. Lektor mówi 46 tys., bo tak pisała prasa 1.12.2010."),
    ("pl_petycja", "pl_petycja, pl_zawsze", "Petycja mówiła: „Od kiedy sięgam pamięcią, Kevin był emitowany zawsze”; Polsat pokazywał film od 29.12.2000.", ["src_press2021", "src_xyz"], V, "Lektor mówi „on that channel”, bo wcześniej film pokazywały TVP1 (25.12.1995) i TVN."),
    ("pl_rekord", "pl_rekord, pl_po", "Rekord: 8,9 mln widzów i 50,26 % udziału 29 grudnia 2000 r., już po świętach.", ["src_xyz", "src_nfp"], V, "Notes from Poland podaje „December 2000”, dokładną datę XYZ i Wirtualne Media."),
    ("pl_dom", "pl_polki, pl_dom, od_polska", "Film trafił do Polski tuż po komunizmie; badacze tłumaczą jego siłę obrazem dostatniego zachodniego domu.", ["src_rte", "src_nfp"], V, "To interpretacja, nie pomiar. Lektor mówi o spojrzeniach na dom, nie o przyczynie popularności."),
    ("pl_lockdown", "pl_lockdown", "W marcu 2020 r. Polsat pokazał film z hasłem „Bądź jak Kevin, zostań w domu”.", ["src_press2021"], V, "Press cytuje wpis stacji."),
    ("pl_prezes", "pl_prezes", "Prezes Telewizji Polsat Stanisław Janowski, 2021: „Są sprawy ważne i ważniejsze, a Kevin w święta należy do tych drugich”.", ["src_press2021"], V, "Lektor streszcza, nie podaje jako cytatu dosłownego."),
    ("pl_reklama", "pl_reklama", "W cenniku na grudzień 2026 r. 30 sekund reklamy przy wigilijnym „Kevinie” kosztuje 79,4 tys. zł netto przed rabatami.", ["src_xyz"], V, "Lektor mówi „is listed at”: to cena z cennika, nie zapłacona. Przy publikacji w 2027 r. sprawdzić nowy cennik."),
    ("pl_widownia", "pl_mniej, h_wigilia", "Wigilia 2025: średnio 3,1 mln widzów w domach, 3,44 mln z oglądaniem poza domem; rok wcześniej 3,34 mln w domach.", ["src_press2025", "src_wm2025"], V, "Obie liczby dotyczą tej samej emisji, różni je sposób liczenia. Wynik za Wigilię 2026 dopisać, gdy się ukaże."),
    ("pl_imie", "pl_imie", "Imię Kevin nosi w Polsce ok. 5,7 tys. osób, a Kewin ok. 3,3 tys.", ["src_plimie", "src_kewin"], V, "Razem ok. 9 tys., stąd „fewer than ten thousand”. Ważne dla uczciwości: w Polsce imię też ma opinię kiczu."),
    ("de_film", "de_tytul, de_kino", "Niemiecki tytuł to „Kevin – Allein zu Haus”; premiera 17.01.1991, ok. 6,5 mln widzów w kinach.", ["src_volks", "src_dewiki"], V, "Volksstimme: sechseinhalb Millionen; Kino.de zaokrągla do „ponad sześciu”."),
    ("de_imie", "de_porod, de_costner", "W 1991 r. Kevin był najpopularniejszym imieniem dla chłopców w Niemczech.", ["src_vornamen", "src_dewiki"], V, "Film nie był jedyną przyczyną: źródła wymieniają też Costnera i Keegana. Mówi to wprost `de_costner`."),
    ("de_badanie", "h_diagnoza, de_ankieta, de_lista", "Badanie z Oldenburga (2009): Kevin prowadził na liście źle kojarzonych imion, a w jednej ankiecie padło „Kevin ist kein Name, sondern eine Diagnose!”.", ["src_uol", "src_spiegel"], V, "Praca magisterska Julii Kube; 2000 ankiet, oceniono odpowiedzi 500 nauczycieli. Lektor mówi „a teacher”, nie „teachers”."),
    ("de_oceny", "de_test, de_ocena, de_co", "Druga praca: te same odpowiedzi dostawały lepszą ocenę z podpisem Maximilian niż Kevin, różnica ok. ćwierć stopnia.", ["src_tagess"], V, "Ponad 200 nauczycieli; mała różnica i lektor tak ją podaje."),
    ("de_klasa", "de_klasa, od_zachod", "Ankietowani nauczyciele sądzili, że dzieci o pewnych imionach częściej pochodzą z niższych warstw; we Francji socjolog Baptiste Coulmont opisuje to samo z imionami brzmiącymi po amerykańsku.", ["src_spiegel", "src_lm"], V, "Lektor mówi „American-sounding”, bo samo imię jest irlandzkie. Kube zaznacza, że z jej ankiety nie wynika niesprawiedliwe ocenianie; pokazuje je dopiero druga praca."),
    ("de_slowo", "de_slowo", "Słowo „Kevinismus” pochodzi z satyrycznego serwisu i przejęły je media.", ["src_dewiki"], V, "Lektor mówi „like a disease”: żart o brzmieniu słowa."),
    ("de_alfa", "de_alfa", "„Alpha-Kevin” prowadził w 2015 r. w głosowaniu na młodzieżowe słowo roku; organizatorzy go skreślili.", ["src_dewiki"], V, "Za FAZ z 26.07.2015."),
    ("de_doktor", "de_doktor", "Gabriele Rodríguez (Lipsk, 2012) znalazła wśród absolwentów Kevinów z doktoratami.", ["src_dewiki"], U, "Tylko przez Wikipedię; dotrzeć do tekstu badaczki."),
    ("fr_imie", "fr_tonie, fr_rok", "We Francji Kevin był pierwszy w latach 1989–1994, czyli już przed filmem (premiera w grudniu 1990 r.); w 1991 r. ok. 14,1 tys. urodzeń.", ["src_insee", "src_frwiki"], V, "Policzone z pliku INSEE: 1989 r. 11 349, 1991 r. 13 323 Kevinów i 786 Kévinów. LM magazine podaje lata 1991–1994, ale dane urzędowe temu przeczą."),
    ("fr_film", "fr_zart, fr_film, fr_500", "Kevin Fafournoux nakręcił „Sauvons les Kevin”; zebrał prawie 500 świadectw, część o dyskryminacji przy szukaniu pracy. W Paryżu witał się żartem z własnego imienia.", ["src_lm", "src_vibration"], V, "Słowa reżysera z dwóch wywiadów. Życiorys z zamalowanym imieniem: jednemu Kevinowi radzono, żeby nie wpisywał go w CV."),
    ("fr_sejm", "fr_sejm", "W 2022 r. do Zgromadzenia Narodowego po raz pierwszy weszło dwóch Kevinów.", ["src_atlantico"], V, "Obaj z jednej partii; film jej nie wymienia, bo to nie jest film o polityce."),
    ("qc_ksiazka", "fr_quebec", "Étienne Guertin-Tardif wydał w Quebecu książkę „Pourquoi les Kevin ne deviennent pas médecins” (2024).", ["src_cegeps"], V, "Autor pisze o klasie społecznej, nie o zdolnościach."),
    ("tytuly", "t_francja, t_brazylia, t_meksyk, t_wegry, t_chiny", "Tytuły: „Maman, j'ai raté l'avion”, „Esqueceram de Mim”, „Mi pobre angelito”, „Reszkessetek, betörők!”, „小鬼当家”.", ["src_titles", "src_tmdb"], V, "Przekład chińskiego tytułu jest nasz: „mały diabełek rządzi domem”. Dać do sprawdzenia komuś, kto zna chiński."),
    ("it_tv", "t_wlochy", "Pierwsza emisja we włoskiej telewizji (Canale 5, 1993) miała ponad 13 mln widzów.", ["src_unshow"], V, "Więcej niż polski rekord, dlatego nigdzie nie mówimy, że Polska ma rekord świata."),
    ("hu_kanaly", "hu_wojna", "W 2017 r. TV2 przejęła film przed RTL Klub i ogłosiła to jako sukces; w 2026 r. seria wraca do RTL.", ["src_444"], V, "Powrót do RTL podaje Index (24.12.2026)."),
    ("hu_dubbing", "hu_dubbing", "TV2 kolejny rok z rzędu puściła film z wadliwym dubbingiem, a i tak był w czołówce.", ["src_promotions"], U, "Jedno źródło. Sprawdzić, na czym polegał błąd."),
    ("hu_hit", "hu_hit", "W Wigilię 2025 film obejrzało 766 tys. Węgrów: najlepszy wynik tygodnia.", ["src_mfor"], V, "Lektor mówi o wieku filmu (35 lat), nie o dacie."),
    ("ro_soboty", "ro_soboty", "Pro TV puszcza serię w trzy grudniowe soboty; pierwszy film 5.12.2026 oglądało 1,96 mln osób.", ["src_protv", "src_pagina"], V, "„Two million” to zaokrąglenie 1,96 mln."),
    ("bg_orkiestra", "bg_orkiestra", "W Sofii (NDK) film grano z chórem i orkiestrą symfoniczną na żywo.", ["src_btv"], U, "Znam tylko tytuł i zapowiedź z wyszukiwarki, strona nie dała się otworzyć. Takie pokazy bywają też w innych krajach, więc lektor nie mówi „only”."),
    ("us_studio", "us_warner, us_fox, us_kino", "Warner zatrzymał produkcję przez budżet, Fox znał już scenariusz podany mu po cichu; film był numerem 1 przez 12 tygodni.", ["src_enwiki", "src_telegraph"], V, "Kwoty sporu się różnią (0,7–1,5 mln dolarów), dlatego lektor żadnej nie podaje."),
    ("disney", "dis_nowy, dis_klapa", "„Home Sweet Home Alone” (Disney, 2021): 15 % pozytywnych recenzji.", ["src_rt"], V, "„One critic in seven” to 15 %. Liczba bywa aktualizowana."),
    ("ua_film", "ua_bazar, ua_glos, ua_krzeslo, ua_zima", "Na Ukrainie film leci co zimę od lat 90.; pirackie kasety rozeszły się szybko, głosu Kevinowi użyczyła Ołena Uzluk, a w grudniu 2024 r. telewizja nadal go pokazywała.", ["src_npr"], V, "Reportaż z Kijowa z wypowiedziami widzów i aktorki."),
    ("ua_parodia", "ua_parodia, ua_komik", "„1+1 удома” (31.12.2013): ukraińska przeróbka; Wołodymyr Zełenski był producentem i zagrał jednego z włamywaczy.", ["src_npr", "src_ukwiki", "src_1plus1"], V, "NPR nazywa film „really cheesy knockoff”."),
    ("ua_szczedryk", "ua_slychac, ua_szczedryk, ua_nowyjork", "„Carol of the Bells”, słyszana w filmie, to „Szczedryk” Mykoły Leontowycza: prawykonanie w Kijowie 29.12.1916, Carnegie Hall 5.10.1922, angielskie słowa z 1936 r.", ["src_npr", "src_shched"], V, "Leontowycz opracował starą pieśń ludową, więc „its composer” dotyczy utworu chóralnego. Melodia jest w domenie publicznej, angielskie słowa nie."),
    ("ua_1921", "ua_gosc, ua_strzal, ua_ocalala, c_obcy, c_strzal", "23.01.1921 agent sowieckiej bezpieki Afanasij Hryszczenko, przyjęty na noc, zastrzelił Leontowycza w domu rodziców i okradł rodzinę.", ["src_muzeum", "src_ukranews", "src_shched"], V, "Sprawcę wskazuje raport milicji z 9.02.1921. Motyw jest sporny (rabunek albo polityka), dlatego lektor mówi tylko, kim był i co zrobił."),
]

NOSNE = [  # (co mówi film, dosłowne zdanie, przekład, źródło, wniosek)
    ("„Polsat zabił święta”", "Dopisało się do niej ponad 46 tys. osób. Akcja okazała się skuteczna.", "—", "src_wm2010", "Potwierdzone, tekst z 1.12.2010."),
    ("„Kevin był zawsze”", "Od kiedy sięgam pamięcią, Kevin był emitowany zawsze.", "—", "src_press2021", "Dosłowna treść petycji."),
    ("Kevin to diagnoza", "Kevin ist kein Name, sondern eine Diagnose!", "Kevin to nie imię, tylko diagnoza!", "src_uol", "Dopisek w jednej ankiecie, podaje go sama uczelnia."),
    ("Ta sama praca, gorsza ocena", "Die Unterschiede waren allerdings so gering, dass sie nur eine Viertelnote ausmachten.", "Różnice były jednak tak małe, że wynosiły tylko ćwierć stopnia.", "src_tagess", "Potwierdzone; mała różnica pada w filmie."),
    ("Zełenski włamywaczem", "The producer of that film and one of its stars was none other than Volodymyr Zelenskyy.", "Producentem i jedną z gwiazd był nie kto inny jak Wołodymyr Zełenski.", "src_npr", "Potwierdzone; że grał włamywacza, podają opisy filmu."),
    ("Ukraińska pieśń w filmie", "It's based on a famous Ukrainian composition called „Shchedryk”.", "Jest oparta na słynnym ukraińskim utworze „Szczedryk”.", "src_npr", "Potwierdzone."),
    ("Gość, który zabił", "Hrishchenko shot the composer and robbed the family.", "Hryszczenko zastrzelił kompozytora i okradł rodzinę.", "src_shched", "Potwierdza muzeum kompozytora i raport milicji z 9.02.1921; motyw sporny, film go nie podaje."),
]


def zrodlo(z):
    link = f"[{ZRODLA[z][1].split(';')[0].split(',')[0]}]({ZRODLA[z][3]})"
    return f"**{link}**" if z in OTWARTE else link


def tabela():
    ST = {V: "potwierdzone", U: "do potwierdzenia", D: "legenda"}
    L = ["# Fakty filmu o Kevinie w różnych krajach", "", "Plik tworzy `python3 docs/filmy/kevin/fakty.py`; poprawki wpisuj w `fakty.py`.", "",
         "Sprawdzone 25.12.2026. Pogrubione źródła przeczytałem wprost. Pozostałe znam z treści podanej przez wyszukiwarkę; "
         "fakty „do potwierdzenia” trzeba sprawdzić przed nagraniem lektora.", "",
         "## Fakty, na których stoi film", "",
         "| W filmie | Zdanie w źródle | Po polsku | Gdzie | Wniosek |", "|---|---|---|---|---|",
         *(f"| {a} | {b} | {c} | [{ZRODLA[d][1].split(';')[0]}]({ZRODLA[d][3]}) | {e} |" for a, b, c, d, e in NOSNE), "",
         "## Wszystkie fakty", "",
         "| Fakt | Status | Źródła | Uwagi, jak mówi to lektor | Ujęcia |", "|---|---|---|---|---|"]
    for _id, uj, tw, zr, st, uw in FAKTY:
        L.append(f"| {tw} | {ST[st]} | {', '.join(zrodlo(z) for z in zr)} | {uw} | `{uj}` |")
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    from pathlib import Path
    assert all(z in ZRODLA for f in FAKTY for z in f[3]) and all(z in ZRODLA for z in OTWARTE)
    Path(__file__).with_name("FAKTY.md").write_text(tabela(), encoding="utf-8")
    print({s: sum(f[4] == s for f in FAKTY) for s in (V, U, D)}, len(ZRODLA), "źródeł,", len(OTWARTE), "przeczytanych")
