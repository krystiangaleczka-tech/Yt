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
    "src_szostak": ("The Darth Vader Is Luke's Father Twist Was a Late Addition, Confirms Lucasfilm", "Yahoo; Phil Szostak z Lucasfilmu", "relacja człowieka z wytwórni", "https://uk.movies.yahoo.com/lucasfilm-debunks-star-wars-myths-phil-szostak-obi-wan-kenobi-darth-vader-104406706.html"),
    "src_sw50": ("Star Wars Returns to Theaters for 50th Anniversary", "StarWars.com, 5.12.2025", "dokument wytwórni", "https://www.starwars.com/news/star-wars-50th-anniversary-theatrical-release"),
    "src_space": ("The original Star Wars is coming to IMAX for the first time ever in 2027", "Space.com, 14.09.2026", "prasa", "https://www.space.com/entertainment/space-movies-shows/the-original-star-wars-is-coming-to-imax-for-the-first-time-ever-in-2027"),
    "src_wiki_esb": ("The Empire Strikes Back", "Wikipedia (mapa do źródeł: J. W. Rinzler, The Making of The Empire Strikes Back)", "encyklopedia", "https://en.wikipedia.org/wiki/The_Empire_Strikes_Back"),
    "src_wiki_tpm": ("Star Wars: Episode I – The Phantom Menace", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/Star_Wars:_Episode_I_%E2%80%93_The_Phantom_Menace"),
    "src_dog_brackett": ("Leigh Brackett and The Empire Strikes Back You Never Saw", "Den of Geek", "prasa branżowa", "https://www.denofgeek.com/movies/star-wars-leigh-brackett-and-the-empire-strikes-back-you-never-saw/"),
    "src_huff": ("Was Darth Vader Not Originally Luke's Father?", "Brian Cronin, HuffPost", "prasa", "https://www.huffpost.com/brian-cronin/was-darth-vader-not-origi_b_7788770.html"),
    "src_lucasfilm": ("Defining Moments: I Am Your Father", "Lucasfilm", "historia firmy, relacje aktorów", "https://www.lucasfilm.com/news/defining-moments-i-am-your-father/"),
    "src_flash": ("Flash Gordon Movie Facts", "Mental Floss", "prasa", "https://www.mentalfloss.com/entertainment/movies/flash-gordon-movie-facts"),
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
}

# przeczytane wprost 22.12.2026
OTWARTE = ("src_taylor", "src_oral", "src_kurtz", "src_aheritage", "src_illinois", "src_dog_title", "src_sw50", "src_space",
           "src_inverse2", "src_eden", "src_wiki_sw", "src_szostak",
           "src_wiki_esb", "src_wiki_tpm")

V, U, D = "VERIFIED", "UNVERIFIED", "DISPUTED"
FAKTY = [  # (id, ujęcia, twierdzenie, źródła, status, uwaga i jak mówi to lektor)
    ("jeden_1975", "b_folder, b_jeden, b_teczka, b_koniec", "Drugi szkic scenariusza (styczeń 1975) nosił tytuł „Adventures of the Starkiller, Episode One: The Star Wars” i leżał w teczce ze złotym tłoczeniem.", ["src_taylor"], V, "Najważniejszy fakt filmu, w książce opartej na rozmowach i papierach. Przed nagraniem warto obejrzeć skan strony tytułowej."),
    ("dwa_1975", "b_dwa, b_naprzod", "Ten sam szkic kończył się zapowiedzią dalszego ciągu: „The Adventures of the Starkiller Episode II: The Princess of Ondos”.", ["src_taylor"], V, "W tym scenariuszu numery szły do przodu: od jedynki do dwójki. Mówimy tylko o nim, bo jest też niedatowany konspekt z innymi numerami (niżej)."),
    ("bez_numeru", "b_premiera, b_gdzie, kina32", "W 1977 r. film wszedł do kin jako samo „Star Wars”, bez numeru i podtytułu; w dniu premiery grały go 32 kina.", ["src_dog_title", "src_aheritage"], V, "Tak samo wznowienia z 1978 i 1979 r."),
    ("cztery_1981", "b_cztery, dopis", "Napis „Episode IV – A New Hope” dodano na wznowienie z kwietnia 1981 r.", ["src_dog_title", "src_inverse"], V, "Jedna starsza książka podaje 1978 r.; Den of Geek i Inverse zgodnie 1981."),
    ("srodek", "kurtz_pomysl, kurtz_srodek, kurtz_serial, serial_srodek, b_podejrzani, b_zart", "Kurtz: rozważali nazwanie filmu „Episode III, IV, or V — something in the middle”, na wzór seriali o Flashu Gordonie, do których wchodziło się w połowie.", ["src_kurtz"], V, "Słowa producenta. „Love letter to walking in late” to nasze ujęcie, nie cytat."),
    ("fox_przeciw", "fox_nie, fox_racja", "Fox nie chciał numeru, bo zmyli widzów. Kurtz: „and actually they were right”.", ["src_kurtz"], V, "Słowa producenta."),
    ("wersja_lucasa", "lucas_wersja", "Lucas od 1979 r. opowiada, że napisał za długi scenariusz, pociął go i sfilmował środkową część.", ["src_taylor", "src_oral"], D, "Lektor mówi „Lucas says”. W rozmowie dla StarWars.com Lucas dodaje, że miał „basically the three scripts. Or at least the material”."),
    ("wersja_kurtza", "kurtz_nieprawda, b_rozne, b_trop1", "Kurtz o tej wersji: „That's not true”; „there wasn't enough material to do other movies”. Taylor: trzy pierwsze szkice to trzy różne historie z podobnymi scenami.", ["src_taylor"], D, "Spór dwóch uczestników. Film staje po stronie papierów, ale podaje wersję Lucasa i jego notatki."),
    ("pietnascie", "uczciwie, c_szuflada", "Lucas miał ok. 15 stron notatek o przeszłości bohaterów z 1976 r. i z nich wyszedł przy Epizodzie I.", ["src_wiki_tpm", "src_scifinow"], V, "Uczciwa kontra do naszej tezy, więc musi zostać w filmie."),
    ("brackett", "brackett_wejscie, brackett_duch", "Leigh Brackett napisała szkic dalszego ciągu (luty 1978); ojciec Luke'a jest w nim duchem, a Vader kimś innym.", ["src_wiki_esb", "src_dog_brackett", "src_huff"], V, ""),
    ("brackett_smierc", "brackett_smierc", "Leigh Brackett zmarła na raka kilka tygodni po oddaniu szkicu (marzec 1978).", ["src_wiki_esb", "src_dog_brackett"], V, "Źródła podają 18 albo 24 marca, więc lektor mówi „just weeks after”. Scena poważna."),
    ("ojciec", "lucas_sam, lucas_ojciec, c_sklejone", "W następnym, odręcznym szkicu Lucasa Vader jest ojcem Luke'a.", ["src_szostak", "src_wiki_esb", "src_huff"], V, "Za książką J. W. Rinzlera. Lucas twierdzi, że planował to od początku; Phil Szostak z Lucasfilmu potwierdza, że w szkicach pojawia się to dopiero w kwietniu 1978 r."),
    ("skok", "b_dwojka, numer_piec, liczenie", "W 1978 r. dalszy ciąg przeszedł z „Episode II” na „Episode V”.", ["src_eden", "src_inverse2", "src_wiki_sw", "src_wiki_esb"], V, "Najmocniejszy dowód filmu. Sam skok jest pewny (skany, dwie książki). Dzień nie: jedni wskazują kwiecień, inni sierpień 1978, a rysunek techniczny z 18.12.1978 ma jeszcze „Episode II”. Dlatego „within months”."),
    ("maszynopis", "lucas_znika", "Maszynopis pomijał tajemnicę; Lucas tłumaczył to obawą przed przeciekami.", ["src_wiki_esb"], U, "Znam to tylko z Wikipedii, która cytuje książkę J. W. Rinzlera (s. 38–59). **Do sprawdzenia w książce przed nagraniem.**"),
    ("szostka", "b_szesc", "Istnieje wczesny konspekt, w którym pierwszy film to „Episode Six”: część I jest wstępem, II–IV to wojny klonów, V epilog.", ["src_eden", "src_inverse2"], V, "Uczciwa kontra: Lucas myślał o przeszłości bohaterów wcześniej niż w 1978 r. Data konspektu nieznana, dlatego „undated”."),
    ("falszywa", "plan_falsz, plan_hamill", "Aktor w kostiumie dostał fałszywą kwestię, a Hamill poznał prawdziwą tuż przed ujęciem.", ["src_lucasfilm", "src_wiki_esb"], V, "Brzmienie fałszywej kwestii różni się w źródłach, więc lektor go nie podaje."),
    ("premiera_1980", "kino_1980", "Film z 1980 r. zaczyna się napisem „Episode V” i ujawnia, kto jest ojcem.", ["src_dog_title", "src_lucasfilm"], V, ""),
    ("flash", "flash_chce, flash_odmowa, flash_dlaczego", "Lucas chciał przerobić „Flasha Gordona”, ale praw nie dostał.", ["src_flash", "src_jerz"], V, "Powód jest sporny: Kurtz mówił o cenie, Lucas o Fellinim. Lektor podaje obie wersje."),
    ("wlasny", "flash_wlasny", "Coppola wspominał, że Lucas powiedział wtedy: „Well, I'll just invent my own”.", ["src_jerz", "src_flash"], V, "Wspomnienie, dlatego „as Francis Ford Coppola remembers it”."),
    ("whills", "whills_dwie, whills_agent, whills_zasiew", "Pierwsza próba ze stycznia 1973 r.: dwie odręczne strony o niejakim Mace Windy; agent nic z nich nie zrozumiał.", ["src_illinois", "src_whills"], V, ""),
    ("windu", "windu, windu_lata", "W 1999 r. w Epizodzie I pojawia się Mace Windu.", ["src_illinois", "src_windu", "src_wiki_tpm"], V, "Od 1973 do 1999 r. minęło 26 lat. Puenta filmu."),
    ("kurosawa", "forteca, roboty", "Pierwsze streszczenie fabuły (1973) mocno czerpało z „Ukrytej fortecy” Kurosawy; dwaj chłopi stali się dwoma robotami.", ["src_bfi", "src_taylor"], V, ""),
    ("odmowy", "studia_nie, a_brama, a_odmowy", "United Artists i Universal nie wzięły filmu.", ["src_nobody", "src_bio"], V, "O odmowie Disneya piszą nieliczni i bez źródła, więc jej nie ma."),
    ("ladd", "ladd_tak, a_ladd", "Alan Ladd Jr. z Foxa nie rozumiał filmu, ale wierzył w Lucasa.", ["src_nobody", "src_taylor"], V, "Według Lucasa."),
    ("prawa", "prawa_zabawki, prawa_splata, b_weto", "Fox zostawił Lucasowi prawa do dalszych ciągów, bo uważał je za mało warte; przy następnym filmie nie miał głosu w sprawach twórczych.", ["src_rights", "src_parade", "src_wiki_esb"], V, "Kwoty w źródłach się różnią, więc w filmie ich nie ma."),
    ("krew", "szkice_krew", "Lucas: „When I sit down, I bleed on the page”.", ["src_illinois"], V, ""),
    ("szkice", "szkic_general, szkic_syn, szkic_dziewczyna", "W pierwszym szkicu Luke był starym generałem, w drugim wrażliwym młodym artystą, a wiosną 1975 r. przez parę miesięcy młodą kobietą.", ["src_taylor"], V, "Wszystko z jednego rozdziału książki."),
    ("fox_stop", "fox_stop", "W październiku 1975 r. Fox wstrzymał projekt do grudniowego zebrania zarządu.", ["src_taylor"], V, ""),
    ("budzet", "a_budzet", "Początkowy budżet wynosił 8,5 mln dolarów.", ["src_aheritage"], V, "Tylko szkic A."),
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
    ("graflex", "c_lampa, c_sklep", "Rękojeść miecza to uchwyt starej lampy błyskowej; Roger Christian znalazł je w zakurzonym pudle w londyńskim sklepie.", ["src_graflex"], V, "Który to był sklep, źródła się różnią. Tylko szkic C."),
    ("kokpit", "c_zlom, c_kokpit", "Kokpit statku zbudowano z części samolotów i silników odrzutowych ze złomu.", ["src_christian"], V, "Słowa Rogera Christiana. Tylko szkic C."),
    ("modele", "c_modele", "Statki oklejano częściami z zestawów modelarskich, między innymi czołgów.", ["src_greebles"], V, "Tylko szkic C."),
    ("dzwieki", "c_dzwiek, c_maszt, c_oddech", "Dźwięk miecza to silnik projektora i telewizor, strzał to młotek i odciąg masztu radiowego, a oddech to aparat nurkowy.", ["src_burtt", "src_burtt2"], V, "Tylko szkic C."),
    ("pies", "c_pies, c_obroza", "Pies Lucasa, Indiana, jeździł na przednim fotelu i podsunął pomysł na drugiego pilota; imię dostał potem inny bohater.", ["src_dog"], V, "Tylko szkic C."),
    ("napis_seriale", "c_napis", "Przewijany tekst na początku jest wzorowany na serialach o Flashu Gordonie.", ["src_kurtz"], V, "Tylko szkic C."),
]

# kwestie bez nowego twierdzenia: pytania, wnioski i zdania-mosty lektora
KOMENTARZ = {"zap_1", "zap_5", "zap_6", "b_pytanie", "b_tytul", "b_regal", "trzy_puste", "b_sens", "zna_koniec", "a_numer", "a_pytanie",
             "a_tytul", "a_cisza", "a_bilans", "a_koniec", "c_zarzut", "c_numer", "c_pytanie", "c_tytul", "c_stawka", "c_wyrok", "c_ale",
             "c_koniec"}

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
    ("Dalszy ciąg przeskoczył z II na V", "Multiple early screenplay drafts of Star Wars were subtitled “Episode One”, and early drafts of Empire were called “Episode II”.", "Wczesne szkice „Gwiezdnych wojen” miały podtytuł „Episode One”, a wczesne szkice „Imperium” nazywały się „Episode II”.", "src_wiki_sw",
     "Za książkami Kaminskiego (s. 504) i Taylora (s. 169); skany stron tytułowych pokazuje Terence Eden."),
    ("Ojciec pojawia się dopiero w 1978 r.", "Darth Vader is not Luke Skywalker's father until the April 1, 1978 second draft", "Darth Vader nie jest ojcem Luke'a aż do drugiego szkicu z 1 kwietnia 1978 r.", "src_szostak",
     "Potwierdza pracownik Lucasfilmu. Że to właśnie ojciec wymusił nowe numery, to wniosek (tak pisze badacz M. Kaminski), a nie słowa Lucasa."),
    ("Dlaczego początek czekał", "Episode I wasn't doable for a long time, so I waited until we had the technology to do it.", "Epizodu I długo nie dało się zrobić, więc czekałem, aż będzie technika.", "src_oral",
     "Potwierdzone słowami Lucasa."),
    ("Mace Windy, 1973", "Journal of the Whills I featured the character “Mace Windy, a revered Jedi-Bendu of Ophuchi”", "W pierwszym „Dzienniku Whillów” występował Mace Windy, czczony Jedi-Bendu z Ophuchi.", "src_illinois",
     "Potwierdzone w opisie wystawy scenariuszy."),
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
          sorted(set(ZRODLA) - {z for f in FAKTY for z in f[3]}))
    print("kwestie bez faktu:", bez or "brak", "| klucze spoza szkiców:", nieznane or "brak")
    sys.exit(1 if bez or nieznane else 0)
