"""Fakty i źródła filmu o początkach „Gwiezdnych wojen” (jedno miejsce: stąd biorą je FAKTY.md i projekt w Studio).

  python3 docs/filmy/gwiezdne-wojny/fakty.py   — FAKTY.md i sprawdzenie, czy każda kwestia ma fakt albo jest oznaczona jako komentarz

Status: VERIFIED — co najmniej dwa niezależne źródła albo wypowiedź samego uczestnika u wydawcy;
UNVERIFIED — tylko źródła wtórne albo rozbieżne: lektor mówi to z zastrzeżeniem albo fakt czeka na potwierdzenie przed nagraniem;
DISPUTED — uczestnicy podają różne wersje, w filmie zawsze z podaniem, kto tak mówi.
Sprawdzone 22.12.2026. Źródła z OTWARTE przeczytane wprost; reszta z treści podanej przez wyszukiwarkę.
"""
import sys
from pathlib import Path

ZRODLA = {  # id: (tytuł, autor albo wydawca, rodzaj, adres)
    "src_taylor": ("Secrets of the Star Wars drafts (fragment książki How Star Wars Conquered the Universe)", "Chris Taylor, przedruk w Salon, 2014", "książka, w niej rozmowa z producentem", "https://www.salon.com/2014/10/03/secrets_of_the_star_wars_drafts_inside_george_lucas_amazing_and_very_different_early_scripts"),
    "src_oral": ("Star Wars: Episode I The Phantom Menace, historia mówiona", "StarWars.com; słowa George'a Lucasa i ekipy", "relacje ludzi", "https://www.starwars.com/news/star-wars-episode-i-the-phantom-menace-oral-history"),
    "src_kurtz": ("Star Wars producer Gary Kurtz interviewed", "Dork Side of the Force, 2014; za rozmową C. Taylora w Mashable", "relacja człowieka", "https://dorksideoftheforce.com/2014/09/28/star-wars-producer-gary-kurtz-interviewed/"),
    "src_aheritage": ("How Star Wars Surprised the World", "David Rapp, American Heritage", "magazyn historyczny", "https://americanheritage.com/content/how-star-wars-surprised-world"),
    "src_illinois": ("Star Wars, wystawa scenariuszy: Script Context", "Biblioteka Uniwersytetu Illinois", "archiwum, dokumenty", "https://exhibits.library.illinois.edu/s/rbml/page/script-context"),
    "src_dog_title": ("When Did the Original Star Wars Become A New Hope?", "Den of Geek, 2022", "prasa branżowa", "https://www.denofgeek.com/movies/when-did-original-star-wars-become-a-new-hope/"),
    "src_inverse": ("Star Wars: A New Hope title change, 1981", "Inverse", "prasa", "https://www.inverse.com/article/43533-star-wars-a-new-hope-title-change-episode-iv-1981-1977"),
    "src_inverse2": ("Star Wars Began With Episode IV", "Sean Hutchinson, Inverse, 2016", "prasa", "https://www.inverse.com/article/13758-star-wars-began-with-episode-iv-and-how-it-explains-our-cinematic-universe-obsession"),
    "src_eden": ("When did Star Wars Chapter 2 become Episode V?", "Terence Eden, 2024; ze skanami stron tytułowych", "dokumenty na skanach", "https://shkspr.mobi/blog/2024/11/when-did-star-wars-chapter-2-become-episode-v/"),
    "src_wiki_sw": ("Star Wars (film)", "Wikipedia (mapa do źródeł: M. Kaminski 2008, s. 504; C. Taylor 2014, s. 169)", "encyklopedia", "https://en.wikipedia.org/wiki/Star_Wars_(film)"),
    "src_studio": ("Statystyki filmu o Nintendo, zakładka Odbiorcy", "Studio YouTube kanału Paper Theatre", "statystyki własne", "https://studio.youtube.com"),
    "src_szostak": ("The Darth Vader Is Luke's Father Twist Was a Late Addition, Confirms Lucasfilm", "Yahoo; Phil Szostak z Lucasfilmu", "relacja człowieka z wytwórni", "https://uk.movies.yahoo.com/lucasfilm-debunks-star-wars-myths-phil-szostak-obi-wan-kenobi-darth-vader-104406706.html"),
    "src_sw50": ("Star Wars Returns to Theaters for 50th Anniversary", "StarWars.com, 5.12.2025", "dokument wytwórni", "https://www.starwars.com/news/star-wars-50th-anniversary-theatrical-release"),
    "src_space": ("The original Star Wars is coming to IMAX for the first time ever in 2027", "Space.com, 14.09.2026", "prasa", "https://www.space.com/entertainment/space-movies-shows/the-original-star-wars-is-coming-to-imax-for-the-first-time-ever-in-2027"),
    "src_wiki_rots": ("Star Wars: Episode III – Revenge of the Sith", "Wikipedia (fabuła i daty premiery)", "encyklopedia", "https://en.wikipedia.org/wiki/Star_Wars:_Episode_III_%E2%80%93_Revenge_of_the_Sith"),
    "src_rots20": ("20 Fun Facts about Star Wars: Revenge of the Sith", "StarWars.com", "strona wytwórni", "https://www.starwars.com/news/star-wars-revenge-of-the-sith-fun-facts-trivia"),
    "src_wiki_esb": ("The Empire Strikes Back", "Wikipedia (mapa do źródeł: J. W. Rinzler, The Making of The Empire Strikes Back)", "encyklopedia", "https://en.wikipedia.org/wiki/The_Empire_Strikes_Back"),
    "src_wiki_tpm": ("Star Wars: Episode I – The Phantom Menace", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/Star_Wars:_Episode_I_%E2%80%93_The_Phantom_Menace"),
    "src_dog_brackett": ("Leigh Brackett and The Empire Strikes Back You Never Saw", "Den of Geek", "prasa branżowa", "https://www.denofgeek.com/movies/star-wars-leigh-brackett-and-the-empire-strikes-back-you-never-saw/"),
    "src_huff": ("Was Darth Vader Not Originally Luke's Father?", "Brian Cronin, HuffPost", "prasa", "https://www.huffpost.com/brian-cronin/was-darth-vader-not-origi_b_7788770.html"),
    "src_lucasfilm": ("Defining Moments: I Am Your Father", "Lucasfilm", "historia firmy, relacje aktorów", "https://www.lucasfilm.com/news/defining-moments-i-am-your-father/"),
    "src_flash": ("Flash Gordon Movie Facts", "Mental Floss", "prasa", "https://www.mentalfloss.com/entertainment/movies/flash-gordon-movie-facts"),
    "src_looper": ("How Star Wars Almost Didn't Happen", "Looper", "prasa", "https://looper.com/63084/star-wars-almost-didnt-happen"),
    "src_gamesradar": ("The Story Behind Star Wars", "GamesRadar; słowa F. F. Coppoli", "relacja człowieka przez prasę", "https://www.gamesradar.com/the-story-behind-star-wars"),
    "src_palm": ("Cartoons and Caricatures", "The Palm, strona restauracji", "strona firmy", "https://thepalm.com/cartoons-and-caricatures"),
    "src_jerz": ("How Copyright Law Gave Us Star Wars", "Dennis G. Jerz, Seton Hill University, 2013; wspomnienie F. F. Coppoli", "relacja człowieka", "https://jerz.setonhill.edu/blog/2013/12/29/how-copyright-law-gave-us-star-wars"),
    "src_whills": ("Journal of the Whills (1973)", "Lost Media Wiki", "archiwum miłośników", "https://lostmediawiki.com/Journal_of_the_Whills_(partially_lost_original_outline_for_Star_Wars;_1973)"),
    "src_bfi": ("Star Wars and The Hidden Fortress", "British Film Institute", "instytut filmowy", "https://www.bfi.org.uk/features/star-wars-conquered-cinema-hidden-fortress"),
    "src_nobody": ("Nobody Wanted Star Wars", "Yahoo Entertainment; słowa George'a Lucasa", "relacja człowieka", "https://www.yahoo.com/entertainment/nobody-wanted-star-wars-george-142451303.html"),
    "src_bio": ("George Lucas and Star Wars facts", "Biography", "prasa", "https://www.biography.com/movies-tv/george-lucas-star-wars-facts"),
    "src_rights": ("How George Lucas Bet on Himself and Won Big with Star Wars", "No Film School", "prasa branżowa", "https://nofilmschool.com/george-lucas-star-wars-rights-gamble"),
    "src_parade": ("George Lucas Gave Up $500,000 in Directing Fees", "Parade", "magazyn", "https://parade.com/entertainment/george-lucas-gave-up-500000-directing-fees-keep-star-wars-merchandising-rights-2012-sold-lucasfilm-disney-4-billion"),
    "src_ilm": ("ILM's Audacious Start in an Empty Warehouse Began 50 Years Ago", "ILM, 2025", "historia firmy", "https://www.ilm.com/?p=40306"),
    "src_d23": ("The Story of Industrial Light & Magic", "D23, Disney", "historia firmy", "https://d23.com/the-story-of-industrial-light-magic-the-company-that-changed-visual-effects-forever/"),
    "src_smithsonian": ("The Real Aerial Battles That Inspired Star Wars", "Air & Space, Smithsonian", "magazyn muzealny", "https://www.smithsonianmag.com/air-space-magazine/air-battles-became-star-wars-1-180975832/"),
    "src_sw_filming": ("On This Day: Star Wars Began Filming 50 Years Ago", "StarWars.com, 2026", "historia firmy", "https://www.starwars.com/news/star-wars-50-filming-begins"),
    "src_depalma": ("Brian De Palma Made Fun of the Force After the First Screening", "SlashFilm", "prasa branżowa", "https://www.slashfilm.com/582243/brian-de-palmas-star-wars-reaction/"),
    "src_thewrap": ("Brian De Palma Refutes Steven Spielberg's Story of the First Star Wars Screening", "TheWrap", "relacja człowieka", "https://thewrap.com/brian-de-palma-refutes-steven-spielberg-star-wars-first-screening-story"),
    "src_marcia": ("Marcia Lucas", "StarWars.com, 2026", "historia firmy, wspomnienie", "https://www.starwars.com/news/marcia-lucas"),
    "src_trench": ("Marcia Lucas and the Trench Run", "Screen Rant", "prasa", "https://screenrant.com/star-wars-new-hope-trench-run-marcia-lucas-edit-save/"),
    "src_missed": ("Why George Lucas Missed the Star Wars Premiere", "SlashFilm; słowa George'a Lucasa", "relacja człowieka", "https://www.slashfilm.com/1412658/star-wars-why-george-lucas-missed-premiere/"),
    "src_hoth": ("A Hotel Served as the Set for Hoth", "SlashFilm", "prasa branżowa", "https://www.slashfilm.com/1329983/star-wars-empire-strikes-back-hoth-set-hotel/"),
    "src_hamill": ("Mark Hamill Interview: The Empire Strikes Back at 40", "StarWars.com", "relacja człowieka", "https://www.starwars.com/news/mark-hamill-interview-empire-strikes-back-40th"),
    "src_storm97": ("How a Storm Wrecked Phantom Menace's Podracers", "CBR", "prasa", "https://www.cbr.com/storm-wrecked-phantom-menace-podracers/"),
    "src_sciflicks": ("Star Wars: Episode I, The Facts", "SciFlicks", "zbiór ciekawostek", "https://www.sciflicks.com/star_wars_the_phantom_menace/facts.html"),
    "src_trailer": ("How The Phantom Menace Teaser Trailer Became a Cinematic Event", "Den of Geek", "prasa branżowa", "https://www.denofgeek.com/movies/star-wars-how-the-phantom-menace-teaser-trailer-became-a-cinematic-event"),
    "src_revisit": ("Revisiting The Phantom Menace", "Yahoo Entertainment", "prasa", "https://www.yahoo.com/entertainment/revisiting-apos-phantom-menace-apos-160035319.html"),
    "src_toofar": ("George Lucas Admitted He Went Too Far After Phantom Menace Screening", "The Hollywood Reporter; za filmem The Beginning, 2001", "film dokumentalny przez prasę", "https://www.hollywoodreporter.com/heat-vision/star-wars-george-lucas-admitted-he-went-far-phantom-menace-screening-1070589"),
    "src_scifinow": ("The Complete Guide to Star Wars Episode I", "SciFiNow", "magazyn", "https://www.scifinow.co.uk/interviews/the-complete-guide-to-star-wars-episode-i-the-phantom-menace/"),
    "src_windu": ("Meet the Other Mace Windu", "Dork Side of the Force", "prasa miłośników", "https://dorksideoftheforce.com/posts/meet-the-other-mace-windu-from-before-the-phantom-menace-01hykjam2maa"),
    "src_graflex": ("How an Antique Camera Flash Became the Most Iconic Star Wars Prop", "PetaPixel, 2017; słowa Rogera Christiana", "relacja człowieka", "https://petapixel.com/2017/02/14/antique-camera-flash-became-iconic-star-wars-prop"),
    "src_christian": ("How I Built the Millennium Falcon", "Roger Christian, CBS/CNN", "relacja człowieka", "https://www.cbs58.com/news/how-i-built-the-millennium-falcon-creating-the-galaxys-fastest-hunk-of-junk"),
    "src_greebles": ("Greebles: How Tiny Details Make a Huge Star Wars Universe", "Den of Geek", "prasa branżowa", "https://www.denofgeek.com/movies/greebles-how-tiny-details-make-a-huge-star-wars-universe/"),
    "src_burtt": ("Meet the Man Who Gave the Lightsaber Its Hum", "Mental Floss; o Benie Burtcie", "prasa", "https://www.mentalfloss.com/article/72003/meet-man-who-gave-lightsaber-its-hum"),
    "src_burtt2": ("How Ben Burtt Designed the Sounds of Star Wars", "Fast Company", "magazyn", "https://www.fastcompany.com/3045177/how-ben-burtt-designed-the-sounds-of-star-wars"),
    "src_dog": ("How George Lucas' Dog Inspired Chewbacca", "Denver Art Museum", "muzeum", "https://www.denverartmuseum.org/en/blog/how-george-lucas-dog-inspired-chewbacca"),
    "src_totalfilm": ("George Lucas Said No to Sequel Trilogy in 2008", "Screen Rant; słowa George'a Lucasa z Total Film", "relacja człowieka przez prasę", "https://screenrant.com/star-wars-sequels-george-lucas-interview-2008/"),
    "src_dog_seq": ("George Lucas, Star Wars & the Changing State of Its Sequels", "Den of Geek, 2014; za M. Kaminskim i pismem Prevue z 1980 r.", "prasa branżowa", "https://www.denofgeek.com/movies/george-lucas-star-wars-the-changing-state-of-its-sequels/"),
    "src_wiki_seq": ("Star Wars sequel trilogy", "Wikipedia (mapa do źródeł: B. J. Jones, George Lucas: A Life)", "encyklopedia", "https://en.wikipedia.org/wiki/Star_Wars_sequel_trilogy"),
    "src_deseret": ("George Lucas Reveals Why He Sold Lucasfilm to Disney", "Deseret News, 2020; słowa Lucasa z książki The Star Wars Archives 1999–2005", "relacja człowieka przez prasę", "https://www.deseret.com/entertainment/2020/12/6/22152570/star-wars-george-lucas-lucasfilm-disney-deal/"),
    "src_variety26": ("George Lucas Says He Had Three More Star Wars Movies to Make", "Variety, 2026; słowa Lucasa z CBS Sunday Morning", "relacja człowieka przez prasę", "https://variety.com/2026/film/news/george-lucas-star-wars-movies-retire-directing-1236872433/"),
    "src_tc": ("George Lucas: I Sold Lucasfilm to Disney to Protect It", "TechCrunch, 30.10.2012; słowa George'a Lucasa", "relacja człowieka przez prasę", "https://techcrunch.com/2012/10/30/george-lucas-i-sold-lucasfilm-to-disney-to-protect-it/"),
    "src_npr12": ("Disney Buys Lucasfilm for $4B", "NPR, 30.10.2012", "prasa z dnia", "https://www.npr.org/sections/thetwo-way/2012/10/30/163976651/the-force-is-strong-with-this-one-disney-buys-lucasfilm-for-4b"),
    "src_space12": ("Disney Buys Lucasfilm, New Star Wars Film in 2015", "Space.com, 30.10.2012; za komunikatem Disneya", "prasa z dnia", "https://space.com/18290-disney-buys-lucasfilm-new-star-wars-film.html"),
    "src_iger": ("George Lucas Felt Betrayed by the Sequel Trilogy, Bob Iger Reveals in New Memoir", "GamesRadar, 2019; cytaty z książki Boba Igera The Ride of a Lifetime", "relacja człowieka przez prasę", "https://www.gamesradar.com/george-lucas-star-wars-sequel-trilogy-7-bob-iger/"),
    "src_whelan": ("Bob Iger Apparently Hated George Lucas' Sequel Trilogy Plans", "The Playlist, 28.11.2026; o książce Robbiego Whelana The House of Mouse", "prasa, źródło anonimowe", "https://theplaylist.net/bob-iger-hated-george-lucas-star-wars-sequel-trilogy-plans-20261128/"),
    "src_kennedy": ("Kathleen Kennedy Claims George Lucas Never Had Sequel Treatments", "GeekTyrant, 2026; za rozmową w Bloombergu", "relacja człowieka przez prasę", "https://geektyrant.com/news/kathleen-kennedy-claims-george-lucas-never-had-star-wars-sequel-trilogy-treatments-but-theres-plenty-of-evidence-saying-otherwise"),
    "src_dog_uw": ("Why Star Wars: Underworld Didn't Happen", "Den of Geek; słowa scenarzystów", "prasa branżowa, relacje", "https://www.denofgeek.com/movies/why-star-wars-underworld-didnt-happen/"),
    "src_space_uw": ("Did You Ever Hear the Tragedy of Star Wars: Underworld?", "Space.com; słowa producenta Ricka McCalluma", "relacja człowieka przez prasę", "https://www.space.com/entertainment/space-movies-shows/did-you-ever-hear-the-tragedy-of-star-wars-underworld-george-lucas-cancelled-star-wars-tv-show"),
    "src_stagecraft": ("The Mandalorian: StageCraft Feature", "StarWars.com; słowa Richarda Bluffa z ILM", "historia firmy", "https://www.starwars.com/news/the-mandalorian-stagecraft-feature"),
    "src_wiki_tv": ("List of Star Wars television series", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/List_of_Star_Wars_television_series"),
    "src_wiki_ch1": ("Chapter 1: The Mandalorian", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/Chapter_1:_The_Mandalorian"),
    "src_zeal": ("Bob Iger Admits Marvel Lost Focus by Making Too Much", "Yahoo Entertainment, 2025; słowa Boba Igera", "relacja człowieka przez prasę", "https://www.yahoo.com/entertainment/articles/disney-boss-bob-iger-admits-213200765.html"),
    "src_toofast": ("Bob Iger Takes Blame for Too Much Star Wars Too Soon", "Empire, 2018; słowa Boba Igera", "relacja człowieka przez prasę", "https://www.empireonline.com/movies/news/disney-ceo-bob-iger-takes-blame-much-star-wars-soon/"),
    "src_julien": ("Original Screenplay from January 1975, copy #4", "Julien's Auctions, 2014; zdjęcia okładki i strony tytułowej", "dokument na zdjęciu", "https://www.bidsquare.com/online-auctions/juliens/original-screenplay-from-january-1975-adventures-of-the-starkiller-episode-one-the-star-wars-by-george-lucas-copy-4-from-the-production-135122"),
    "src_time78": ("George Lucas' Galactic Empire", "Time, 6.03.1978", "prasa z epoki", "https://time.com/archive/6849737/show-business-george-lucas-galactic-empire"),
    "src_prevue": ("Star Wars, cytaty: George Lucas w rozmowie z Jimem Steranko, Prevue nr 42, 1980", "Wikiquote; zapis wywiadu", "relacja człowieka przez prasę", "https://en.wikiquote.org/wiki/Star_Wars"),
    "src_rinzler": ("The Long, Winding and Shapeshifting Trail to Episodes VII, VIII and IX", "J. W. Rinzler z Lucasfilmu, 2012, przedruk w Star Wars News Net", "historyk firmy, z archiwum", "https://www.starwarsnewsnet.com/2012/11/george-lucas-plans-for-future-of-star.html"),
    "src_kaminski": ("Lost Star Wars Stories", "Michael Kaminski, autor The Secret History of Star Wars (kopia jego strony)", "badacz", "http://fd.noneinc.com/secrethistoryofstarwarscom/secrethistoryofstarwars.com/loststarwarsstories.html"),
    "src_thr": ("Bob Iger Reveals George Lucas Felt Betrayed by Disney's Star Wars Plans", "The Hollywood Reporter, 2019; cytaty z książki Igera", "relacja człowieka przez prasę", "https://www.hollywoodreporter.com/movies/movie-features/disneys-bob-iger-says-george-lucas-felt-betrayed-by-star-wars-plans-1242953/"),
    "src_itm": ("George Lucas Felt Betrayed by Disney", "Inside the Magic, 2019; dłuższy fragment książki Igera", "relacja człowieka przez prasę", "https://insidethemagic.net/2019/09/george-lucas-felt-betrayed/"),
    "src_slash": ("How George Lucas Got Edged Out of The Force Awakens", "SlashFilm, 2019; dłuższy fragment książki Igera", "relacja człowieka przez prasę", "https://www.slashfilm.com/569281/george-lucas-the-force-awakens"),
    "src_sr_iger": ("The True Disney Star Wars Story", "Screen Rant, 2019; streszczenie i cytaty z książki Igera", "relacja człowieka przez prasę", "https://screenrant.com/star-wars-disney-true-story-revealed-bob-iger/"),
    "src_short": ("Disney Buys Lucasfilm: The Fight for Creative Control", "Shortform, 2021; streszczenie książki Igera", "streszczenie książki", "https://www.shortform.com/blog/disney-buys-lucasfilm/"),
    "src_cbrew": ("How Disney Bought Lucasfilm", "Cartoon Brew, 2013; fragment reportażu Bloomberg Businessweek", "prasa, rozmowy z uczestnikami", "https://www.cartoonbrew.com/disney/how-disney-bought-lucasfilm-78878.html"),
    "src_abc": ("Disney to Acquire Lucasfilm for $4 Billion", "ABC News, 30.10.2012; za komunikatem Disneya", "prasa z dnia", "https://abcnews.go.com/blogs/business/2012/10/disney-to-acquire-lucasfilms-for-4-billion"),
    "src_kk": ("Kathleen Kennedy Says George Lucas Only Left a Couple of Paragraphs", "The Playlist, 2.10.2026; za Bloomberg Screentime", "relacja człowieka przez prasę", "https://theplaylist.net/kathleen-kennedy-george-lucas-star-wars-sequel-trilogy-treatments-20261002/"),
    "src_kk2": ("George Lucas' Star Wars Sequel Story Rumors Debunked by Kathleen Kennedy", "Yahoo / ComingSoon, 2026; słowa Kathleen Kennedy", "relacja człowieka przez prasę", "https://www.yahoo.com/entertainment/movies/articles/george-lucas-star-wars-sequel-111500379.html"),
}

# przeczytane wprost 22.12.2026
OTWARTE = ("src_looper", "src_gamesradar", "src_palm", "src_taylor", "src_oral", "src_kurtz", "src_aheritage", "src_illinois", "src_dog_title", "src_sw50", "src_space",
           "src_inverse2", "src_eden", "src_wiki_sw", "src_szostak", "src_totalfilm", "src_dog_seq", "src_wiki_seq", "src_deseret",
           "src_variety26", "src_tc", "src_iger", "src_whelan", "src_kennedy", "src_dog_uw", "src_space_uw", "src_stagecraft",
           "src_wiki_tv", "src_zeal", "src_toofast", "src_julien", "src_time78", "src_prevue", "src_rinzler", "src_kaminski",
           "src_thr", "src_itm", "src_slash", "src_sr_iger", "src_short", "src_cbrew", "src_abc", "src_kk", "src_kk2",
           "src_wiki_esb", "src_wiki_tpm")

V, U, D = "VERIFIED", "UNVERIFIED", "DISPUTED"
FAKTY = [  # (id, ujęcia, twierdzenie, źródła, status, uwaga i jak mówi to lektor)
    ("jeden_1975", "b_folder, b_jeden, b_teczka, b_koniec, d_jeden, d_cztery", "Drugi szkic scenariusza (styczeń 1975) nosił tytuł „Adventures of the Starkiller, Episode One: The Star Wars” i miał okładkę ze złotym tłoczeniem.", ["src_julien", "src_taylor"], V, "Najważniejszy fakt filmu. Obejrzałem zdjęcie strony tytułowej egzemplarza nr 4: „(episode one)”, „SECOND DRAFT, January 28, 1975”; okładka jest czerwona, litery złote."),
    ("dwa_1975", "b_dwa, b_naprzod, d_dwa", "Ten sam szkic kończył się zapowiedzią dalszego ciągu: „The Adventures of the Starkiller Episode II: The Princess of Ondos”.", ["src_taylor"], V, "W tym scenariuszu numery szły do przodu: od jedynki do dwójki. Mówimy tylko o nim, bo jest też niedatowany konspekt z innymi numerami (niżej)."),
    ("bez_numeru", "b_premiera, b_gdzie, kina32", "W 1977 r. film wszedł do kin jako samo „Star Wars”, bez numeru i podtytułu; w dniu premiery grały go 32 kina.", ["src_dog_title", "src_aheritage"], V, "Tak samo wznowienia z 1978 i 1979 r."),
    ("cztery_1981", "b_cztery, dopis, d_cztery", "Napis „Episode IV – A New Hope” dodano na wznowienie z kwietnia 1981 r.", ["src_dog_title", "src_inverse"], V, "Jedna starsza książka podaje 1978 r.; Den of Geek i Inverse zgodnie 1981."),
    ("srodek", "kurtz_pomysl, kurtz_srodek, kurtz_serial, serial_srodek, b_podejrzani, b_zart", "Kurtz: rozważali nazwanie filmu „Episode III, IV, or V — something in the middle”, na wzór seriali o Flashu Gordonie, do których wchodziło się w połowie.", ["src_kurtz"], V, "Słowa producenta. „Love letter to walking in late” to nasze ujęcie, nie cytat."),
    ("fox_przeciw", "fox_nie, fox_racja", "Fox nie chciał numeru, bo zmyli widzów. Kurtz: „and actually they were right”.", ["src_kurtz"], V, "Słowa producenta."),
    ("wersja_lucasa", "lucas_wersja, d_calosc", "Lucas od 1979 r. opowiada, że napisał za długi scenariusz, pociął go i sfilmował środkową część.", ["src_taylor", "src_oral"], D, "Lektor mówi „Lucas tells it” i „Lucas has said”. Zdanie „I knew that Darth Vader was Luke Skywalker's father” znam tylko ze Screen Rant (wstęp do wydania książki), więc lektor go nie używa. W rozmowie dla StarWars.com Lucas dodaje, że miał „basically the three scripts. Or at least the material”."),
    ("wersja_kurtza", "kurtz_nieprawda, b_rozne, b_trop1, d_trzy", "Kurtz o tej wersji: „That's not true”; „there wasn't enough material to do other movies”. Taylor: trzy pierwsze szkice to trzy różne historie z podobnymi scenami.", ["src_taylor"], D, "Spór dwóch uczestników. Film staje po stronie papierów, ale podaje wersję Lucasa i jego notatki."),
    ("pietnascie", "uczciwie, c_szuflada", "Lucas miał ok. 15 stron notatek o przeszłości bohaterów z 1976 r. i z nich wyszedł przy Epizodzie I.", ["src_wiki_tpm", "src_scifinow"], V, "Uczciwa kontra do naszej tezy, więc musi zostać w filmie."),
    ("brackett", "brackett_wejscie, brackett_duch, d_inny", "Leigh Brackett napisała szkic dalszego ciągu (luty 1978); ojciec Luke'a jest w nim duchem, a Vader kimś innym.", ["src_wiki_esb", "src_dog_brackett", "src_huff"], V, ""),
    ("brackett_smierc", "brackett_smierc", "Leigh Brackett zmarła na raka kilka tygodni po oddaniu szkicu (marzec 1978).", ["src_wiki_esb", "src_dog_brackett"], V, "Źródła podają 18 albo 24 marca, więc lektor mówi „just weeks after”. Scena poważna."),
    ("ojciec", "lucas_sam, lucas_ojciec, c_sklejone, d_sekret", "W następnym, odręcznym szkicu Lucasa Vader jest ojcem Luke'a.", ["src_szostak", "src_wiki_esb", "src_huff"], V, "Za książką J. W. Rinzlera. Lucas twierdzi, że planował to od początku; Phil Szostak z Lucasfilmu potwierdza, że w szkicach pojawia się to dopiero w kwietniu 1978 r."),
    ("skok", "b_dwojka, numer_piec, liczenie, d_skok", "W 1978 r. dalszy ciąg przeszedł z „Episode II” na „Episode V”.", ["src_eden", "src_inverse2", "src_wiki_sw", "src_wiki_esb"], V, "Najmocniejszy dowód filmu. Obejrzałem oba skany: strona z „Episode II” i strona z „Episode V” (drugi szkic George'a Lucasa) mają tę samą datę, kwiecień 1978. Która powstała pierwsza, nie wiadomo, a rysunek techniczny z 18.12.1978 ma jeszcze „Episode II”."),
    ("maszynopis", "lucas_znika", "Maszynopis pomijał tajemnicę; Lucas tłumaczył to obawą przed przeciekami.", ["src_wiki_esb"], U, "Znam to tylko z Wikipedii, która cytuje książkę J. W. Rinzlera (s. 38–59). **Do sprawdzenia w książce przed nagraniem.**"),
    ("szostka", "b_szesc, d_szostka", "Istnieje odręczny konspekt, w którym pierwszy film to „Episode Six”: część I jest wstępem, II–IV to wojny klonów, V epilog.", ["src_eden", "src_rinzler", "src_inverse2"], V, "Obejrzałem skan: żółta kartka w linie, bez daty. J. W. Rinzler z Lucasfilmu umieszcza go w czasie planu na 12 filmów, czyli ok. 1978 r."),
    ("falszywa", "plan_falsz, plan_hamill", "Aktor w kostiumie dostał fałszywą kwestię, a Hamill poznał prawdziwą tuż przed ujęciem.", ["src_lucasfilm", "src_wiki_esb"], V, "Brzmienie fałszywej kwestii różni się w źródłach, więc lektor go nie podaje."),
    ("premiera_1980", "kino_1980", "Film z 1980 r. zaczyna się napisem „Episode V” i ujawnia, kto jest ojcem.", ["src_dog_title", "src_lucasfilm"], V, ""),
    ("flash", "flash_chce, flash_odmowa, flash_dlaczego", "Lucas chciał przerobić „Flasha Gordona”, ale praw nie dostał.", ["src_flash", "src_jerz"], V, "Powód jest sporny: Kurtz mówił o cenie, Lucas o Fellinim. Lektor podaje obie wersje."),
    ("wlasny", "flash_wlasny", "Coppola wspominał, że Lucas powiedział wtedy: „Well, I'll just invent my own”.", ["src_jerz", "src_flash"], V, "Wspomnienie, dlatego „as Francis Ford Coppola remembers it”."),
    ("flash_rok", "flash_odmowa", "Rozmowa o prawach do „Flasha Gordona” była w 1971 r.: Lucas i Coppola zajrzeli do King Features, szukając pieniędzy na „American Graffiti”.", ["src_looper", "src_gamesradar"], V, "Tylko rok na zawieszce, lektor go nie mówi. Looper podaje rok wprost, GamesRadar stawia obiad przed sierpniem 1971 r."),
    ("palm", "flash_wlasny", "Coppola pamiętał, że Lucas powiedział to przy obiedzie w nowojorskiej restauracji Palm. Jej ściany pokrywały rysunki rysowników King Features, czyli firmy, która mu odmówiła.", ["src_gamesradar", "src_palm"], V, "Tylko dekoracja: ściana w rysunkach, własnych, bez postaci z komiksów. Lektor o tym nie mówi."),
    ("whills", "whills_dwie, whills_agent, whills_zasiew, d_agent", "Pierwsza próba ze stycznia 1973 r.: dwie odręczne strony o niejakim Mace Windy; agent nic z nich nie zrozumiał.", ["src_illinois", "src_whills"], V, ""),
    ("windu", "windu, windu_lata", "W 1999 r. w Epizodzie I pojawia się Mace Windu.", ["src_illinois", "src_windu", "src_wiki_tpm"], V, "Od 1973 do 1999 r. minęło 26 lat. Puenta filmu."),
    ("kurosawa", "forteca, roboty", "Pierwsze streszczenie fabuły (1973) mocno czerpało z „Ukrytej fortecy” Kurosawy; dwaj chłopi stali się dwoma robotami.", ["src_bfi", "src_taylor"], V, ""),
    ("odmowy", "studia_nie, a_brama, a_odmowy", "United Artists i Universal nie wzięły filmu.", ["src_nobody", "src_bio"], V, "O odmowie Disneya piszą nieliczni i bez źródła, więc jej nie ma."),
    ("ladd", "ladd_tak, a_ladd", "Alan Ladd Jr. z Foxa nie rozumiał filmu, ale wierzył w Lucasa.", ["src_nobody", "src_taylor"], V, "Według Lucasa."),
    ("prawa", "prawa_zabawki, prawa_splata, b_weto", "Fox zostawił Lucasowi prawa do dalszych ciągów, bo uważał je za mało warte; przy następnym filmie nie miał głosu w sprawach twórczych.", ["src_rights", "src_parade", "src_wiki_esb"], V, "Kwoty w źródłach się różnią, więc w filmie ich nie ma."),
    ("krew", "szkice_krew", "Lucas: „When I sit down, I bleed on the page”.", ["src_illinois"], V, ""),
    ("szkice", "szkic_general, szkic_syn, szkic_dziewczyna", "W pierwszym szkicu Luke był starym generałem, w drugim wrażliwym młodym artystą, a wiosną 1975 r. przez parę miesięcy młodą kobietą.", ["src_taylor"], V, "Wszystko z jednego rozdziału książki."),
    ("fox_stop", "fox_stop", "W październiku 1975 r. Fox wstrzymał projekt do grudniowego zebrania zarządu.", ["src_taylor"], V, ""),
    ("budzet", "a_budzet, d_budzet", "Początkowy budżet wynosił 8,5 mln dolarów.", ["src_aheritage"], V, "Szkice A i D."),
    ("efekty", "fox_efekty, ilm_magazyn", "Fox zamknął dział efektów, więc Lucas założył własny warsztat w magazynie w Van Nuys, ze studentami, artystami i majsterkowiczami.", ["src_taylor", "src_d23", "src_ilm"], V, ""),
    ("wojna", "wojna_film", "Zanim były gotowe efekty, Lucas wklejał w ich miejsce walki lotnicze nagrane ze starych filmów wojennych.", ["src_smithsonian"], V, ""),
    ("tunezja", "pustynia_deszcz, pustynia_wiatr", "Tunezja, marzec 1976: pierwszy zimowy deszcz od 50 lat, wichura zniszczyła dekoracje, a robot przez cały dzień przejechał kilka stóp.", ["src_aheritage", "src_sw_filming"], V, ""),
    ("anglicy", "hala_smiech", "Brytyjska ekipa nie brała filmu poważnie.", ["src_aheritage"], V, "Tak samo wspominali Harrison Ford i Kenny Baker."),
    ("lepiej", "a_lepiej", "Lucas do aktorów: „let's do it again, only this time… do it better”.", ["src_aheritage"], V, "Tylko szkic A."),
    ("garstka", "ilm_garstka", "Po powrocie ze zdjęć zastał ponad połowę budżetu efektów wydaną i garstkę gotowych ujęć.", ["src_aheritage"], V, "Liczba jest rozbieżna (3, 4 albo 7), dlatego „a handful of shots”."),
    ("szpital", "szpital, a_przysiega", "Następnego dnia trafił na noc do szpitala z bólami w klatce i obiecał sobie, że nie wyreżyseruje już żadnego filmu.", ["src_aheritage"], V, "Scena poważna. Obietnicy nie dotrzymał: Epizod I reżyserował sam."),
    ("montaz", "montaz_kosz, montaz_troje", "Pierwszy montaż odrzucono; film złożyli od nowa Marcia Lucas, Richard Chew i Paul Hirsch.", ["src_trench", "src_marcia"], V, "Marcia Lucas zmarła w maju 2026 r.; pokazujemy ją z szacunkiem."),
    ("pokaz", "pokaz_cisza, pokaz_depalma", "Pokaz dla przyjaciół w lutym 1977 r. wypadł chłodno; według Spielberga De Palma ostro skrytykował tekst otwarcia.", ["src_depalma", "src_thewrap"], D, "De Palma mówi, że to „not really true” i że był łagodniejszy. Dlatego „as Steven Spielberg tells it”."),
    ("napis", "pokaz_nowy, b_slowa", "De Palma i Jay Cocks przepisali tekst otwarcia na kilka miesięcy przed premierą.", ["src_depalma"], V, ""),
    ("kina", "a_kina", "Kina nie chciały filmu; Fox wiązał go z zamówieniem na „The Other Side of Midnight”.", ["src_bio", "src_aheritage"], U, "Tylko szkic A. Potwierdzić przed nagraniem."),
    ("kolejka", "premiera_zapomnial, premiera_kolejka", "Lucas zapomniał o dniu premiery i zobaczył kolejkę z restauracji po drugiej stronie ulicy.", ["src_missed", "src_aheritage"], V, "Jego własne słowa."),
    ("drugi", "fox_drugi, finansuje", "Fox chciał dalszego ciągu; Lucas sfinansował go z zysków i kredytu, a klapa mogła go zrujnować.", ["src_kurtz", "src_wiki_esb"], V, ""),
    ("norwegia", "snieg79", "Zdjęcia w Norwegii (marzec 1979) zaczęły się w śnieżycy; część ujęć zrobiono spod drzwi hotelu.", ["src_hamill", "src_hoth"], V, "„Najgorszą burzę od pół wieku” podaje tylko Wikipedia, więc lektor tak nie mówi. Tylko szkic A."),
    ("przerwa", "czekanie, czekanie_dzieci, a_sam_sobie", "Po trzecim filmie (1983) minęło 16 lat; Lucas: „I wanted to raise my kids, so I retired”.", ["src_oral"], V, "Jego własne słowa."),
    ("technika", "tanie, wielkie", "Lucas: pierwsze trzy filmy były zaplanowane tanio (pustynie, lasy, mało statystów), a do początku historii brakowało techniki: „I had cities, but I couldn't build models that big”.", ["src_oral"], V, "Drugi powód kolejności 4-5-6 przed 1-2-3, jego słowami."),
    ("dinozaury", "dinozaury", "W 1993 r. firma Lucasa pokazała komputerowe dinozaury w „Parku Jurajskim”.", ["src_oral", "src_wiki_tpm"], V, ""),
    ("listopad", "siada", "1 listopada 1994 r. Lucas zaczął pisać Epizod I.", ["src_oral"], V, ""),
    ("sam_placi", "a_nikt", "Epizod I sfinansował sam, bez akcjonariuszy i szefów studia nad sobą.", ["src_revisit"], V, "Tylko szkic A."),
    ("za_daleko", "a_za_daleko", "Po pokazie roboczym Lucas: „I may have gone too far in a few places”.", ["src_toofar"], V, "Nagrane w filmie dokumentalnym The Beginning. Tylko szkic A."),
    ("burza97", "burza97", "W 1997 r. burza znów zniszczyła dekoracje w Tunezji; Lucas uznał to za dobry znak.", ["src_storm97", "src_sciflicks", "src_wiki_tpm"], V, "Sama burza pewna. „Dobry znak” podaje jedno słabsze źródło: potwierdzić przed nagraniem."),
    ("zwiastun", "zwiastun", "W listopadzie 1998 r. widzowie płacili za bilet, żeby zobaczyć sam zwiastun; część wychodziła przed filmem.", ["src_wiki_tpm", "src_trailer"], V, ""),
    ("jeden_1999", "jeden_1999, a_rekord", "Epizod I wszedł do kin 19 maja 1999 r. i zarobił ponad 28 mln dolarów pierwszego dnia.", ["src_oral", "src_wiki_tpm"], V, ""),
    ("luty_2027", "luty_2027", "19 lutego 2027 r. wraca do kin odnowiona wersja kinowa z 1977 r.", ["src_sw50", "src_space"], V, "Gizmodo podaje 17 lutego, wytwórnia 19. Żadne źródło nie pisze wprost, że napis będzie bez numeru, dlatego „the version from before the number”. Kwestia ma sens tylko przed premierą filmu o tym czasie: przy późniejszej publikacji do zmiany."),
    ("graflex", "c_lampa, c_sklep, d_lampa", "Rękojeść miecza to uchwyt starej lampy błyskowej; Roger Christian znalazł je w zakurzonym pudle w londyńskim sklepie.", ["src_graflex"], V, "Który to był sklep, źródła się różnią, dlatego tylko „in London”. Szkice C i D."),
    ("kokpit", "c_zlom, c_kokpit, d_kokpit", "Kokpit statku zbudowano z części samolotów i silników odrzutowych ze złomu.", ["src_christian"], V, "Słowa Rogera Christiana. Szkice C i D."),
    ("modele", "c_modele", "Statki oklejano częściami z zestawów modelarskich, między innymi czołgów.", ["src_greebles"], V, "Tylko szkic C."),
    ("dzwieki", "c_dzwiek, c_maszt, c_oddech", "Dźwięk miecza to silnik projektora i telewizor, strzał to młotek i odciąg masztu radiowego, a oddech to aparat nurkowy.", ["src_burtt", "src_burtt2"], V, "Tylko szkic C."),
    ("pies", "c_pies, c_obroza", "Pies Lucasa, Indiana, jeździł na przednim fotelu i podsunął pomysł na drugiego pilota; imię dostał potem inny bohater.", ["src_dog"], V, "Tylko szkic C."),
    ("napis_seriale", "c_napis", "Przewijany tekst na początku jest wzorowany na serialach o Flashu Gordonie.", ["src_kurtz"], V, "Tylko szkic C."),
    # ── szkic D: sprzedaż i 7-8-9 ──
    ("wniosek_ojciec", "d_wniosek", "Numer V i ojciec pojawiają się w tym samym drugim szkicu Lucasa z kwietnia 1978 r. Że jedno wymusiło drugie, to wniosek z dat.", ["src_eden", "src_szostak", "src_wiki_sw"], V, "Lektor mówi to wprost: „The dates suggest…, though we found no quote from Lucas”. Tak samo rozumuje badacz Michael Kaminski. Drugiej połowy zdania nie wolno wyciąć."),
    ("nie_2008", "d_nie2008", "Lucas w 2008 r.: „There will definitely be no Episodes VII–IX. That's because there isn't any story. I mean, I never thought of anything!”", ["src_totalfilm", "src_wiki_seq"], V, "Rozmowa z Total Film. Najmocniejsze zdanie dla tezy o improwizacji."),
    ("dwanascie", "d_dwanascie, d_bilans", "W 1978 r. plan mówił o dwunastu filmach, a w 1980 r. Lucas ograniczył go do dziewięciu.", ["src_time78", "src_prevue", "src_rinzler", "src_kaminski", "src_dog_seq", "src_wiki_seq"], V, "„Time” z 1978 r.: „Star Wars II and the ten, count 'em, ten other planned sequels”. Lucas w 1980 r.: „Essentially, there were twelve films. It's a nine-part saga”. Poprawka: liczba pochodzi od Lucasa, a nie z prasy. Ok. 2006 r. zrzucił na media tylko „trzy trylogie” („created by the media, not me”), a sam mówił o nich wiele razy. Po „szóstce” uznał sagę za skończoną. Filmów głównej sagi jest dziś dziewięć."),
    ("sniadanie", "d_sniadanie", "W maju 2011 r. Bob Iger zapytał Lucasa przy śniadaniu w zamkniętej na tę okazję restauracji, czy sprzeda firmę. Lucas: „I'm not ready to pursue that now. But when I am, I'd love to talk”.", ["src_cbrew", "src_sr_iger", "src_short"], V, "Omlet Lucasa i jogurt Igera są w reportażu Businessweeka. Umowa pod serwetką to nasza inscenizacja."),
    ("telefon", "d_telefon", "Siedem miesięcy później Lucas sam się odezwał i był gotów rozmawiać.", ["src_sr_iger", "src_short"], V, "Za książką Igera."),
    ("ster", "d_sterowanie, d_doradca", "Lucas chciał zachować kontrolę nad historią i rozmowy dwa razy stanęły. W końcu zgodził się tylko doradzać, a Disney nie musiał go słuchać.", ["src_sr_iger", "src_short", "src_itm"], V, "Iger: „he reluctantly agreed to be available to consult with us at our request (…) we would be under no obligation”."),
    ("zmiana_2012", "d_zmiana", "Przed sprzedażą Lucas sam zaczął następną trylogię i rozmawiał z aktorami.", ["src_deseret", "src_variety26", "src_wiki_seq"], V, "Jego słowa: „I was starting the next trilogy; I talked to the actors”. Czyli „nie chciał 7-8-9” jest prawdą tylko do ok. 2012 r."),
    ("corka", "d_corka", "Zrezygnował, bo trylogia to 10 lat, a spodziewał się córki: „I'd rather raise my daughter and enjoy life for a while”.", ["src_deseret"], V, "Drugi powód z 2026 r.: chciał jeszcze zbudować muzeum (src_variety26)."),
    ("sprzedaz", "d_sprzedaz", "30.10.2012 Disney ogłosił kupno Lucasfilmu za 4,05 mld dolarów; firma należała w całości do Lucasa.", ["src_abc", "src_npr12", "src_space12", "src_tc"], V, ""),
    ("prawa_w_umowie", "d_prawa", "Razem z firmą przeszły prawa do dalszych ciągów, które Lucas zatrzymał w latach 70.", ["src_abc", "src_space12"], V, "Disney kupił całą firmę, właściciela praw do marki. Kartka z kapelusza to nasza inscenizacja, powrót rekwizytu z 1:17."),
    ("ochrona", "d_ochrona", "Lucas chciał oddać firmę „a larger entity which could protect it”.", ["src_tc"], V, "Jego słowa z dnia sprzedaży."),
    ("siodemka", "d_siodemka", "Tego samego dnia Disney zapowiedział Epizod VII na 2015 r., a potem kolejne części.", ["src_space12", "src_npr12"], V, "Dlatego 7-8-9 powstały mimo wcześniejszego „nie”: Lucas zmienił zdanie, a prawo do decyzji sprzedał."),
    ("konspekty", "d_koperty, d_konspekty", "Iger: Lucas skończył konspekty trzech filmów i przysłał trzy kopie. Disney je kupił z zapisem, że nie musi ich użyć.", ["src_itm", "src_thr", "src_slash"], V, "Trzy redakcje cytują ten sam fragment: „three copies of the outlines”, „we would not be contractually obligated to adhere to the plot lines”. Lektor mówi, że to pamiętnik Igera."),
    ("akapity", "d_akapity", "Kathleen Kennedy, następna szefowa Lucasfilmu: „We had a couple of paragraphs. He didn't really have story treatments”.", ["src_kk", "src_kk2", "src_kennedy"], D, "Kontra do wersji Igera; film podaje obie i mówi „Either way”. Dwa akapity wypadające z segregatora to nasza inscenizacja."),
    ("obietnica", "d_obietnica, d_spotkanie", "Iger: Lucas uznał kupno konspektów za „a tacit promise”, a na jednym z pierwszych spotkań o „siódemce” zrozumiał, że to nie jego historia.", ["src_thr", "src_slash", "src_whelan"], V, "„Early on (…) it dawned on him that we weren't using one of the stories he submitted”. Dlatego „an early meeting”, a nie „the first”."),
    ("zdrada", "d_zdrada", "Iger: „George felt betrayed”.", ["src_thr", "src_iger", "src_itm"], V, "Pięć redakcji cytuje to samo zdanie z książki. „Last rejection” to nasz komentarz."),
    ("nic_nowego", "d_nowego", "Po pokazie „siódemki” Lucas powiedział: „There's nothing new”.", ["src_thr", "src_slash", "src_sr_iger"], V, "Wersja Igera, dlatego lektor mówi „in Iger's telling”. Samego Igera mogło tam nie być: pokaz urządziła Kathleen Kennedy."),
    ("widownia", "sub_liczba", "88,0 % czasu oglądania filmu o Nintendo przypadło na osoby bez subskrypcji.", ["src_studio"], V, "Studio YouTube, zrzut reżysera z 25.12.2026, 21:42 (ok. 36 h po publikacji). To udział w czasie oglądania, nie w liczbie osób, dlatego lektor mówi „of my last film's watch time”. Przed publikacją sprawdzić, czy „last film” to dalej Nintendo i czy liczba się nie zmieniła."),
    ("pojedynek", "d_pojedynek, d_ojciec05", "W Epizodzie III (premiera kinowa 19 maja 2005 r.) Obi-Wan pokonuje Anakina na wulkanicznej planecie, a Anakin zostaje złoczyńcą. Od odręcznego szkicu z kwietnia 1978 r. minęło 27 lat.", ["src_wiki_rots", "src_rots20", "src_szostak"], V, "Wersji, że Lucas opowiadał o pojedynku nad wulkanem już w 1977 r., nie potwierdziliśmy w tekście wywiadu (tylko wspomnienia z drugiej ręki), dlatego lektor o tym nie mówi."),
    ("trzy_2026", "d_trzy2026", "Lucas w 2026 r.: „I had three more ‘Star Wars’ to make”.", ["src_variety26"], V, "Jego słowa z CBS Sunday Morning."),
]

# kwestie bez nowego twierdzenia: pytania, wnioski i zdania-mosty lektora
KOMENTARZ = {"zap_1", "zap_5", "zap_6", "b_pytanie", "b_tytul", "b_regal", "trzy_puste", "b_sens", "zna_koniec", "a_numer", "a_pytanie",
             "a_tytul", "a_cisza", "a_bilans", "a_koniec", "c_zarzut", "c_numer", "c_pytanie", "c_tytul", "c_stawka", "c_wyrok", "c_ale",
             "c_koniec", "d_pytanie", "sub_prosba", "sub_final", "d_tytul", "d_notatki", "d_plan", "d_koniec"}

# szkic D: co jeszcze potwierdzić przed nagraniem (znacznik ⚠ pokazują SCENARIUSZ.md i Studio); 22.12.2026 puste
PRZED_LEKTOREM = {}

SPRAWDZONE = [  # dwanaście flag z pierwszej wersji szkicu D: (ujęcie, wynik, jak sprawdzone)
    ("d_jeden", "potwierdzone", "Obejrzałem zdjęcie strony tytułowej egzemplarza nr 4: „(episode one)”, 28 stycznia 1975."),
    ("d_skok", "zmieniona kwestia", "Obejrzałem dwie strony tytułowe z tą samą datą, kwiecień 1978: jedna „Episode II”, druga „Episode V”. Zamiast „within months” lektor mówi właśnie to."),
    ("d_wniosek", "potwierdzone jako wniosek", "„Episode V” stoi na tym samym szkicu, w którym pojawia się ojciec. Cytatu Lucasa nadal nie ma i lektor to mówi."),
    ("lucas_wersja", "potwierdzone jako jego wersja", "Lucas w 1980 r.: „I took the screenplay and divided it into three stories”."),
    ("kurtz_nieprawda", "potwierdzone jako jego wersja", "Słowa Kurtza w książce Taylora: „That's not true”."),
    ("d_szostka", "zmieniona kwestia", "Obejrzałem skan: odręczna żółta kartka bez daty. Doszło słowo „handwritten”."),
    ("d_dwanascie", "poprawiony błąd", "Dwunastu filmów nie wymyśliła prasa: mówił o nich sam Lucas (1978 i 1980). Kwestia napisana od nowa."),
    ("d_konspekty", "zmieniona kwestia", "Fragment książki Igera przeczytany w trzech redakcjach, a kontra Kathleen Kennedy ma własne zdanie."),
    ("d_zdrada", "potwierdzone", "To samo zdanie z książki Igera cytuje pięć redakcji. Samej książki nie miałem w ręku."),
    ("d_polka", "wycięte", "Wątek seriali wypadł."),
    ("d_siedem", "wycięte", "Wątek seriali wypadł."),
    ("d_zalew", "wycięte", "Kwestia z 7:23 wypadła."),
]

NA_SHORTSA = [  # sprawdzone fakty spoza osi filmu: (fakt, źródła, uwaga)
    ("Lucas od 2005 r. szykował własny serial aktorski i miał co najmniej 50 scenariuszy.", ["src_dog_uw", "src_space_uw"], "Den of Geek podaje 50, producent Rick McCallum ponad 60."),
    ("Odcinek był „bigger than the films” i kosztowałby ok. 40 mln dolarów, więc scenariusze poszły na półkę.", ["src_space_uw"], "Jedno źródło: słowa McCalluma z podcastu."),
    ("Dopiero ściana ekranów z ILM pozwoliła taki serial nakręcić.", ["src_stagecraft"], "Słowa Richarda Bluffa z ILM."),
    ("Disney+ ruszył razem z pierwszym serialem, a dziś jest ich siedem.", ["src_wiki_tv", "src_zeal"], "Policzyć jeszcze raz przed użyciem."),
    ("Pierwszy serial wychodził w tygodniowych rozdziałach, jak „Flash Gordon”, którego Lucas nie mógł kupić.", ["src_wiki_ch1", "src_wiki_tv"], "Najlepsza klamra na Shortsa."),
    ("Iger przyznał, że robili „too much, too fast”.", ["src_toofast"], "2018 r., mówił o filmach, nie o serialach."),
]

NOSNE = [  # fakty, na których stoi film: (co mówimy, zdanie w źródle, po polsku, źródło, wniosek)
    ("W 1975 r. ten film nazywał się „Episode One”", "Now titled “Adventures of the Starkiller, Episode One: The Star Wars,” … Lucas wrapped it in a gold-embossed folder", "Nosił teraz tytuł „Przygody Starkillera, epizod pierwszy: Gwiezdne wojny”; Lucas oprawił go w teczkę ze złotym tłoczeniem.", "src_taylor",
     "Potwierdzone w książce Taylora."),
    ("Szkic zapowiadał Epizod II", "It promises a sequel: “The Adventures of the Starkiller Episode II: The Princess of Ondos,”", "Zapowiada ciąg dalszy: „Epizod II: Księżniczka Ondos”.", "src_taylor",
     "Potwierdzone. Najmocniejszy dowód, że numery nie zaczynały się od środka."),
    ("Środkowy numer był zabawą", "We were toying with the idea of calling it Episode III, IV, or V — something in the middle.", "Bawiliśmy się myślą, żeby nazwać go epizodem III, IV albo V, czymś ze środka.", "src_kurtz",
     "Potwierdzone słowami producenta."),
    ("Fox się nie zgodził", "Fox hated that idea. They said it'll really confuse the audience — and actually they were right.", "Foxowi się to nie podobało. Mówili, że zmyli widzów, i właściwie mieli rację.", "src_kurtz",
     "Potwierdzone słowami producenta."),
    ("Kurtz przeczy wersji o pociętym scenariuszu", "“That's not true,” Kurtz says bluntly … “there wasn't enough material to do other movies.”", "„To nieprawda” – mówi Kurtz bez ogródek; „nie było dość materiału na inne filmy”.", "src_taylor",
     "Jego słowa przeciw słowom Lucasa. Film podaje obie strony."),
    ("Dalszy ciąg przeskoczył z II na V", "STAR WARS Episode II … APRIL 1978 / STAR WARS Episode V … SECOND DRAFT BY GEORGE LUCAS … April 1978", "Dwie strony tytułowe z kwietnia 1978 r.: na jednej epizod II, na drugiej (drugi szkic George'a Lucasa) epizod V.", "src_eden",
     "Obejrzane na skanach. Tę samą zmianę opisują książki Kaminskiego i Taylora."),
    ("Ojciec pojawia się dopiero w 1978 r.", "Darth Vader is not Luke Skywalker's father until the April 1, 1978 second draft", "Darth Vader nie jest ojcem Luke'a aż do drugiego szkicu z 1 kwietnia 1978 r.", "src_szostak",
     "Potwierdza pracownik Lucasfilmu. Że to właśnie ojciec wymusił nowe numery, to wniosek (tak pisze badacz M. Kaminski), a nie słowa Lucasa."),
    ("Dlaczego początek czekał", "Episode I wasn't doable for a long time, so I waited until we had the technology to do it.", "Epizodu I długo nie dało się zrobić, więc czekałem, aż będzie technika.", "src_oral",
     "Potwierdzone słowami Lucasa."),
    ("Mace Windy, 1973", "Journal of the Whills I featured the character “Mace Windy, a revered Jedi-Bendu of Ophuchi”", "W pierwszym „Dzienniku Whillów” występował Mace Windy, czczony Jedi-Bendu z Ophuchi.", "src_illinois",
     "Potwierdzone w opisie wystawy scenariuszy."),
    ("Lucas wykluczył 7-8-9", "There will definitely be no Episodes VII–IX. That's because there isn't any story. I mean, I never thought of anything!", "Na pewno nie będzie epizodów VII–IX, bo nie ma żadnej historii. Nigdy nic nie wymyśliłem!", "src_totalfilm",
     "Potwierdzone; rozmowa z Total Film z 2008 r."),
    ("…a potem sam je zaczął i odpuścił", "At that time, I was starting the next trilogy; I talked to the actors … Finally, I decided I'd rather raise my daughter and enjoy life for a while.", "Zaczynałem wtedy następną trylogię, rozmawiałem z aktorami. W końcu uznałem, że wolę wychowywać córkę i trochę pocieszyć się życiem.", "src_deseret",
     "Potwierdzone jego słowami."),
    ("Disney miał inną historię", "George knew we weren't contractually bound to anything, but he thought that our buying the story treatments was a tacit promise that we'd follow them", "George wiedział, że umowa do niczego nas nie zobowiązuje, ale uznał kupno konspektów za cichą obietnicę.", "src_iger",
     "Wersja Igera; Kathleen Kennedy podważa, że konspekty były pełne."),
    ("Dwanaście, potem dziewięć", "Essentially, there were twelve films. It's a nine-part saga that has a beginning, a middle and an end.", "W zasadzie było dwanaście filmów. To dziewięcioczęściowa saga, która ma początek, środek i koniec.", "src_prevue",
     "Słowa Lucasa z 1980 r.; dwunastkę podał też „Time” w 1978 r."),
    ("Kontra Kathleen Kennedy", "We had a couple of paragraphs. He didn't really have story treatments.", "Mieliśmy parę akapitów. On właściwie nie miał konspektów.", "src_kk2",
     "Jej słowa z 2026 r., w filmie jednym zdaniem."),
]


def zrodlo(z):
    link = f"[{ZRODLA[z][1].split(';')[0].split(',')[0]}]({ZRODLA[z][3]})"
    return f"**{link}**" if z in OTWARTE else link


def tabela():
    ST = {V: "potwierdzone", U: "niepewne", D: "sporne"}
    L = ["# Fakty filmu o początkach „Gwiezdnych wojen”", "",
         "Plik tworzy `python3 docs/filmy/gwiezdne-wojny/fakty.py`; poprawki wpisuj w `fakty.py`.", "",
         "Sprawdzone 22.12.2026. Pogrubione źródła przeczytałem wprost. Pozostałe znam z treści podanej przez wyszukiwarkę; fakty z oznaczeniem "
         "„niepewne” trzeba potwierdzić przed nagraniem lektora, a „sporne” lektor zawsze podaje z informacją, kto tak mówi.", "",
         "## Fakty, na których stoi film", "",
         "| W filmie | Zdanie w źródle | Po polsku | Gdzie | Wniosek |", "|---|---|---|---|---|",
         *(f"| {a} | {b} | {c} | [{ZRODLA[d][1].split(';')[0]}]({ZRODLA[d][3]}) | {e} |" for a, b, c, d, e in NOSNE), "",
         "## Wszystkie fakty", "",
         "| Fakt | Status | Źródła | Jak mówi to lektor, uwagi | Ujęcia |", "|---|---|---|---|---|"]
    for _id, uj, tw, zr, st, uw in FAKTY:
        L.append(f"| {tw} | {ST[st]} | {', '.join(zrodlo(z) for z in zr)} | {uw} | `{uj}` |")
    L += ["", "## Dwanaście flag szkicu D: jak zostały sprawdzone", "", "| Ujęcie | Wynik | Jak |", "|---|---|---|",
          *(f"| `{k}` | {w} | {j} |" for k, w, j in SPRAWDZONE), "",
          "## Odłożone na Shortsa", "", "Sprawdzone fakty, które nie popychają osi filmu (wątek seriali wycięty 22.12.2026).", "",
          "| Fakt | Źródła | Uwaga |", "|---|---|---|",
          *(f"| {f} | {', '.join(zrodlo(z) for z in zr)} | {u} |" for f, zr, u in NA_SHORTSA)]
    return "\n".join(L) + "\n"


def pokrycie():
    """Kwestie bez faktu i bez oznaczenia KOMENTARZ oraz klucze, których nie ma w żadnym szkicu."""
    sys.path.insert(0, str(Path(__file__).resolve().parent / "szkice"))
    from warianty import WARIANTY
    kwestie = {x["k"] for W in WARIANTY.values() for _a, _s, uj in W["akty"] for x in uj if x["kw"]}
    opisane = {k.strip() for f in FAKTY for k in f[1].split(",")}
    return sorted(kwestie - opisane - KOMENTARZ), sorted((opisane | KOMENTARZ) - kwestie)


if __name__ == "__main__":
    Path(__file__).with_name("FAKTY.md").write_text(tabela(), encoding="utf-8")
    bez, nieznane = pokrycie()
    print({s: sum(f[4] == s for f in FAKTY) for s in (V, U, D)}, len(FAKTY), "faktów,", len(ZRODLA), "źródeł, nieużyte:",
          sorted(set(ZRODLA) - {z for f in FAKTY for z in f[3]} - {z for f in NA_SHORTSA for z in f[1]}))
    print("kwestie bez faktu:", bez or "brak", "| klucze spoza szkiców:", nieznane or "brak")
    sys.exit(1 if bez or nieznane else 0)
