# Dziennik poprawek: czego nauczył nas każdy film

Reżyser 1.12.2026 (Shorts „Litwa 1992”): „Zapisz wszystko, co edytowaliśmy, w jakimś dzienniku, żeby następne filmy były
coraz to lepsze”. Tu trafia **każda poprawka**, którą reżyser (albo przysłana przez niego ocena Gemini lub ChatGPT)
zlecił po obejrzeniu filmu, razem z przyczyną i zasadą, która ma ją uprzedzić następnym razem. Dziennik pracy w Studio
mówi, *co* zrobiono w danym projekcie; ten rozdział mówi, *czego się z tego nauczyliśmy* — dla wszystkich filmów.

**Jak używać**
- **Przed nowym filmem albo Shortsem** przeczytaj listę kontrolną na dole i ostatnie dwa wpisy filmów — zanim powstanie
  rozpiska i pierwszy rysunek.
- **Po każdej poprawce reżysera** dopisz wiersz do tabeli filmu: kiedy, co było nie tak (słowami reżysera albo oceny), jak
  poprawione, zasada na przyszłość i gdzie ją zapisano (Wytyczne, rozdział Podręcznika, kod silnika). Nowa klasa błędu →
  też nowa zasada w Wytycznych i wiersz w tabeli „Skąd te zasady”.
- Ocena Gemini jest wiążąca (rozdział 12); ChatGPT — rada do rozważenia. „Czemu…?” o kadrze to pytanie: najpierw
  wyjaśnij i zaproponuj, zmień po „tak”.

## Litwa 1992 — Shorts „Olympic Bronze in Grateful Dead Shirts” (1–2.12.2026)

Gałąź `litwa-1992`, Studio `prj_131a2330628f401a`, karta `docs/filmy/litwa-1992/KARTA.md`. Od otwarcia do gotowego
Shortsa: ok. 40 tur poprawek, z czego większość dała się przewidzieć — stąd lista kontrolna niżej.

### Otwarcie (hak i paradoks)

| Co było nie tak | Jak poprawione | Zasada na przyszłość (gdzie zapisana) |
|---|---|---|
| Lalki na trzystopniowym podium za małe na telefonie | Kadr na dwa stopnie, kamera ×1,4–1,55 | Postać w Shortsie co najmniej ok. 1/4 wysokości kadru; szeroki plan tylko na chwilę (rozdz. 12) |
| Tabliczki nad głowami chowały się pod lambrekinem przy najeździe | Tabliczka obok głowy | Znak przy postaci liczyć w kadrze po najeździe kamery, nie w planie sceny |
| Kościotrup za lalkami, gag niewidoczny | Kościotrup, kosz i piłka przed lalkami | Rekwizyt gagu zawsze przed postaciami (Wytyczne 1.32) |
| Napis ucięty w środku wyrażenia („Olympic \| bronze”, „from the \| Soviet Union”, „NBA star went \| knocking”) | Ręczny podział `render.PODZIAL` | Każdą kwestię z napisem przejrzeć w arkuszu; cięcie po przecinku, nigdy w środku wyrażenia |
| Medal „wisiał w powietrzu” przy obrocie lalki jak kartka | Skala medalu idzie za `flip` lalki | Wszystko, co lalka nosi, obraca się razem z nią |
| Tabliczka „BARCELONA 1992” zasłaniała medale i twarz | Po lewej, tuż pod połową ekranu, znika przed medalem | Tabliczka nie stoi na tym, co ma być widać w tej samej chwili |
| Scena „nie na cały ekran” | Otwór sceny do y 1214, napisy na scenie | Standard kadru Shortsa (rozdz. 12) |
| „Czemu go nie rozciągniesz do samego dołu?” — zrobione bez pytania, reżyser: „Zostaw tak” | Cofnięte | „Czemu…?” o kadrze: wyjaśnij, zaproponuj, zmień po „tak” |
| Gemini: tie-dye ma być w pierwszej sekundzie; paradoks w pierwszych 15 s | Zerwanie dresów w 0,5 s, oba otwarcia jedno po drugim | Hak = obraz puenty w 1. sekundzie |
| Gemini: 0:07–0:10 „postać stoi statycznie” | Kozłowanie, gest na każdym słowie, flesze, konfetti, pchnięcia kamery | Gest albo zdarzenie na każdym akcentowanym słowie, także po haku |
| Gemini: złoty medal zlewał się z koszulką | Ciemny obrys, poświata złota, iskry | Rekwizyt-puenta ma kontrast z tłem i strojem |
| Reżyser: choreografia równoważni (piłka zza głowy po ramionach) | Piłka po łamanej bark → dłoń, przechył ciała | Choreografię reżysera rozpisać na chwile i sprawdzić w klatkach co 0,05 s |
| Gemini: 1–4 s bez ruchu po zerwaniu dresów | Flaga i machanie na „Lithuania”, skok na „went up”, flesze na „Olympic” | j.w. — przerwa w akcji dłuższa niż ok. 1 s to błąd |
| Gemini: napis zasłaniał numer „3” na podium | Kadr wyżej, numery tuż pod obrzeżem | Tekst na dekoracji w całości nad paskiem napisów (rozdz. 12, Wytyczne) |
| Gemini: „IT'S COMPLICATED” 0,2 s przed końcem ujęcia | Plansza z piłką, ok. 1,6 s | Plansza gagu ≥ 1,5 s przed przejściem |

### Produkcja (ujęcia 3–11)

| Co było nie tak | Jak poprawione | Zasada na przyszłość (gdzie zapisana) |
|---|---|---|
| Klon: „N.B.A.” z kropkami dawało pauzy (kwestia 6,2 s zamiast 4,2) | Wymowa „N B A” | Skróty literowane bez kropek w `WYMOWA` |
| Klon: „San Fran… cisco” z przerwą w słowie, Whisper tego nie wykrył | Podejście bez dziury | Oprócz Whispera profil głośności podejścia — przerwa w środku słowa to błąd (rozdz. 7) |
| Whisper słyszał złe słowa („High dye”, „let's weigh near”, „the old” zamiast „their old”) | Nowe podejścia innym ziarnem | Napisy = lektor: każda różnica słów to nowe nagranie |
| Po krótszym nagraniu wydarzenia ścisnęły się (trzy drzwi w 0,5 s) | Drzwi przebudowane pod słowa | Po każdym nowym nagraniu przeliczyć chwile i obejrzeć arkusz |
| Gagi po kwestii miały 0,3–0,8 s na przeczytanie | Gag na końcu kwestii, wydłużenia `WYDLUZ` | Dymek i plansza: 0,25 s na słowo + 0,8 s (Wytyczne) |
| Tabliczki przy kamerze jadącej za postacią wypadały za kadr | `tab(klamra=False)` | Dociąganie tabliczki do otworu sceny działa tylko przy stałej kamerze |
| „BLOCKADE” zasłaniała napis „USSR” | Przesunięta | Tabliczka nie wchodzi na inne napisy |
| Litwin padał w lewo za kadr | Upadek w stronę akcji | Kierunek ruchu sprawdzić w klatce, nie w kodzie |
| Osiem tabliczek „1988 GOLD” nachodziło na siebie | Złote medale nad głowami + jedno zdjęcie | Więcej niż 3 tabliczki naraz → znak obrazkowy zamiast słów |
| Podłoga z zestawu „Bonnie and Clyde” (kontrola filmu) | Własny parkiet z liniami, beton, deski sceny | Każdy film ma własne arkusze (Wytyczne 1.33) |
| Kontrola scenografii skopiowana z poprzedniego filmu nie znała dekoracji | Przepisana na dekoracje filmu | Po kopii silnika przepisać `kontrola_scenografii.py` |
| Napisy przy dole kadru „wciąż nisko nad przyciskami” (Gemini) | Pasek niższy, dół ok. 78 % | Standard napisów (rozdz. 12) |
| Mały Litwin ginął przy olbrzymach (Gemini) | Najazd kamery na niego | Gag skali → najazd na małą postać |
| Ogonek po puencie (Gemini) | Koniec krótszy, kurtyna na ostatniej klatce | Po ostatnim słowie tylko gest i kurtyna |
| „Czemu Rosja jest pusta?” — mapa gubiła Rosję na zbliżeniu | Wielokąt na arkusz, gdy zahacza o okno | Każdy poziom mapy obejrzeć w najbliższym zbliżeniu (Wytyczne) |
| Ocena ChatGPT: sprawdzić fakty (garaż, $5,000, 20 000 koszulek) | Źródła w karcie | Każda liczba i scena z faktu ma źródło w karcie przed rysunkiem |
| Napisy USA, EUN, LTU na strojach odbite lustrzanie u lalek zwróconych w lewo | Drugi arkusz korpusu z napisem w odbiciu; napis na kurtce poza przednią ręką | Napis na stroju czyta się z każdej strony (Wytyczne 1.34) |
| Gemini 2.12: 0:42–0:44 Litwin przy olbrzymach „bardzo drobny, ginie w ruchu” | Kadr ×1,12 bliżej na niego, Litwin wyższy (300), plama reflektora | Mała postać w scenie z olbrzymami: bliższy kadr i światło na niej od pierwszej klatki, nie dopiero przy gagu |
| Po najeździe kamery wynik „127–76” znikał za kadrem po 0,15 s | Tablica zjeżdża na sznurkach razem z najazdem, odjeżdża przy gagu | Liczba, o której mówi lektor, zostaje w kadrze ≥ 0,8 s także przy ruchu kamery |
| Gemini 2.12: złoto na jasnym tle (0:12–0:14) | Prawie czarny, szerszy obrys i cienki jasny pierścień wokół złotego medalu | Rekwizyt-puenta: podwójny obrys (ciemny + jasny), żeby odcinał się od każdego tła |
| Reżyser: metal w garażu „w naszym stylu, ale piosenki Spooky Scary Skeletons” | Własny „taniec kościotrupów”: riff z trytonem, ksylofon z kości, melodia własna | Cudza piosenka (Content ID) → własny utwór w jej klimacie; powiedz reżyserowi dlaczego |
| Reżyser: „do pierwszego domku idzie bardzo wolno, a do następnych mega szybko” (45 px/s, potem 1500 px/s) | Chód równym tempem: pierwsze pukanie na „NBA”, drugie na „knocking on doors”, podpis od wejścia | Postać idąca przez kilka przystanków: policz px/s każdego odcinka — różnica ponad ok. 2× to błąd, chyba że to zamierzony zryw |
| Reżyser: zaczepka „WHY ARE OLYMPIANS IN TIE-DYE?” zła — „ludzie nie wiedzą, co to tie-dye” | Cztery propozycje, wybrana „OLYMPIC BRONZE IN / ROCK BAND SHIRTS?” (blisko tytułu filmu) | Zaczepka i tytuł bez słów, których przeciętny widz nie zna (żargon, moda, nazwy niszowe); najlepiej echo tytułu |

### Pomysły reżysera dodane w trakcie (do powtarzania w następnych filmach)

| Co dodane | Jak zrobione | Na przyszłość |
|---|---|---|
| Biała świecąca linia biegnąca po granicach państwa, od prawej do lewej, kończy się przy kraju bohatera | `mapa_lt.kontur_zsrr` (krawędzie niewspólne dla republik) + `ujecia.granica_zsrr` | Mapa z granicą: linia glow obiega kraj i kończy na bohaterze opowieści |
| Sąsiadka macha z ciemnego okna | Czarna szyba + popiersie z ręką | Tło żyje: postać w oknie, kot, tramwaj |
| Chłopak zrzuca piłkę z okna na głowę | Łuk na czubek głowy, odbicie w dół ulicy | Gag z góry (okno, balkon) zamiast uderzenia w futrynę |
| Metal w garażu, machanie głowami | `efekty_lt.metal`, przez bramę głucho | Muzyka w kadrze (zespół, radio) brzmi z miejsca: przez ścianę stłumiona |
| Lektor łagodnie cichnie pod grającą muzyką | `dane.LEKTOR_EASE_OUT` (−5 dB w 0,8 s) | Ostatnie słowo pod głośną muzyką w kadrze: ease-out lektora |
| Uderzenie w talerz na końcu kwestii | Talerz crash, pałeczka, drżenie kamery | Akcent dźwięku w obrazie: koniec kwestii = uderzenie |
| Piłka za kadrem „trafia kota” | Uderzenie i wrzask kota za kadrem | Gag dźwiękowy za kadrem — tani i skuteczny |
| Dwutakt i rzut do kosza, „+2” | Kroki, wyskok, łuk do obręczy | Postać na początku sceny robi coś swojego, zanim spotka ją puenta |
| Olbrzym wbija małego w parkiet | Zamach, `sink`, dziura, drzazgi, łatka parkietu zasłania dół postaci | „Wbity w ziemię”: łatka tej samej podłogi na planie lalki, wszystko nad paskiem napisów |

### Dźwięk

- Nowy rodzaj muzyki (jam, chorał ZSRR, metal) — próbka do zgody reżysera przed Studio (rozdz. 8). Zgody nie wolno
  wywnioskować z innego polecenia („daj klip do uploadu”) — do Studio dopiero po wyraźnym „muzyka i efekty też mają być”.
- Poziom muzyki jak w poprzednim Shortsie (ok. −26 dB RMS); głośna muzyka w kadrze (metal) do ok. −19 dB.
- Whisper na miksie po każdej zmianie dźwięku: trzask ognia i dzwonki pod pierwszym słowem robiły z „Tie-dye” „I die” —
  efekty przejścia kończą się przed pierwszym słowem następnego ujęcia.
- Mocne uderzenia (crash, „bonk”) sprawdzić na szczycie: powyżej 1,0 przed miksowaniem przesterowują.

## Imam — Shorts „skok” cięty z długiego filmu (2.12.2026)

Gałąź `dune`, `output/szamil-diuna/shorts.py skok`, karta `docs/filmy/szamil-diuna/KARTA_SHORTSA_skok.md`. Wersja 1
(45 s, zimne otwarcie od skoku, kurtyna) → reżyser: „nudny”, do tego oceny Gemini i ChatGPT → wersja 2 (30 s).

| Co było nie tak | Jak poprawione | Zasada na przyszłość (gdzie zapisana) |
|---|---|---|
| Reżyser: „nudny” (45 s: Gimry z datą, przedstawienie Szamila, kurtyna) | 30 s, sama linia akcji: śmierć → skok → ucieczka → Diuna | Shorts cięty z filmu: 25–30 s, jedna linia akcji; zdania z datą i przedstawienia postaci wypadają pierwsze (rozdz. 10) |
| Gemini: brak wątku Diuny, choć tytuł długiego filmu go obiecuje | Zaczepka „HE JUMPED BAYONETS / AND LANDED IN DUNE?”, zdanie-most z robakiem, plansza DUNE | Shorts z filmu niesie hasło tytułu długiego filmu w zaczepce od 1. klatki i w ostatnich zdaniach (rozdz. 10) |
| Gemini: skok w otwarciu i drugi raz w opowieści spowalnia | Liniowo, skok raz | Otwarcie A nie pokazuje ruchu, który potem wraca w opowieści; dublowanie tylko innego ujęcia tego samego zdarzenia (rozdz. 12) |
| Gemini: kurtyna wchodzi powoli, koniec bez domknięcia | Bez kurtyny; ostatni gag (hak ściąga fremena) i twarde cięcie pod pętlę | Koniec Shortsa: mocne zdanie albo gag i twarde cięcie; po ostatnim słowie nic, co zajmuje sekundę bez treści (rozdz. 12) |
| ChatGPT: dać nagrane pytanie z 1:34 filmu i planszę DUNE | Pytanie „…doing on a desert planet?” na końcu, plansza zjeżdża na „desert planet” | Pytanie-hak długiego filmu (bez odpowiedzi) to najlepszy koniec Shortsa z filmu: prowadzi do powiązanego filmu (rozdz. 10) |
| Własne (arkusz klatek): obraz ujęcia „pytanie” to rzeka z jeźdźcem, Diuna pojawia się dopiero po pytaniu | Nagranie pytania na obrazie „zamiany” (pustynia zapada się w śnieżne góry), `lektor` w `shorts.py` | Kwestia w Shortsie musi mieć swój obraz: przed użyciem obejrzeć arkusz ujęcia; jeśli obraz nie pasuje, kłaść nagranie na ujęcie, które pokazuje to samo (rozdz. 10) |

## Joulupukki — długi film „Before Santa, a Goat Knocked on Your Door” (od 2.12.2026)

Gałąź `joulupukki`, Studio `prj_b85e1236437442b2`, karta `docs/filmy/joulupukki/KARTA.md`. Kąt i długość (ok. 5:30) z rozmowy
reżysera z Gemini; trzy szkice, wybrany B „Puk, puk”.

| Co było nie tak | Jak poprawione | Zasada na przyszłość (gdzie zapisana) |
|---|---|---|
| Scenariusz Gemini: „he was… beating people with a stick”, „centuries ago”, „one American pop-culture shift” | Źródła (Yle, Wikipedia, Public Domain Review): straszyli dzieci i psocili; zapiski od połowy XIX w.; czerwony płaszcz od Nasta | Scenariusz od innego AI to kąt i rytm, nie fakty — każde zdanie lektora ze źródłem w karcie przed szkicami (karta, sekcja 2) |
| Tytuł od Gemini „Why Finland's Santa Was Actually a Goat” prawie dosłownie zajęty (dwa filmy z tego miesiąca) | Trzy nowe tytuły sprawdzone w wyszukiwarce YouTube | Każdy tytuł od innego AI też przez wyszukiwarkę YouTube przed szkicami (Publikacja → Tytuł) |
| Reżyser: „te piwo zamienił na grzane wino” — a glögi w Finlandii jest od ok. 1900, w każdym domu od lat 60.–70. | Grzane wino w scenach dzisiejszych (hak, gagi, miniatura); o XIX w. „something to drink”, dzban i beczka | Zmiana rekwizytu od reżysera: sprawdź epokę; gdzie byłby anachronizm, daj go tam, gdzie pasuje (dziś), a kwestię o przeszłości zostaw ogólną — i powiedz reżyserowi dlaczego (karta, księga D2) |
| Gemini: zdjęcia archiwalne „nie rozbijać nimi spójności papierowego teatrzyku” | Jedno ujęcie „foto”: błysk magnezji, zdjęcie 1,8 s, teatr wokół | Prawdziwe zdjęcie w teatrze papierowym = krótki akcent w ujęciu z kwestią, nie osobna sekwencja |
| Reżyser 3.12: „Bezalkoholowe, bo prowadzi sanie” | Etykieta ALCOHOL-FREE na garnku glögi; kozły odjeżdżają z hakiem saniami, tabliczka „HE'S DRIVING THE SLEIGH!”; ten sam gag wraca w puencie przy Joulupukkim | Pomysł reżysera na gag z rekwizytem rozpisz na zasiew (rekwizyt widać wcześniej) i powrót w puencie; zapisz w księdze jako wątek |
| Reżyser 3.12, akt I: „Zrób dużo tych assetów, żeby się nie tak nie powtarzały” | 8 kozłów (runo, maski z kory, skóry i słomy, rogi kozie, baranie, z gałęzi, dzwonki, szarfy), 8 świerków, 4 brzozy, sosny, 8 domów wsi, 3 chaty, spichlerz, sauna, studnia z żurawiem, stodoła, domy sąsiadów, bałwan; każde pukanie to inny dom, gospodarz i kozły; zdjęcie z 1928 na dziennym podwórzu | Każdy rodzaj wycinka w wielu wariantach od pierwszego rysunku; w kadrze ten sam arkusz najwyżej raz (Wytyczne 1.33) |
| Gemini 3.12 (próbka aktu I): plansza zastępcza „PHOTO · NUUTTIPUKKI · 1928 / placeholder” w środku filmu | Papierowa „fotografia” w sepii: te same trzy pozujące kozły zatrzymane błyskiem, podpis „Tammela, 1928” (inscenizacja); prawdziwe zdjęcie dopiero po zgodzie na pobranie | Do Studio i próbek nie idzie żadna plansza z napisem „placeholder” — zamiast niej rozwiązanie w stylu teatru, które może zostać w filmie |
| Gemini 3.12: „spadki dynamiki… przy dłuższym trzymaniu jednego planu ruch postaci bywa jednostajny” (wieś, obora, izba, podwórze) | Cięcie na inny plan na każdym wydarzeniu (4–6 planów w ujęciu), zbliżenia części stroju, drobne rekwizyty i gagi: pies szczeka i ucieka, dym z kominów, siano z belki, kość szynki i łyżka gospodyni (THWACK!), pies goni kozły | Ujęcie dłuższe niż ok. 6 s ma cięcie na każdym wydarzeniu i drugi ruch w tle (zwierzę, dym, rekwizyt) — nie tylko lalka, która idzie. Od 8.12 zastąpione: każde cięcie to osobne ujęcie, a zmiana planu w ujęciu to ruch kamery; drugi ruch w tle zostaje (Rytm, „Tempo i obraz długiego filmu”) |
| Gemini 3.12: kurtyna aktu „wchodzi dość wolno”, lepiej ostrzej | Kurtyna zasuwa się w 0,3 s (było 0,8 s), tytuł wpada w 0,2 s, pauza przed kurtyną krótsza o 0,8 s | Wytyczne 1.26: kurtyna aktu ostra |
| Gemini 3.12 (próbki aktów II–IV, reżyser: „wykonaj te analizy jego”): kurtyna z planszą „Act N” i pytaniem co minutę to hamulec i „wyjście” dla widza | Akty II–IV bez kurtyny i planszy: twarde cięcie na gotową dekorację pierwszego ujęcia aktu (bez budowy od pustego płótna); pytanie aktu zostaje w kwestii lektora | Film krótszy niż ok. 6 min: bez kurtyn aktów — przejście w ruchu albo twarde cięcie (Wytyczne 1.26) |
| Gemini 3.12: akt III „rozbity tematycznie” — biskup, Nast, drukarnia, izba, szkoła, radio, ucho w minutę | Osiem scenek → trzy skoki: Ameryka (komin + Nast z rysunkiem i pękatym Mikołajem), Finlandia (szkoła: kozioł zamienia branie na dawanie, ale straszy), Laponia (radio zjeżdża nad fjeldy, ucho); akt 77 s → 52 s | Akt to łańcuch 2–3 przyczyn i skutków, nie lista ciekawostek; ciekawostkę bez własnego skoku wcielić w sąsiednie ujęcie (Podręcznik → Sekwencja) |
| Gemini 3.12: „martwe sekundy” — postaci stoją i machają (Myra, zderzenie, koniec aktu II, dachy, obóz, drukarnia) | Pauza po kwestii w aktach II–IV 1,0 s (było do 2,3 s), wydłużenia tylko pod gag, nowe wydarzenie na słowie w 8 ujęciach, kontrola rytmu: najwyżej 3,5 s bez zmiany w kadrze; rząd żołnierzy rozbity na cięcia (Nast z bliska, skarpeta, Mikołaj) | Kontrola rytmu: w aktach środkowych ≤ 3,5 s bez nowej rzeczy w kadrze; rząd postaci = cięcia na pojedyncze osoby |
| Gemini 3.12: za dużo napisów naraz (pokój z choinką, imię) i ten sam szablon gagu „podchodzi / daje / dymek” | Na stole bez etykiety; tabliczka imienia odjeżdża, zanim zjedzie tabliczka gagu; gag dzieci-kozłów bez napisu (łyk, zielenieje, wylewa do zaspy); gag z paczką w kożuchu wycięty | Jeden punkt uwagi i jedna tabliczka naraz; co drugi gag bez dymka — czysty obraz |
| Reżyser 3.12 (markery): szpary wokół drzwi w pokoju i w chacie, drzwi otwarte do połowy, a gospodarz już wychodzi | Skrzydło szersze od otworu, otwarte obraca się na zawiasie aż na ścianę; gospodarz wychodzi dopiero z drzwi otwartych do końca; przy KNOCK drzwi puchną w rytm | Drzwi bez szpar: zamknięte przykrywają otwór, otwarte leżą na ścianie — sprawdzić w zbliżeniu klatki (Wytyczne 1.29) |
| Reżyser 3.12: kozioł „przeteleportował się” od stołu do beczki; „znikąd wychodzi ten gość”; „z tych drzwi wychodzi babka” | Kozioł idzie za stołem (świeca przed nim), kamera jedzie za nim; postacie wchodzą przez drzwi albo zza krawędzi | Każda zmiana miejsca ma drogę w kadrze (Wytyczne 1.2) |
| Reżyser 3.12: „dziwna zamiana stroju”, „znowu zmieniłeś mu ubiór w trakcie ujęcia”, maska „nierówno na głowie” | Jeden kożuch przez całe ujęcie i sąsiednie cięcia; maska zjeżdża prosto; zmiana tylko na oczach widza (łapie maskę i rzuca ją za siebie) | Strój lalki stały w ujęciu i między cięciami; przy kilku wariantach kozłów sprawdzić, czy cięcie nie bierze innego (Wytyczne 1.6) |
| Reżyser 3.12: „nie wiem, co to” — mitra, mole | Mitra z krzyżem i obrysem, mewa siedzi na jej czubku; mole większe, z trzepoczącymi skrzydłami | To, o czym mówi lektor, rozpoznaje się w 720p od razu (Wytyczne 1.19) |
| Reżyser 3.12: worek trzymany bez dłoni (futro, puk, Wigilia), „od początku ma mieć worek na plecach” | Worek na plecach na sznurze, dłoń na sznurze (`ujecia_a.worek_na_plecach`), rzut worka na stół | Co trzymane, ma dłoń i rękę — od pierwszej klatki ujęcia (Wytyczne 1.31) |
| Reżyser 3.12: „dostaje w łeb i ma gwiazdki”, „tu dostaje w głowę i dopiero pokaż gwiazdki”, bałwan obojętny na pukanie, wazon po rzucie bez dźwięku | Gwiazdki po kontakcie (guzik → czoło Nasta → gwiazdki), marchewka odpada od pukania, dźwięk przewracanego wazonu | Gag w takcie: przyczyna → kontakt → reakcja → dźwięk; reakcja nigdy przed trafieniem (Wytyczne 1.21) |
| Reżyser 3.12: szyny sanek i sanie z reniferami ucięte, spód mewy pod mitrą; zorza, bombki i lampki choinki nieruchome | Sanki i sanie wyżej, renifery bliżej i większe; lampki choinki mienią się w każdym ujęciu z pokojem, bombki i zorza migoczą | Rzecz, która gra, cała w kadrze; światło w kadrze żyje (Wytyczne 1.25) |
| Gemini 3.12 (akt IV 00:49–00:58): JOULUPUKKI i KNOCK KNOCK ocierają się o górną krawędź | Zapas tabliczki od krawędzi 14 → 36 px (`scena._w_kadrze`), JOULUPUKKI i = CHRISTMAS GOAT obok siebie | Tabliczka na nitce liczona z zapasem na kołysanie (Wytyczne 1.27) |
| Gemini 3.12: postacie i rekwizyty „pół-kadrem” przy brzegach (garnek, kozioł we wsi, ręka przy stole, młotek u Eleanor Roosevelt), ON AIR ucięty | Plany kamery przesunięte: rzecz przy krawędzi cała albo poza kadrem; radio niżej; biała linia koła podbiegunowego nad rampą | Na każdym cięciu planu sprawdzić brzegi kadru: nic przeciętego w pół (Wytyczne 1.3, 1.25) |
| Własne (przegląd opisu, kwestii i obrazu 3.12): sekundy w opisach rozpiski to czas akcji, a reżyser czyta je na osi Studio | `render.opis_na_osi` przelicza sekundy przy wgrywaniu opisów (`studio_pc.py`, `studio_film.py`); 8 opisów przepisanych po przeróbkach | Opis ujęcia w Studio zawsze w sekundach osi Studio; po przeróbce ujęcia opis pisze się od nowa (Wytyczne 0) |
| Własne (dźwięk 3.12): po przeróbkach ujęć efekty trafiały w stare chwile | `efekty.py`: wpis `("po", d)` = chwila po kwestii; 319 zdarzeń przeliczonych | Po każdej zmianie ujęcia przelicz efekty; gag po kwestii zapisuj jako `("po", d)`, nie w sekundach (rozdz. 8) |
| Własne (kontrola układu we wszystkich klatkach, 4.12): 120 klatek „dłoń nie sięga celu” w ujęciach przerobionych na PC — pukanie 6–13 px przed drzwiami, mama nie sięgała ręki taty nad jego głową, ręce małych kozłów | Joulupukki staje bliżej drzwi; tata podnosi rękę od strony mamy, mama robi krok i łapie za przedramię; `w_zasiegu` i łuk przed ciałem w `do_twarzy`; przy okazji rodzice już nie stykają się głowami | Po każdej przeróbce ujęcia z lalkami `kontrola_ukladu.py` (części równolegle) przed „jest w Studio”; cele rąk liczyć od długości ręki lalki (Wytyczne 1.28) |
| Reżyser 4.12 (cały film): „prawie w każdym ujęciu na początku się mało dzieje i im bliżej końca, tym bardziej przyspiesza, aż na 0,5 s przed końcem dzieje się kilka akcji” | Pomiar ruchu w ćwiartkach ujęć: w 20 z 34 ujęć z kwestią ostatnia ćwiartka > 1,5× pierwszej, pierwsza zmiana nawet po 4–7 s (b_nazwa 6,8 s, pończochy 5,0 s, b_wigilia 4,3 s). Przyczyna: chwile zdarzeń z tempa rozpiski przekładane na krótsze nagranie (ściśnięcie do 1,47×). Teraz chwile ze słów nagrania (`sl`, Whisper; `SZKIC_CZAS` = oś Studio); akcja od pierwszej klatki w 26 ujęciach (dekoracja już rośnie, auto już jedzie, sakiewka już spada, mewa krąży, radio zjeżdża); gagi z czasem przed cięciem (korva +1,2 s, b_pytanie −0,4 s, tabliczki odjeżdżają przed cięciem) | Wytyczne 1.35: w pierwszych 0,3 s coś się rusza; chwile tylko ze słów nagrania; ostatnie wydarzenie ≥ 0,7 s przed cięciem; `kontrola_ruchu.py` przed Studio |
| Reżyser 4.12: „scena n zaczyna się na nowo, a nie jest kontynuacją sceny n−1”, „w ujęciu 30/44 kozioł jest 2:37.96, a w 2:38.16 już go nie ma”, „nigdzie nie ma zapisanej tej spójności?” | Odpowiedź: zasada była zapisana (Wytyczne 0 pkt 2, 1.2), ale nie było zapisu na ujęcie ani kontroli. Teraz `dane.CIAGLOSC_UJEC` (34 ujęcia: 8 ciągów, reszta skoki z łącznikiem), `PRZEMIANY`, `WEJSCIA_W_UJECIU`, `kontrola_ciaglosci.py` (12 kl./s, 0 błędów). Przerobione granice: tytul → b_wigilia → b_prog → b_nazwa → b_pytanie (rodzina od pierwszej klatki, dłoń na klamce, sylwetka kozła w zamieci, kozły wychodzą z tych drzwi do sań), wies → stroj → drzwi → stol → psoty (ta sama piątka chłopaków, przebranie raz w oborze, ten sam gospodarz), ojciec → zloto → pończochy, zderzenie → koniec2 (kozioł zostaje i macha) → ameryka (statek wpływa z prawej), korva → koniec3 (to samo zbocze, zmierzch zapada w ujęciu), grzeczne → nazwa → b_koniec (rodzina, worek, kubek i kot przez trzy ujęcia); akt I bez czarnych ekranów między scenami | Wytyczne 1.35: zapis ciągłości (ciąg albo skok z łącznikiem) w rozpisce przed rysunkiem, `kontrola_ciaglosci.py` zero błędów przed Studio |
| Reżyser 4.12 (przy okazji ciągłości): chłopcy wyskakiwali we wsi już jako kozły, a w oborze przebierali się od nowa; biskup przemieniał się w Mikołaja na statku i drugi raz na dachu | Przebranie raz — w oborze, na oczach widza i w kłębach siana; przemiana biskupa raz — na dachu w Nowym Jorku (na statku tylko tabliczka NICHOLAS → SANTA CLAUS, cień na żaglu i czerwone żagle) | Wytyczne 1.35: przemiana raz, na widoku albo pod zasłoną w kadrze, zapisana w `PRZEMIANY` |
| Własne (kontrola ciągłości i podgląd klatek, 4.12): Joulupukki w „grzeczne” i Mikołaj w kożuchu w „futro” stali w pokoju, zanim drzwi się otworzyły | „grzeczne”: drzwi otwierają się od pierwszej klatki, Joulupukki wyrasta w progu za skrzydłem; „futro”: drzwi sali otwarte od pierwszej klatki, Mikołaj wychodzi z ciemnego otworu | Wytyczne 1.35: kto wchodzi przez drzwi, jest za skrzydłem albo w otworze, dopóki się nie otworzą |
| Własne (opisy i dźwięk po przeróbce, 4.12): opisy rozpiski miały sekundy tempa rozpiski (o 0,3–2,3 s za późno wobec nagrania) i treść sprzed przeróbki | 130 sekund w opisach przeliczonych na słowa nagrania, 26 opisów przepisanych lub uzupełnionych o akcję od pierwszej klatki; `efekty.py`: zdarzenia przerobionych ujęć od nowa (327 zdarzeń) | Po przeróbce ujęcia opis i efekty od nowa, sekundy ze słów nagrania (Wytyczne 0, 1.35) |
| Gemini 4.12 (próbka na telefon, tura 1 — wnioski): „MULLED WIN…” ucięty po prawej, „BURNED: 30” przy krawędzi, żagiel zachodzi na drzewko; długie stanie: strój (machanie w linii), radio i Uncle Markus, koniec aktu I (równy marsz), środek finału | „MULLED WINE!” woła kozioł — tabliczka rodzi się cała w kadrze nad nim i leci do ucha; licznik nad wolnym niebem z lewej, tabliczki z boków 64 px od krawędzi; statek stoi przy brzegu i odpływa szybko; chłopcy reagują na każdą część stroju; na »Santa« cięcie na horyzont bez powrotu do radia, ucho od »Korvatunturi« (8,5 s zamiast 10 s), korva −0,7 s; kozły wbiegają na lód, zorza 1,6 s wcześniej, mitra od »Christmas«, toast; Mikołaj unosi pastorał, dzieci się kłaniają | Wytyczne 1.35: napis rodzi się w kadrze, margines 64 px; postacie w tle reagują, nie machają w kółko; ujęcie nie wraca do pokazanego planu; obiekt przed innym stoi albo przechodzi szybko |
| Gemini 4.12 (próbka na telefon, tura 2 — sekundy): martwe sekundy w tytule, przy stole i beczce; pusta ulica po sakiewce; sakiewka czeka na parapecie; tłok przy łodzi w „bari” i w „oboz”; skokowa przemiana w „ameryka”; wolne podejścia (futro, nuutti, Eleanor przy aucie), ARCTIC CIRCLE zasłonięty | tytul 4,1 → 2,8 s, b_prog −1,2 s (gag z miotłą w 1,2 s), stol −1,1 s (BURP zaraz po kwestii), bari −0,3 s; film 4:42 → 4:37,6; córki z sakiewką w oknie i biskup uciekający z praniem; sakiewka od razu wpada i odbija się do pończochy; łódź poza zbliżeniem na sarkofag; zbliżenie żołnierzy bez deski i sanek; 3,5 obrotu w 1,7 s; wejścia w 1,2 s, dzieci dokazują w miejscu; słupek koła za autem, Eleanor przeskakuje linię | Wytyczne 1.35: wejście ≤ 1,2 s, rzecz nie czeka, po zdarzeniu zostaje skutek, zbliżenie tylko z tematem, pół obrotu ≥ 3 klatki przy 12 kl./s, ogon ≤ 1,3 s po kwestii; poprawki tury robić z kopią stanu (`build/kopie/*.tgz`), żeby reżyser mógł cofnąć |
| Reżyser 4.12 (po próbce 2): „dorób parę więcej dźwięków”; akt I 0:32 „przesuń tę kobietę trochę w lewo, żeby było widać, jak ona bije tego drugiego kozła”; 1:04 „przesuń tego gościa z tacą na wierzch”; 1:17 „ten gość z miotłą wskakuje na sanki”; akt III 0:48 „zasypać [skrzynkę] górą listów”, 0:51 „potrząś z przerażenia, jak się łapie za głowę”; akt IV 0:07 „szybkie wybieranie domu jak w grze, do zbudowania, w naszym stylu, dla śmiechu”; potem render 1080p, 3 tytuły z analizą wyszukiwarki, opis, 3 miniaturki | Dźwięk: 334 → 378 zdarzeń, nowe efekty klik, budowa, drżenie (zęby); mama zostaje z lewej i planem przed kozłem, kozioł ląduje dalej w prawo; gospodarz kończy przed kozłami, dalej w prawo, większa taca na wierzchu; skok łukiem z biegu na przejeżdżające sanie, jazda z miotłą jak szablą; 42 koperty w kopiec, który zasypuje skrzynkę przed cięciem na »why«; po podskoku obie dłonie przy głowie i drżenie z cieniem, koniec3 +0,7 s; pasek budowli (igloo, zamek, wieżowiec, chata), złota ramka wybiera chatę, niebieski plan w kratkę, chata w trzech skokach, kalendarz w kadrze planu »cabin«; render 1080p CRF 17; zestaw publikacji `output/joulupukki/publikacja/`, `miniatura.py` | Wytyczne 1.35: akcja na widoku, gag rośnie do obrazu; przed renderem kontrola ciągłości i układu zmienionych ujęć (0 błędów); kopia stanu `build/kopie/v3_tura3_4.12.tgz` |
| Reżyser 4.12 (miniaturki, z oceną z rozmowy): A — biały kubek zlewa się z białym futrem kozła, „MULLED WINE?!” nie buduje napięcia; C — za dużo tekstu naraz; „w A i B powiększ te postacie, bo są za małe, szczególnie ta z Mikołajem”; B: „chcę Mikołaja na saniach z reniferami!”, „renifery w lewą stronę po lewej”, „i sanie w lewo”, „ten czerwony, żeby się bardziej kontrastował”, „tabliczkę daj po lewej, bo zasłania Mikołaja” | Tylko `miniatura.py`, film bez zmian: lalki większe przez nakładkę na `K.lalka` (dzieci ×1,3, Mikołaj ×1,5, kozioł ×1,2). A: czerwony kubek i „THAT'S NOT SANTA!”. B: kadr w lustrze, zaprzęg jedzie w lewo; renifery ×1,2 ciaśniej przy saniach ×1,2; cień z rogami po prawej; bez skrzynki i góry listów; bez różowego filtra zachodu; sanie bordowe, czerwień nasycona ×1,4; tabliczka z lewej nad górą. C: jedna tabliczka „SANTA = GOAT?!”, garnek bez etykiety, kozioł w środku kadru. Para 1 w Test & Compare to teraz B | Wytyczne 5.7: duże postacie, rekwizyt gagu w kontrastowym kolorze, jedna tabliczka z napięciem, ikona w całości, czerwień na chłodnym tle, tabliczka nie zasłania twarzy |

## 8.12.2026 — oryginalność kanału i tempo (analiza wklejona przez reżysera)

Reżyser wkleił analizę kanału z zasadami przeciw „AI slop” („wez to posegreguj, przeanalizuj i wpisz”) i dodał źródła
scenariusza („książki, magazyny, gazety, narracje ludzi… od następnego filmu”). Całość: rozdział „Oryginalność”; tempo:
Rytm, „Tempo i obraz długiego filmu”. Obowiązuje od filmu po „Warrenie Buffecie”; Buffett kończy się w tempie aktu 1,
który reżyser zatwierdził 8.12 („podoba mi się akt 1”).

| Co było nie tak | Jak poprawione | Zasada na przyszłość (gdzie zapisana) |
|---|---|---|
| Cztery z pięciu ostatnich filmów da się opisać jednym zdaniem: „to, co znasz, kontra prawdziwa historia” (Japonia, „Bonnie and Clyde”, Imam, „Joulupukki”); na tym samym mechanizmie stał humor | Buffett ma kąt paradoksu (szkic B „Dom”) | Test pięciu filmów; kąt i wiodący silnik humoru inne niż w poprzednim filmie (Oryginalność 2 i 4; Humor; karta 1a) |
| Shortsy jednym wzorem tytułu „X vs Y” (rozdział 11: „trzymaj jeden wzór”) | — | Typ tytułu i kompozycja miniatury rotują (Oryginalność 5; Publikacja → Tytuł; rozdział 11, krok 5) |
| Scenariusze z Wikipedii i z rozmów z innymi AI | — | Od filmu po Buffecie książki, prasa, relacje ludzi, dokumenty; hak i puenta na faktach spoza Wikipedii (Oryginalność 3; karta 2) |
| Buffett, rozpiska z 7.12: 86 ujęć, ale 213 planów — cięcie co 2,1 s; „65 ujęć z 3 i więcej akcjami” to kilka planów liczonych jako jedno ujęcie (po planach 200 z 213 ma 0–2 akcje) | Zatwierdzony akt 1 bez zmian | Każde cięcie osobnym ujęciem, średnio 5–6,5 s, 1–2 akcje (Rytm, „Tempo i obraz”; Jak pracujemy, lista, punkt 1; Wytyczne 1.9) |
| Analiza 8.12: zapowiedź z 10 migawek po 0,4–0,7 s nieczytelna | Buffett: zostaje 10 migawek (reżyser 8.12 o propozycji 5 × ok. 1,2 s: „mi się podoba jak teraz jest”) | 4–6 ujęć po ok. 1 s (Rytm; Wytyczne 1.26; Metoda 3) |
| Analiza 8.12: ten sam pokój przez 30–40 s, jasny dym i para na jasnym oknie, puste przebitki i martwe przejścia | — | Własna paleta i wnętrze lokacji, najwyżej ok. 30 s pod rząd; jasne na ciemnym; bez martwych przejść; reguła 20 % / 10 s (Rytm, „Tempo i obraz”) |
| Analiza 8.12: gagi i akcenty muzyczne w scenach poważnych | — | Sceny poważne bez gagów i akcentów; granica tonu w karcie (Humor → Granica) |
| Analiza 8.12: napisy i plansze niezgodne z lektorem | — | Ekran = lektor (Lektor, zasada 12) |
| Analiza 8.12 o Shortsach: statyczne sceny po 7–10 s, zaczepka zdradzała puentę przed obrazem, za dużo rozmycia, koniec na kurtynie | — | 20–30 s, twarde cięcie na puencie, zaczepka nie wyprzedza obrazu, scena duża (Publikacja → Shortsy; rozdział 12, etapy 4, 6 i 7) |
| Analiza 8.12: „10 mln — utrzymanie w YPP”, „nigdy nie oznaczaj Made for Kids”, „pełny łuk to wymóg polityki” | Sprawdzone na stronach YouTube 8.12 | 10 mln to próg przychodu z Shortsów, wejście: 8 000 h albo 20 mln; „dla dzieci” zgodnie z prawdą (COPPA); polityka mówi o „distinct storyline”, nie o łuku (Oryginalność 1, 7 i 8) |

## 9.12.2026 — NVIDIA: krytyka v1 i przebudowa v2 na pełny teatr papierowy 2.5D

Uwaga reżysera: *„popraw ten film cały, bo źle wygląda — zrob krytykę i po wyciągnięciu wniosków popraw go”*. Porównanie klatek NVIDIA v1 ze wzorcem kanału („Warren Buffett”, „Joulupukki”, „Bonnie and Clyde”) ujawniło siedem przyczyn słabszej jakości i doprowadziło do pełnej przebudowy v2 całego warstwy wizualnej i animacyjnej (`zestaw_nv.py`, `scena.py`, `uklad.py`, `uklad_nv.py`, `render.py`, `ujecia_a.py`, `ujecia_b.py`, `miniatura.py`):

| Co było nie tak w v1 | Jak poprawiono w v2 | Zasada na przyszłość |
|---|---|---|
| Płaskie wektorowe tła (`ImageDraw.rectangle()`), brak faktury gniecionego kartonu i cienia | Wszystkie ściany, niebo, meble i 28 rekwizytów przebudowane przez `stack()` / `stack_d()` (`gnieciony`, `edge=2`, `shade`) z pamięcią na dysku | Każdy element sceny z warstwowego kartonu `stack()`, zero surowych prostokątów `ImageDraw` (Wytyczne 1.38) |
| Zamurowane wnętrza bez głębi tła i brak drewnianej rampy z przodu sceny | Wycięte otwory okien (`_wytnij_okna`), za nimi warstwy na `P.niebo` / `P.gory` (Golden Gate, panorama Tokio, wzgórza Kalifornii, niebo Toronto), otwierane skrzydła drzwi na zawiasach i drewniana rampa `Z0.stage_floor()` (`RAMPA=676`, `STOPY=708`) | Każde wnętrze ma wycięte okna/drzwi grające dalszym planem oraz drewnianą rampę teatru (Wytyczne 1.38) |
| Kreskówkowe twarze z białkami oczu i zbyt płaskie sylwetki lalek | Profil 3/4 z doklejonym papierowym nosem, drobne ciemne oczy bez białek, rumieniec, warianty zaskoczenia (`_o`), mruganie (`mrug`), większa skala postaci (`h=310–330`), złożone fałdy kurtyny `Z0.kurtyna(-1/+1)` | Twarz wyłącznie w stylistyce kanału (profil 3/4, brak białek oczu), naturalne mruganie i rekwizyty przez `uklad_nv.rzecz_w_dloni` (Wytyczne 1.38) |
| Neonowe plastikowe pudełka HUD (`_baner`) zamiast kartoników + zasłanianie szyldów przez centralne lampy | Ząbkowane papierowe tabliczki `Z0.tag()` + nitki `Z0.hang()` (`_w_kadrze`), ciepłe wiszące lampy po bokach napisów (`DENNY'S · 24H`, `TATTOO · NVDA $100`) i wariantowe miniatury z kartoników bez HUD-u | Zamiast ramek HUD — kartoniki `Z0.tag()` w `Stage`, a lampy nadpisujące światło nigdy na osi napisu (Wytyczne 1.38) |
| Brak `st.focus`, martwe atrybuty `st.tint`/`st.vignette`, płaskie plany kamer i sztuczne pompowanie zoomu (`wej`) + 34 błędy późnego startu ruchu | Prawdziwe `st.focus = pf`, paralaksa `truck=0.6`, światła przez `st.grade` / `st.dim` / `glow(mode="add")`, usunięte pompowanie zoomu i dodana prawdziwa akcja od `t=0` w 34 ujęciach (ruch `0` błędów, `0` uwag); naprawiony także błąd `Stage.put(w=..., h=...)` w `_plama` (prześwit w oknie OpenAI) | Przy `Stage.put()` na prostokąt o innych proporcjach podawać `w` + `sy` zamiast `w` + `h`; start każdego ujęcia budować akcją w kadrze od `t=0` (Wytyczne 1.35, 1.38) |

## 9.12.2026 — NVIDIA v3: audyt retencji YouTube Studio, 69/69 unikalnych długości ujęć i przepisanie 38 ujęć

Analiza eksportu YouTube Studio (`Paper_Theatre`: 5 długich filmów + 7 Shortsów) wykazała, że długie wciągające ujęcia z wieloma akcjami (np. *Bonnie & Clyde* `34 linii/ujęcie`, AVD `2:03`; *Joulupukki* `19,90%` retencji przy `67 liniach/ujęcie`), ale na zimnym ruchu po pierwszym dniu AVD spada do `0:27–0:58`, więc o wyniku decyduje pierwsza minuta i brak szablonowości montażu (`14_ORYGINALNOSC.md`):

| Co było nie tak w v2 | Jak poprawiono w v3 | Zasada na przyszłość |
|---|---|---|
| Zbliżone długości ujęć (powtarzalne czasy bazowe) oraz w 38 ujęciach szablonowe „wykres/napis z lalką obok” | Każde z 69 ujęć otrzymało **własną, unikalną długość (`0,6–10,8 s`, `len(set) == 69`)**, przeprojektowano rytm pierwszych 20 ujęć i rozbito stały 6-ujęciowy schemat otwarcia (`2,4 / 0,6 / 2,1 / 1,1 / 1,8 / 3,4 s` zamiast ~1 s skrótów i kurtyny ~2,5 s znanych z poprzednich filmów), a 38 ujęć napisano indywidualnie od zera z 22 nowymi rekwizytami i 3 wielowarstwowymi dekoracjami (`dennys_zewn`, `nasdaq_parkiet`, `autostrada_cuda`) | Żadne dwa ujęcia w jednym filmie nie mogą mieć identycznego czasu trwania (`69/69` unikalnych), a pierwsze 6–20 ujęć każdego kolejnego filmu musi mieć inny, autorski rytm otwarcia i własną zmienność cięć zamiast stałych długości skrótów (`0,4/0,7` czy `~1 s`) (`14_ORYGINALNOSC.md`) |
| `rek_img(..., lustro=True)` w `zestaw_nv.py` odbijało cały obraz razem z napisami (`BILL $$$` na dłoni odwróconej w lewo), a `st.put` bez `anchor=(0.5, 0.5)` przesuwało śmigło pod `kWh` | Rozdzielono geometrię i tekst w `rek_img` (`_nv_tekst`), jawnie przekazano `anchor=(0.5, 0.5)` na nakładanych warstwach oraz rozstawiono lampy i zawieszki z dala od napisów na dekoracjach | Gdy `rzecz_w_dloni(..., napis=True)` obraca kształt dla lalki z prawej, wolno odbić wyłącznie geometrię bez warstwy napisu; nakładane wskaźniki zawsze z `anchor=(0.5, 0.5)` |

## 9.12.2026 — NVIDIA v3.2: zero szpar na blatach, większe obiekty, naprawa cache tekstur na_zywo.py i 22 markery reżysera

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| Rozmazane/rozciągnięte napisy i lustrzane teksty (`GIANT` / `CPU LAB`) na postaciach i tabliczkach w podglądzie Studio WebGL (`#40, #60, #61, #64, #65, #66`) | Przyczyna: `_HASH = {}` kluczowany przez surowy `(id(spr), lvl)` w `output/nvidia/na_zywo.py` nie był czyszczony przy przeładowaniu modułów `ujecia_*`/`scena`, przez co Python przydzielał zwolnione adresy nowym obiektom `Sprite` (i podstawiał im stare PNG-i pod `sx=-1`). Naprawa: `weakref.WeakKeyDictionary`, asercja proporcji oraz bezwarunkowe `_HASH.clear()` w `przeladuj()` | Cache tekstur podglądu na żywo nigdy nie może indeksować po surowym `id(spr)` bez `WeakKeyDictionary`; każde przeładowanie skryptu sceny/ujęć musi czyścić cache wycinków i pilnować zgodności proporcji tekstury z `Sprite` |
| Szpary między obiektami a blatami stołów/biurek oraz zbyt małe rekwizyty w całym filmie (markery #1–#5, #20) | Przyczyna: górny margines PNG mebla + dolny margines alfa rekwizytu + różnica planów paralaksy (`0.84` vs `0.83`). Naprawa: obniżenie linii `POWIERZCHNIE` (`v=17/15` w `uklad.py`), pomocnik `K.na_blacie` z `_dol_rek(key)` i planem `p + 0.003` w `uklad_nv.py` oraz powiększenie rekwizytów stołowych o ok. 20–35 % | Przedmioty na stołach/biurkach zawsze stawiać przez `K.na_blacie` na planie mebla (`p + 0.003`) z uwzględnieniem realnej dolnej krawędzi alfa i kalibracji `POWIERZCHNIE`, żeby uniknąć lewitowania i różnicy paralaksy |
| 22 markery i 3 uwagi reżysera (odbity napis na prawej stercie rachunków `#53`, zasłonięte/za blade lampy `#35–#37`, nieczytelny `kWh` i `helm_piksel`, odpięte kable `nv1_porty`, choreografia `tokio_ratunek` i `dennys_tabliczka`) | Wprowadzono `lustro=True, sx=1.0` zamiast `sx=-1.0` (`odmowa_powod`), ostre `blur=0` na tabliczkach i tablicach, `anchor=(0.5, 0.5)` na nakładkach i padach `pad_saturn`, `lift` + `lean` zamiast `sink` w pikselach (bo `sink` w `K.lalka` to ułamek `0..1`) oraz pełne 3-etapowe choreografie zweryfikowane na klatkach `1280×720` | Rekwizyt z napisem odbija się wyłącznie przez `lustro=True` (nigdy `sx=-1.0`); `sink` w `K.lalka` przyjmuje ułamek `0..1` (do upadku używać `lift` + `lean`); wszystkie markery i uwagi z Studio sprawdzać na pełnych klatkach `1280×720` |

## 9.12.2026 — NVIDIA v4: wdrożenie wiążącej oceny Gemini 4 próbek i danych YouTube Studio

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| Gemini (4 próbki): siada tempo `0:08–0:59` (statyczny Hinton 10 s, Denny's ~20 s + 6 s wyjścia), `video_1` `dfx` ~27 s, `video_3` stół DGX-1 >25 s, przewaga szerokiego frontu i sztywne pozy | Skrócono otwarcie i sceny (`444,0 s → 415,9 s`, śr. `6,03 s`, `TEATR_TEMPO=1.08`, `PAUZY_SKALA=0.65`, lead-iny `≤ 0,25 s`), dodano mocne najazdy i punch-iny (`hak_email`, `hak_dym`, `dennys_trojka`, kelnerka w `dennys_wyjscie`, `dfx_korona`, `dgx_podpis`), żywsze gesty oraz ostre kontekstowe oznaczenie cold open (`2009 CRISIS · -80%`) | Pierwsza minuta nie może tracić tempa po zwiastunie: gęste cięcia + najazd co 4–5 s; bezwyjątkowo ucinać przeciągnięte ogony (`PAUZY_SKALA`, krótsze `WYDLUZ`) i w cold openie podać czytelny kontekst bez czekania na środek filmu |
| Gemini: jednostajna marimba/synth bez zmiany nastroju w kryzysach; w gabinecie Sequoia 1993 (`video_4`) wisiał licznik prądu `kWh` z Toronto 2012; drobne napisy na kartach i tablicy `BrookGPU` zlewały się na telefonie | Przebudowano `dzwiek_baza.py` na 3 stany (`diner90` Rhodes, `kryzys` `-23,37 dBFS` sub-dron + filtrowane smyczki + 0 perkusji w `POWAGA`, `triumf_ai` `-17,83 dBFS`) z twardymi przerwami ciszy na ciosach; w `sc_sequoia93` zmieniono `licznik_prad` na klasyczny `zegar_biurowy`; powiększono napisy rekwizytów i tablicę Stanforda (`BROOK GPU / MATH -> PIXELS`) + miniatury A/B/C pod mobile | Każda epoka/kryzys wymaga wyraźnego przełączenia barwy muzyki i przerw ciszy przed ciosami (`-5 dB` kontrastu); rekwizyt specyficzny dla sceny (`licznik_prad` `kWh`) nie może przeciekać do innych dekoracji; na tablicach i kartach tylko 1–2 duże słowa czytelne w 320 px |

## 16.12.2026 — NVIDIA: lektor (po akcie 5) i głośność lektora wobec muzyki

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| Reżyser: „poprzedni film miał za cicho lektora do muzyki” (Buffett: głos tylko 11,7 dB nad muzyką z efektami, najgorsze kwestie 2,6–5 dB); NVIDIA w ogóle nie ściszała muzyki pod lektorem (−18,5 dBFS RMS) | `lektor.sciszanie` w `dzwiek_baza.py` (−8 dB) i `efekty.py` (−5 dB), muzyka `MUZYKA_DB` −21,5; wynik 18,0 dB (10. centyl 12,2) | Pomiar `docos/lektor_nad_muzyka.py` przed oddaniem dźwięku: mediana ≥ 16 dB, 10. centyl ≥ 10 dB; jest w `kontrola_filmu.py` (rozdz. 8, Kontrola). Poprawia się muzyką i ściszaniem, nie głośniejszym lektorem |
| Tekst mówiony zepsuty przed klonem: `txt.replace` robił z „$12” „one2”, z „$100” „one00”, z „OpenAI” „Opena i”, z „H100” „Hone hundred”; kwoty bez „dollars” | `lektor_en.mowiony`: kwoty najpierw („twelve dollars a share”, „a twelve-dollar IPO share”), zamiany tylko całych słów, od najdłuższych | Przed nagraniem wypisz `mowiony()` każdej kwestii i przeczytaj; po nagraniu Whisper całego lektora (`slowa_lektora.py`) — zgodność liczona bez liczb, bo Whisper pisze je cyframi |
| Wymowa z łącznikami („en-vid-ee-uh”, „jee-force”, „soot-skeh-ver”) i z kropkami („A.I.” na końcu zdania) — Whisper słyszał „I'll be the”, „Amba”, „G4S”, „on them away” | Zwykła pisownia („Nvidia”, „AI”, „GeForce” jako „Gee Force”); test dwóch zapisów na dwóch kwestiach i Whisper rozstrzyga | Nazwa z tytułu filmu: najpierw test 2 zapisów na 2 kwestiach, potem cały lektor. Zapis fonetyczny z łącznikami tylko, gdy zwykła pisownia zawodzi |
| Chatterbox ucina ostatnie słowo przy skrócie na końcu zdania („…ready for AI?”, „…called OpenAI.”) mimo trzech ziaren | 17.12: „…ready for AI?”, „…called OpenAI.” i „…launched ChatGPT.” naprawił zapis fonetyczny („Ay Eye”, „Open Ay Eye”); „a cold no.” urywało pięć ziaren — tekst mówiony „a cold, hard no!” (ziarno 7: surowe podejście wygasa do −53 dB), a `pauzy_lektora.plik` wygasza 60 ms i dokłada 80 ms ciszy, gdy głos dochodzi do końca pliku. Kontrola nadal zgłasza to podejście, bo obróbka podbija cichy ogon do −32 dB | `uciecia_lektora.py` po każdej rundzie; trzy ziarna bez skutku → zmiana tekstu mówionego, nie czwarte ziarno |

## 16.12.2026 — NVIDIA: ocena czterech próbek na telefon (4/10, potencjał 8/10)

Reżyser wkleił ocenę próbek (Gemini, wiążąca); „część 1–4” = próbki 1–4, sekundy od początku próbki.

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| „Rozsypane czcionki (□□□)” w całym filmie: N□□□□A, 30 □A□S. Warsztat na sparse checkout bez `pilot/`, `klocki.FONT` wskazywał brakujący plik, Pillow znalazł w `~/Library/Fonts` okrojoną kopię Montserrat (same A, N, S i cyfry), a `font()` po cichu brał zapasowy font | `git sparse-checkout add /pilot/fonts/`; `klocki.FONT` szuka fontu w katalogu głównym repo, brak pliku = błąd (`assert`), bez cichego zapasu w `klocki.font()` i `zestaw_nv._font()` | Brak fontu zatrzymuje render, nigdy nie podmienia się po cichu. Po zmianie checkoutu albo worktree arkusz kontrolny ujęć z napisami, zanim cokolwiek pójdzie do reżysera |
| Skróty i nazwy: AI słychać jak „I”/„A”, OpenAI jak „Open Eye”, GPUs jak „G-P-S”, CPU jak „C-P-P-U”; pauzy w środku słów: „three… D-F-X”, „Alex… Net”, „runner… up”, „hand… delivered” | Test 19 zapisów na kwestiach filmu, Whisper rozstrzyga: „Ay Eye”, „Open Ay Eye”, „Gee Pee Yous”, „See Pee You”, „three dee eff ex”, „Alexnet”, „Imagenet”; `mowiony()` zamienia łącznik między słowami na spację | Skrót czytany literami zapisuje się fonetycznie jako słowa („Ay Eye”), nie literami ze spacjami ani z kropkami; nazwa złożona jednym słowem; w tekście mówionym żadnych łączników |
| Monotonia: „I'll kill you”, zwolnienia i 3 bln $ tym samym tonem | Mówione wersje z wykrzyknieniem w `lektor_aktorskie.json` (groźba, premiera RIVA, tatuaż, 100 mln, 3 bln), pauzy w kwestiach krótsze (`PAUZY_SKALA` 0,5) | Kwestie szczytów filmu mają wersję mówioną z „!”; obróbka zapamiętuje skalę pauz (zmiana skali przerabia kwestie) |
| Pierwsze 8 s: ogólny cytat motywacyjny jako zapowiedź | Zapowiedź wycięta, film zaczyna się od kurtyny i haka | Zderzenie z zasadą 15.12 „idea jako pierwsze zdanie prologu” — do decyzji reżysera, czy zmienić ją dla wszystkich filmów |
| Koniec: płaskie wygaszenie na „Paper Theatre” | Najazd na zegar 30 DAYS, muzyka urywa się po „clock”, w ciszy jedno głośne tyknięcie i ostre cięcie | Film kończy się cięciem na obrazie i dźwięku puenty, bez wygaszenia i nazwy kanału w lektorze |
| Kamera stoi w kluczowych chwilach; nieczytelny monitor Hintona, gazeta Muska, tabliczka Denny's; zawieszki zasłaniały cel | `wspolne.najazd()` (0,25–0,3 s) na twarz albo szczegół: e-mail Hintona, groźba, krach 80 %, bunt Wall Street, CUDA, AlexNet, tatuaż, H100, ChatGPT, gazeta, tabliczka; monitor 2 linie większym pismem; zawieszka znika przed najazdem; każdy najazd ma świst | Wytyczne 1.39: puenta i reakcja dostają szybki najazd; tekst czytany na ekranie najwyżej 2 linie i z najazdem; nic nie zasłania celu najazdu |
| Jensen bez reakcji na „I'LL KILL YOU”; Irimajiri raz młody i czarnowłosy, raz siwy; Alex i Ilya jak klony | Nowe miny `strach` (bez białek oczu, kropla potu) i `placz` (łzy); Irimajiri tą samą lalką; Alex kręcone jasne włosy i kurtka, Ilya czarne zaczesane, broda, zielona koszula | Wytyczne 1.40: prawdziwa osoba to jedna lalka w całym filmie; postacie razem w kadrze różnią się sylwetką; mina na słowie groźby i wzruszenia |
| Prasa H100 powtórzyła gag prasy DGX-1 | `badania_40`: stół do blackjacka, żetony na „raised”, podwojony stos na „doubling”, karta odwraca się w H100 | Żaden mechanizm gagu dwa razy w filmie |
| Muzyka jednostajna, bez ciszy przed puentami i bez narastania w finale; efekty za ciche | `dzwiek_baza._cisza`: 1 s ciszy przed „I'll kill you”, przed „NO” i przed „launched”, krótsze przed „It hit” i „trillion”; od `chatgpt_100m` gęstszy rytm i +5 dB w przerwach mowy (ściszanie pod lektorem głębsze o tyle samo); efekty +5 dB z miękkim ogranicznikiem zamiast normalizacji do najgłośniejszego; lektor nad tłem 17,1 dB (10. centyl 10,3) | Każda puenta ma ciszę przed sobą; finał narasta; głośność efektów ustawia się poziomem, nie normalizacją do szczytu |
| Reżyser: „Jak jest napis ill kill you zrób I'll k*** you” — „Też” (lektor) | Tabliczka „…I'LL K*** YOU”; w lektorze `cenzura.py` zastępuje słowo „kill” tonem 1 kHz po liczeniu czasów słów (czysta kopia `<klucz>.czysty.wav`) | Przekleństwa i groźby śmierci: napis z gwiazdkami i piknięcie w lektorze |

## 17.12.2026 — NVIDIA: druga ocena czterech próbek (drobne usterki montażowo-warstwowe)

Reżyser wkleił ocenę próbek po poprawkach D13 („nic z tego nie zabija retencji”); „cz. 1–4” = próbki 1–4, sekundy od
początku próbki.

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| Cz. 1 1:05–1:10 (nv1_polki): żółty szyld sklepu ucięty w lewym górnym rogu; kontrola napisu go pomijała, bo litery mają mniej niż 12 px | Szyld niżej i bardziej w prawo (x 440, y 190): cały w kadrze przez całe ujęcie | Dekoracja z napisem cała w kadrze także wtedy, gdy napis jest za drobny do czytania — kontrola napisu tego nie złapie, łapie arkusz klatek |
| Cz. 1 1:23–1:24 (tokio_spowiedz): przy skreślaniu pudełko NV2 „odwraca się do góry nogami” | Klatki pokazały, że pudełko się nie obraca: kreska skreślenia była osobną linią na planie „przód”, przy dojeździe kamery jechała na górę liter i „NV2” czytało się jak odwrócone. Kreska jest teraz w arkuszu kontraktu (`kontrakt(skreslony=…)`), tak samo w tokio_ratunek | Wytyczne 1.34: znak na napisie rysuje się w arkuszu rzeczy |
| Cz. 1 1:42–1:50 i cz. 4 0:00–0:06 (riva_premiera, krypto_wyprzedaz): krzaki w lewym dolnym rogu z ostrą krawędzią prostokąta | `klocki.pierwszy_plan("krzaki")`: krzewy z dala od brzegów arkusza, pod nimi `KRZAKI_ZAPAS` = 110 px gęstwiny pod dolną krawędzią kadru; to samo w kolejka_h100, buck_rekrutacja, alex_prad, zwolnienia_96 | Wytyczne 1.29: krawędź arkusza nie wchodzi w kadr |
| Cz. 1 1:57–2:00 (riva_zegar): głowa i podniesiona ręka Jensena zasłaniają 30 DAYS; kontrola nic nie zgłaszała | Zegar sklejony w kodzie z dwóch arkuszy nie zapisywał napisu — teraz zapisuje (`zegar30`), kontrola pokazała 17 klatek z błędem. Jensen łapie rękę pracownika i cofa się w lewo, zegar przesuwa i stuka za lewy dolny róg tabliczki; dłoń nie spada już na 0,3 s do biurka po zawieszeniu | Wytyczne 1.36: dekoracja sklejona w kodzie zapisuje swój napis; nowy napis = wiersz w raporcie układu |
| Cz. 2 1:32–1:33 (wallstreet_bunt): tabliczki KILL CUDA! do góry nogami za stołem | Niesione planszą w dół pokazują tył bez napisu; napis wychodzi w drugiej połowie obrotu | Wytyczne 1.34: tabliczka niesiona w dół pokazuje tył |
| Cz. 2 ok. 1:31 (wallstreet_bunt), wyłapane przez kontrolę po poprawce zegara: okrzyk MONEY PIT! wisiał na tabliczce 30 DAYS przez ponad 1 s | Okrzyk nad wyciągniętą ręką analityka, nad tabliczką (760, 310); kontrola ujęcia: 0 błędów, tekst w strefie także przy najeździe na Jensena | Okrzyk nie siada na napisie dekoracji — po każdym nowym wierszu napisu w raporcie układu przejrzyj wszystkie ujęcia, w których ten napis jest |
| Cz. 3 1:02–1:03 (tatuaz_placz): czarny artefakt na ladzie (resztka ekranu NVDA $100) | Telefon na ladzie to cienki korpus leżący płasko (`telefon_lezy`), nie ściśnięty ekran; tak samo w końcówce tatuaz_100 | Wytyczne 1.29: rzecz leżąca płasko ma własny arkusz |
| Cz. 1 0:48 (valentine_grozba): po piknięciu słychać końcówkę „-l” | Whisper kończy „kill” tam, gdzie zaczyna „you”, a „l” przechodzi w „y”: zapas po słowie 0,02 → 0,06 s; `cenzura.py` trzyma zapasy przy każdym słowie i przy ich zmianie piknie od nowa z czystej kopii (bez nagrywania) | Piknięcie przed spółgłoską płynną („l”, „r”) dostaje dłuższy zapas po słowie; odsłuch po każdej zmianie |
| Cz. 3 0:00 (alex_zakup): „Krizhevsky” zjedzone na początku kwestii (Whisper: „Chris Husky”), w cz. 2 1:55 „Alex Krizhevsky” brzmi dobrze | Tekst mówiony `lektor_aktorskie.json`: „Alex Krizhevsky bolted…” — nazwisko w tym samym otoczeniu co w hinton_studenci; tekst rozpiski bez zmian. Do nagrania na nowo | Trudne nazwisko nie otwiera kwestii: przed nim imię albo krótkie słowo |
| Cz. 4 0:47–0:48 (kolejka_h100): „GPUs were harder to get than drugs” zlane i przyspieszone (Whisper: same słowa w 0,9 s) | Tekst mówiony: „…Elon Musk joked: GPUs were harder to get — than drugs.” — pauza przed cytatem i przed puentą. Do nagrania na nowo | Puenta na końcu kwestii ma pauzę przed sobą w tekście mówionym |

## 18.12.2026 — NVIDIA: ręka znikąd, postacie za meblami i rozmazane napisy

Reżyser na czacie: „trzeba poprawić ujęcie 22, bo co to za ręka znikąd tam jest? Tak samo prześledź początkowe 12 ujęć,
bo tam też są jakieś dziwne rzeczy, np. postacie za jakimiś rzeczami, a nie przed”. Do tego trzy uwagi w ujęciach
w Studio z 18.12, 17:36 (ujęcia 31, 44, 52). Numery = kolejność ujęć w Studio.

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| 22 riva_przychod: osobny wycinek rękawa z dłonią kręcił korbą sumatora, nie było widać, czyja to ręka | Za biurkiem stoi pracownik (`inzynier1`, ten sam, który w 23 sięga do zegara) i ciągnie boczną dźwignię sumatora całą lalką | 1.41: dłoń należy do lalki widocznej w kadrze |
| 6 hak_pytanie: biurko w rzędzie lalek, Jensen przed nim z laptopem i kartą na piersi; wydruk chował się za laptopem | Biurko w rzędzie „przód”, Jensen stoi za nim po prawej, przed regałem; wydruk uniesiony na wysokość oczu, ponad laptopa | 1.41: za meblem albo przed nim, rzeczy z blatu nie leżą na torsie |
| 10 valentine_grozba: czek przesuwany po blacie wjeżdżał na Jensena i zasłaniał mu dłoń; przy najeździe na twarz w kadrze zostawała sama dłoń Valentine'a | Czek zatrzymuje się przed Jensenem, dłoń Jensena leży na jego brzegu; palec Valentine'a opada przed najazdem | 1.41: rzecz przesuwana do postaci zatrzymuje się przed nią; najazd nie zostawia samej dłoni |
| 11 nv1_porty: inżynier wychodził za koniec stołu (stół ciął go jak kurtyna), a jego dłoń wystawała zza pada bez ręki | Zostaje za stołem; po wpięciu padów wyrzuca pięść w górę nad padami | 1.41: kto stoi za stołem, nie wychodzi za jego koniec; dłoń nad rzeczami na blacie |
| 31 stanford_haki: „napisy … rozmazane … nie wiadomo, że to są jakieś hełmy pikselowe” — stos kart miał jeden napis GEFORCE o literach ok. 7 px, maska PIXELS z fakturą papieru wyglądała jak plamy | Każda karta ma własny napis GEFORCE (15 px na arkuszu) na gładkim polu; kwadraty maski gładkie, z krawędzią | 1.36: napis ≥ 12 px w kadrze, wzór z gładkich pól |
| 44 odmowa_powod: „napisy mało czytelne” — koperta FREE GPU? i księga „-$” za małe w planie średnim | Księga 28 → 40, koperta 58 → 70, szybki najazd na kopertę 0,45 s przed „no” | 1.36 i 1.39: mały napis na rekwizycie dostaje najazd przed swoim słowem |
| 52 dgx_budowa: „rozmazane teksty i na dole napis odbicie lustrzane” — tabliczka „50 T” na belce prasy zawsze ucięta górną krawędzią; kartka ×250 obracała się w locie o 426° i pokazywała napis do góry nogami | Tabliczka „50 T” usunięta z arkusza belki; kartka obraca się w locie tylko do 61° | 1.34: lecący napis obraca się najwyżej o ±90°; 1.36: napis zawsze za krawędzią usunąć |
| 40 wallstreet_bunt (przegląd całego filmu, 18.12 wieczorem): w najeździe na Jensena z lewej krawędzi wchodziła wyciągnięta ręka analityka bez właściciela | Analityk opuszcza palec przed najazdem, machnięcie „precz” na „gone” odpada | 1.41: najazd nie zostawia samej dłoni |
| 41 samotny_cuda (przegląd): najazd 2,6× na plan tablicy wypchnął Jensena za kadr — kreska CUDA rysowała się sama, potem z krawędzi wchodziła ręka z markerem | Najazd 2,0× na plan Jensena, kadr między twarzą a napisem; dłoń przesunięta o paralaksę, marker idzie po kresce | 1.41: postać rysująca na dekoracji zostaje w najeździe |
| 48 alex_cuda (przegląd): porwana tabliczka KILL CUDA! koziołkowała o 600° i pokazywała napis do góry nogami | Kiedy napis szedłby na głowę, widać tył planszy (bez napisu) | 1.34: napis w locie nigdy nie stoi na głowie |

Przegląd ujęć 1–12 klatka po klatce: 1–5, 7, 9 i 12 bez usterek. Wieczorem przegląd wszystkich 68 ujęć (8 klatek na
ujęcie): poza 40, 41 i 48 bez usterek; 25 (Irimajiri odchodzi wzdłuż okna za oparciem krzesła) i 56 (Jensen siada
w fotelu, przez chwilę ramię za oparciem) obejrzane z bliska i zostawione. Ujęcie 8 (dennys_trojka) zaczyna się od czarnej klatki
(rozjaśnienie po ciemnym końcu 7) — zostawione jako przejście, do decyzji reżysera.

## 22.12.2026 — „Gwiezdne wojny”: jakich faktów szukać

Reżyser po konspekcie szkicu D: „Widzisz, zapisz w wytycznych, że musisz szukać właśnie takich faktów niecodziennych”.

| Co zauważył reżyser | Co to zmieniło w filmie | Zasada na przyszłość (gdzie zapisana) |
|---|---|---|
| Najciekawsze są pytania „dlaczego 4, 5, 6 przed 1, 2, 3” i „dlaczego powstały 7, 8, 9, skoro Lucas ich nie chciał”. O to drugie, o sprzedaż Disneyowi i o seriale reżyser zapytał sam, bo w szkicach A–C ich nie było | Szkic D ma osobny akt o 7-8-9, Disneyu i serialach | Przed szkicami lista faktów niecodziennych, każdy sprawdzony u źródła (Oryginalność 3; Metoda 1; karta 2) |
| Limity zasady przeczyły jej bezpiecznikom: „1 fakt na minutę” robi z filmu listę ciekawostek, a „min. 10 kandydatów” zmusza do dokładania zapchajdziur | Szkic D bez wątku seriali; miejsce dostał finał o sprzedaży i konspektach | 3–4 zwroty na cały film, ok. 1 na akt; 5–7 kandydatów przed szkicami (Oryginalność 3) |
| Ciekawy fakt mówiony samym tekstem to za mało | Każdy zwrot szkicu D ma rekwizyt: naklejka, kartka z kapelusza, trzy koperty, nitka | Trzeci bezpiecznik „Rekwizyt” (Oryginalność 3; kolumna w karcie 2) |
| Pełny zapis zasady w kilku plikach szybko się rozjedzie | — | Pełny opis tylko w Oryginalności 3; w CLAUDE.md i Metodzie jedna linijka z odsyłaczem |

## 25.12.2026 — „Gwiezdne wojny”: recenzja pierwszego podglądu z dźwiękiem

Reżyser wkleił recenzję całego filmu (8:17) z poleceniem „popraw to”.

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| 0:30: na drzwiach wisiała robocza tabliczka „TYTUŁ ROBOCZY / placeholder”, choć tytuł był zatwierdzony trzy dni wcześniej | „STAR WARS WAS NEVER PLANNED” na tabliczce (`prawa.TYTUL`) | Zaślepka w kadrze to błąd: `kontrola_filmu.py` szuka jej w kodzie ujęć przed wysłaniem podglądu |
| Akty 2–7 miały kurtynę z numerem, akt 1 nie | Kurtyna z naklejką 1 na styku ujęć 6 i 7, bez wydłużania ciszy | Numerowanie części jest komplet albo wcale: skoro jest 2, musi być 1 |
| Bohater zmieniał się na młodego artystę i na dziewczynę, a na karcie dalej stało AGE 60 | Rzucona kredka przekreśla też AGE 60 | Kiedy na planszy zmienia się jedna cecha, sprawdź wszystkie pozostałe wiersze |
| Lektor: „two handwritten pages”, w kadrze ściana notatek i sterta kulek | Dwie kartki z numerami 1 i 2, pokój bez innych papierów | Liczba w kwestii = tyle rzeczy w kadrze, a podobnych rzeczy obok nie ma |
| Szpital: Lucas kiwał się w kółko tym samym ruchem | Siada, podnosi głowę, ból zgina go wpół, prostuje się; kamera podchodzi | Scena poważna też ma wydarzenia; ruch z klatek kluczowych, nie sam sinus |
| Między TWO i FIVE stały klocki III i IV i myliły | Karty THREE i FOUR tą samą czcionką, odwracają się po kolei po TWO | Jeden ciąg numerów w ujęciu ma jeden zapis |
| „Uh” i „Um” na początku dwóch kwestii; `wtracenia_lektora.py` istniał, ale nie był uruchomiony | Obie kwestie nagrane od nowa; w nowych nagraniach kontrola złapała jeszcze „Um” w `serial_srodek`, a w miksie „Ah” w `d_spotkanie` | `docos/wtracenia_lektora.py` obowiązkowo po każdym nagraniu **i jeszcze raz na próbkach mp4 każdego aktu**: krótkie „Ah” przed „Then” słychać dopiero w miksie. Najczęściej dotyczy kwestii zaczętych od „Th…” |
| „Iger” w trzech kwestiach brzmiał jak „Igor” | Pisownia do czytania „Eiger” zamiast „Eyegur”, a krótkie wtrącenia „Iger writes” przebudowane („Bob Iger says”, „in Iger's telling”): nieakcentowane nazwisko zlewało się z czasownikiem | Nazwisko sprawdza się w każdej kwestii, w której pada, a nie tylko w próbnej; w krótkim wtrąceniu stoi z imieniem albo przed wyraźną spółgłoską |
| 24 z 83 kwestii zaczynały się od „But”, czasem trzy po kolei | Dziesięć kwestii przeredagowanych, zostało 14, nigdy dwie obok siebie | Zwrot akcji to „ale” w historii, a nie słowo „But” na początku zdania |

## 25.12.2026 — „Gwiezdne wojny”: nowe otwarcie i druga recenzja

Reżyser: „początek filmu tak do 25 s jest bardzo nudny i nie wiadomo, o co chodzi”, potem „ZROB TO OTWARCIE” i recenzja drugiego podglądu.

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| Pierwsze 25 s: maszynopis, numery i okienka, a widz nie wie, o jakim filmie mowa | Teatr cieni z pojedynkiem na miecze od pierwszej klatki, temat pada w pierwszym zdaniu, wątpliwość w dziewiątej sekundzie | Pierwszy obraz pokazuje temat tak, żeby rozpoznał go ktoś, kto nie czytał tytułu; najpierw to, co widz już wie, potem „ale” |
| 5:32: konary dębu doklejone osobnymi paskami, jeden wyglądał na oderwany i lewitujący | Pień i konary to jeden wycięty kształt ze zwężonymi końcami | Części jednej rzeczy łączy się w jeden kształt przed wycięciem; osobny obrys w środku rzeczy czyta się jak przerwa |
| 0:30: stempel trafiał w róg tabliczki, a tusz zostawał na drzwiach | Puste pole na tabliczce, cały odcisk na niej i spada razem z nią | Ślad zostaje na tym, w co uderzono, i porusza się razem z tą rzeczą |
| 2:45: szpital po pierwszej poprawce dalej najsztywniejszy | Nowa inscenizacja: łóżko wjeżdża, pielęgniarka, zapis serca | Kiedy druga recenzja wraca do tej samej sceny, zmienia się inscenizację, a nie klatki tej samej pozy |
| 3:08: oba rękawy Lucasa na sobie po jednej stronie okładki | Lewa dłoń na stole obok, prawa na okładce | Dwie ręce tej samej lalki idą w różne miejsca |
| 4:27: gag z THREE i FOUR trwał 1,6 s | Cyfry stoją ponad 2,5 s i chwieją się, zanim spadną | Napis, który jest puentą, ma co najmniej 2 s, zanim zacznie się ruszać |
| 6:50: ucięta mała postać w rogu za olbrzymem | Postać usunięta z ujęcia | Postać z poprzedniego ujęcia zostaje w scenie tylko wtedy, gdy mieści się w nowym kadrze |
| 5:31: „past” brzmiało jak „path” | Kwestia nagrana od nowa | Słowo kończące się na „-st” przed spółgłoską odsłuchuje się osobno |

## 25.12.2026 — „Gwiezdne wojny”: trzecia tura uwag

Reżyser po obejrzeniu 8:43: „napraw ręce tej pani, bo ma je do środka obie”, „tej pielęgniarce daj stetoskop”, „na końcu jakaś scena walki Obi-Wana z Anakinem”.

| Co było nie tak | Jak poprawione | Zasada na przyszłość |
|---|---|---|
| 1:13: urzędniczka miała obie ręce skrzyżowane do środka: cele dłoni stały w miejscu, a lalka się odwróciła i barki zamieniły się stronami | Każda dłoń leży po stronie własnego barku, łokcie na zewnątrz; tak samo osoby przy stole w 7:48 i prezes w 3:41 | Cel dłoni liczy się od barku, nie od stałego punktu na stole; po odwróceniu lalki cele zamieniają się razem z barkami |
| 3:03: pielęgniarka łapała Lucasa za ramię, a on dziwnie się podrywał | Ma stetoskop na szyi i przykłada krążek do piersi; Lucas zostaje na oparciu, obie ręce wyskakują w górę, pisak rysuje ponad cztery razy szybszy puls | Dotyk w scenie idzie przez narzędzie zawodu, a reakcja ma jeden czytelny gest i skutek na przyrządzie w tej samej chwili |
| Film kończył się podliczeniem numerów, bez sceny, na którą czeka widz „Gwiezdnych wojen” | Pojedynek nad papierową lawą i cień przegranego, który staje się złoczyńcą z otwarcia; odręczna kartka z 1978 r. spina to z tezą | Temat z pierwszej klatki wraca w finale w większej skali |
| 8:46: po pojawieniu się cienia nic się już nie działo, a Obi-Wan stał z opuszczonymi rękami | Obi-Wan podnosi ręce i gubi miecz, cień przecina środek kadru, wypalone połówki rozjeżdżają się i odsłaniają następne ujęcie (`po_<klucz>` w `render.py`) | Najmocniejszy obraz sceny sam robi przejście: rzecz z kadru otwiera następne ujęcie, zamiast zwykłego cięcia |
| 8:46: przecinając kadr, ostrze wystawało po drugiej stronie szczeliny, jakby świeciło za nią | Czubek prowadzi cięcie z góry na dół i kończy się w szczelinie, prawa połówka jest rysowana bez ostrza, a światło miecza wpada do środka | Narzędzie, które coś przecina, kończy się w miejscu cięcia: ślad powstaje na jego czubku, a za krawędzią go nie widać |

## Lista kontrolna z dziennika (przed oddaniem każdego filmu i Shortsa)

1. Pierwsza sekunda pokazuje obraz puenty; w żadnym miejscu ponad ok. 1 s bez ruchu na scenie. Zaczepka na lambrekinie
   to zrozumiałe dla każdego pytanie (bez żargonu), najlepiej echo tytułu.
2. Postacie duże (Shorts: ok. 1/4 kadru), znaki obok głów, nie nad nimi; gag skali → najazd na małą postać.
3. Każdy napis i każda tabliczka: nie zasłania twarzy, medalu, innego napisu ani tekstu na dekoracji; tekst dekoracji
   w całości nad paskiem napisów; ręczny podział napisów, gdzie automat tnie wyrażenie.
4. Plansze i dymki: 0,25 s na słowo + 0,8 s, ≥ 1,5 s przed przejściem; po ostatnim słowie bez ogonka.
5. Lalki zwrócone w lewo: napisy na strojach i rekwizytach czytają się normalnie.
6. Lektor: Whisper każdej kwestii i całego miksu, profil głośności bez przerw w słowach; skróty fonetycznie jako słowa
   („Ay Eye”, „Gee Pee You”), bez kropek, spacji między literami i łączników; szczyty filmu z „!”; po nowym nagraniu
   przeliczone chwile wydarzeń. `docos/wtracenia_lektora.py` („uh”, „um”) po każdym nagraniu i na gotowym miksie; nazwiska w każdej kwestii,
   w której padają; dwie kwestie obok siebie nie zaczynają się od „But”.
7. Własne arkusze filmu (podłogi, meble, dekoracje); kontrola scenografii przepisana na ten film; `kontrola_filmu.py`
   zero błędów; `render.py kontrola` (koniec świata) przy każdym nowym ruchu kamery.
8. Mapa: każdy poziom w najbliższym zbliżeniu — każdy kraj ma swój kolor; granica, o której mówi lektor, wyróżniona.
9. Fakty: każda liczba i scena z faktu ma źródło w karcie.
10. Nowy rodzaj dźwięku → próbka do zgody; szczyty < 1,0; efekty przejść przed pierwszym słowem; lektor nad muzyką
    i efektami w chwilach mowy: mediana ≥ 16 dB, 10. centyl ≥ 10 dB (`docos/lektor_nad_muzyka.py`; Buffett miał 11,7 dB
    i reżyser słyszał za cichego lektora).
11. Shorts: 20–30 s (od 8.12 każdy; wcześniej cięty z filmu 25–30 s, rysowany od zera do 60 s), liniowo (żaden ruch dwa
    razy), koniec na gagu albo zdaniu puenty i twardym cięciu, zaczepka nie zdradza puenty przed obrazem; cięty z filmu —
    hasło tytułu długiego filmu w zaczepce i na końcu, koniec na pytaniu-haku filmu; każda kwestia na obrazie, który
    pokazuje jej treść.
12. Długi film: każde ujęcie ma zapis ciągłości (ciąg albo skok z łącznikiem), `kontrola_ciaglosci.py` zero błędów;
    w pierwszych 0,3 s każdego ujęcia coś się rusza, chwile zdarzeń ze słów nagrania, ostatnie wydarzenie ≥ 0,7 s przed
    cięciem (`kontrola_ruchu.py`).
13. Długi film (od filmu po Buffecie): karta 1a wypełniona — test pięciu filmów, punkt widzenia, jedna oś, szkielet,
    wiodący silnik humoru i środek dramaturgii, palety, typ tytułu i kompozycja miniatury inne niż w poprzednim filmie;
    źródła z kilku rodzajów; średnio 5–6,5 s na ujęcie, 1–2 akcje, bez cięć w środku ujęcia, zapowiedź 4–6 × ok. 1 s,
    zbliżenia co najmniej 20 %; ekran = lektor; sceny poważne bez gagów i akcentów muzycznych (Oryginalność; Rytm).
14. Napisy w kadrze: font istnieje (brak = błąd, nie zapasowy font), arkusz kontrolny ujęć z napisami po każdej zmianie
    checkoutu; tekst na ekranie najwyżej 2 linie i z najazdem (NVIDIA 16.12: □□□ w całym filmie).
15. Każda dłoń w kadrze ma swoją lalkę w tym kadrze; kto stoi za meblem, jest za nim cały (nic z blatu na torsie, nie
    wychodzi za koniec stołu); lecący napis nie obraca się dalej niż o ±90°; litery napisu ≥ 12 px w kadrze (NVIDIA 18.12).
15. Puenty: szybki najazd na twarz albo szczegół, mina na słowie, 1 s ciszy w muzyce przed puentą, finał narasta, koniec
    ostrym cięciem z dźwiękiem; prawdziwa osoba = jedna lalka, postacie razem różne sylwetką, żaden gag dwa razy
    (Wytyczne 1.39–1.40).
