# Karta filmu: Joulupukki — fiński Mikołaj, którego imię znaczy „świąteczny kozioł”

Kolejność i zasady: Podręcznik → „Metoda filmu od A do Z” (`docs/podrecznik/00_METODA.md`). Decyzje reżysera jego słowami,
z datą.

Paper Theatre · lektor EN · 16:9 · **cel ok. 5:30** (Gemini, 2.12.2026 — wiążące; to eksperyment 4 z Metody „krótszy film”,
przy otwarciu w akcji = eksperyment 1) · gałąź `joulupukki` (worktree `.claude/worktrees/joulupukki`, z gałęzi `dune`) ·
Studio `prj_b85e1236437442b2` · silnik: `dune` (`output/szamil-diuna`: `uklad.py`, `render.py`, `na_zywo.py`) ·
publikacja przed 24.12 (popyt rośnie do Wigilii, po świętach spada).

## Etapy

- [x] 1. Pomysł i badanie — decyzja: „Chcę, abyśmy stworzyli film o Mikołaju… Skorzystaj też z podręczników i wytycznych
  i rozpocznij procedurę tworzenia filmu” (2.12.2026, z rozmową z Gemini jako kątem)
- [x] 2. Szkice ujęć (trzy, z mapą tempa, scenografią, gagami i opakowaniem) — wybór: „Ja bym wziął B a te piwo zamienił na grzane wino” (2.12.2026, po ocenie Gemini: „Najlepiej wypada B”); szkic B zatwierdzony w Studio z tym cytatem
- [x] 3–4. Pierwsze 3 minuty i plan scenografii (szkic B, sekcje 4–5)
- [ ] 5. Rozpiska (`ujecia/dane.py`, 47 ujęć, 5:40, rytm 0 uwag) ✓, księga (`ujecia/ksiega.py`) ✓, ciągłość 0/0/4 ✓ (2.12), rysunek: kurtyna startu, hak i akt I (13 ujęć, 0:06–1:56) ✓ w Studio na żywo (3.12); akty II–IV (24 ujęcia) i zapowiedź (10 wycinków) ✓ narysowane 3.12 na „I kontynuuj potem kolejne akty”, przegląd element → klatka `przeglad_akty2-4.md`; lekkie próbki wszystkich aktów wysłane 3.12 („z każdego aktu zrób próbki leciutkie”); analiza Gemini próbek II–IV wykonana 3.12 („wykonaj te analizy jego”, księga D7): akt III 8 → 5 ujęć (trzy skoki), akty bez kurtyn i plansz, pauzy 1,0 s, ≤ 3,5 s bez zmiany w kadrze, jedna tabliczka naraz — 44 ujęcia, 5:03
- [ ] 6. Lektor i dźwięk — zgoda na próbkę nowego dźwięku (fiński folk, kantele, dzwonki sań): „[…]” ([data])
- [ ] 7. Kontrole: `kontrola_filmu.py` 0 błędów, Gotowość filmu zielona, Studio sprawdzone
- [ ] 8. Tury markerów, render (reżyser), zestaw publikacji — render 1080p na prośbę reżysera: „po tym renderuj 1080p, 3x tytuł (sprawdź, jakie jest obłożenie, analizę w wyszukiwarce youtube), 1x opis, 3x miniaturka 1080p” (4.12.2026): `~/Downloads/Joulupukki_final_4.12/`, zestaw `output/joulupukki/publikacja/PUBLIKACJA.md`
- [ ] 9. Prognoza w ciemno — zapisana [data], przed statystykami
- [ ] 10. Wyniki 48 h / 7 / 28 dni po źródłach ruchu, opakowanie, jedna decyzja

## 1. Pomysł i badanie

- **Źródło kąta:** rozmowa reżysera z Gemini (2.12.2026): kontrast znanego Mikołaja z koziołkiem, który żądał resztek;
  film ok. 5:30, cięcie co 3–5 s, „żadnego statycznego kadru powyżej 4–5 sekund”, mikro-pętla co 45–60 s; tytuł pod masowego
  widza (Santa + goat), nie sama nazwa Joulupukki.
- **Popyt (wyszukiwarka YouTube, 2.12.2026):** ogólne „pochodzenie Mikołaja” ma ogromną widownię — „The origin of Santa
  Claus” 10 mln, „The TRUE Origin of Santa Claus & Old Christmas Traditions” 7,2 mln, „The Dark Origins of Santa and His
  Elves” 546 tys., „The Messed Up Origins of Santa Claus” 381 tys., „How a Bishop Becomes Santa Claus” 142 tys. w 4 dni.
  Kozioł: „Arson as a Christmas Tradition: The Gävle Goat” (Tom Scott) 1,3 mln, „The GOAT of Holiday Animals” (Extra
  History) 304 tys.
- **Nasycenie tego tygodnia:** temat kozła jest gorący w Shortsach — „Finland's Santa Claus Is a Yule Goat” 24 tys.
  w 3 tyg., „Santa Only Works One Night a Year Because of Some Goats” 2,9 tys. w 2 dni, „Santa Used to Be a Scary Goat”
  1,4 tys. w 1 dzień, kilka Shortsów o Gävle po 1 tys. W długim formacie mało: „Joulupukki: Finland's Santa Was a Goat!”
  285 w 2 tyg., „Why Finland's Santa Is a Goat | Joulupukki” 18 w 1 dzień, Anttimation 10 tys. sprzed 5 lat. Wniosek:
  długi film ma miejsce, tytuł musi się różnić od „Finland's Santa Was a Goat” (już są dwa niemal takie same).
- **Trzy kąty = trzy szkice** (w Studio, etap „Szkice ujęć”; szczegóły `szkice/SZKICE.md`):

| Kąt | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu | Scena akcji na start | Dowód popytu |
|---|---|---|---|---|---|---|
| A · Według Gemini | Mikołaj, którego znasz, w Finlandii nazywa się „świąteczny kozioł” — a kozioł kiedyś żądał piwa | kozioł / Joulupukki | kozioł zrzuca Mikołaja ze sceny; biskup, Ameryka, radio | skąd czerwony płaszcz, biskup i adres na fjeldzie, i czemu imię zostało kozłem | kozły walą w drzwi chaty (0:04 trzask, 0:11 drzwi) | wątek „dark origins of Santa” 381–546 tys. |
| B · Puk, puk | Fiński Mikołaj puka do drzwi — a pierwszy, który pukał, był kozłem po piwo | drzwi i ten, kto za nimi stoi | kozioł z XIX w. wchodzi w dzisiejszą Wigilię | że pukanie do drzwi zostało po kozłach | kozioł w progu, dzieci pod stół (0:18) | Shortsy „When Joulupukki Knocks at the Door” 1,9 tys., „The Goat at the Door” |
| C · Mikołaj kontra kozioł | Ktoś przebrany za Mikołaja spalił w 2005 słomianego kozła — a w Finlandii Mikołaj JEST kozłem | Mikołaj i kozioł jako rywale | „Santa is the goat” | że kozła nie da się pozbyć — zmienił tylko płaszcz | płonące strzały w Gävle (0:19) | Gävle: Tom Scott 1,3 mln, Shortsy tego tygodnia 1–3 tys. |

- Tytuły sprawdzone w wyszukiwarce YouTube 2.12.2026 (żaden nie istnieje): „Finland's Santa Was No Saint — His Name Means
  'Christmas Goat'”, „Before Santa, a Goat Knocked on Your Door” (najbliższe: „Yule Goat: The Christmas Visitor Who Came
  Before Santa” 798), „Santa Claus vs the Christmas Goat”. Propozycja Gemini „Why Finland's Santa Was Actually a Goat”
  jest prawie tym samym co „Joulupukki: Finland's Santa Was a Goat!” i „Why Finland's Santa Is a Goat” — odpada.

## 2. Fakty

Źródła sprawdzone 2.12.2026. Skróty: Yle = [Finnish Christmas traditions explained](https://yle.fi/a/3-12236370);
JP = [Wikipedia: Joulupukki](https://en.wikipedia.org/wiki/Joulupukki); YG = [Wikipedia: Yule goat](https://en.wikipedia.org/wiki/Yule_goat);
SKD = [Wikipedia: Saint Knut's Day](https://en.wikipedia.org/wiki/Saint_Knut%27s_Day);
PDR = [Public Domain Review: Nuuttipukki (1928)](https://publicdomainreview.org/collection/nuuttipukki/).

| Twierdzenie (tak, jak powie lektor) | Źródło | Jak pokażę |
|---|---|---|
| Joulupukki literally means Christmas goat (pukki = kozioł, ze staroszwedzkiego bukker) | JP, Yle | tabliczka JOULUPUKKI = CHRISTMAS GOAT |
| 13 stycznia (dzień św. Kanuta, koniec świąt) młodzi mężczyźni przebierali się za kozły | SKD, PDR, Yle | droga przez wieś o zmierzchu |
| Kożuch na lewą stronę, maska z kory brzozowej albo skóry, rogi, czasem witka z sauny jako ogon | SKD, PDR | przebieranie w oborze |
| Chodzili od domu do domu i żądali resztek jedzenia, zwłaszcza alkoholu; pili mętny osad z dna beczki | SKD, PDR | izba przy stole, beczka |
| Odmowa: straszyli dzieci; „committed evil deeds”; PDR: „havoc ensued” | Yle, SKD, PDR | kozioł pod stołem, psoty na podwórzu |
| Przebrani zostawali anonimowi | PDR | gag z maską (inscenizacja: „MATTI?!”) |
| W źródłach pisanych od połowy XIX w., zwyczaj zapewne starszy | PDR | pracownia ludoznawcy |
| Dziś na Nuutti chodzą dzieci (Satakunta, Finlandia Południowo-Zachodnia, Ostrobotnia, Wyspy Alandzkie) | SKD, PDR | dzieci w rogach, sok zamiast piwa |
| W XIX w. rola kozła w krajach nordyckich przeszła w dawanie prezentów, potem zastąpił go tomte/nisse; w Finlandii została nazwa | YG | kozioł zmienia pracę |
| Archiwista Juha Nirkko: ok. sto lat temu Mikołaj przychodził w kożuchu i zanim dał prezent, chciał przestraszyć dzieci | Yle | szkolna zabawa ok. 1920 |
| Biskup Mikołaj z Miry (dziś Turcja), IV w. | [Britannica](https://www.britannica.com/biography/Saint-Nicholas) | port Myry |
| Legenda: złoto przez okno na posag trzech córek (najstarszy zapis — żywot Metodego, IX w.) | [Britannica](https://www.britannica.com/biography/Saint-Nicholas), [Wikipedia](https://en.wikipedia.org/wiki/Saint_Nicholas) | nocna uliczka; „Legend says…” |
| Późna legenda: policzek dla Ariusza na soborze nicejskim (325) | [Britannica](https://www.britannica.com/biography/Saint-Nicholas), [catholic.org](https://www.catholic.org/saints/saint.php?saint_id=371) | „much later legend” |
| 1087: marynarze z Bari (47 według tradycji) zabrali jego kości z Miry do Włoch | [St Nicholas Center](https://www.stnicholascenter.org/who-is-st-nicholas/saint-in-bari/bari-sailors-1087), [Wikipedia](https://en.wikipedia.org/wiki/Translation_of_the_Relics_of_Saint_Nicholas_from_Myra_to_Bari) | kościół nocą, łódź |
| 1823: wiersz „A Visit from St. Nicholas” — sanie, osiem reniferów, komin | [Wikipedia](https://en.wikipedia.org/wiki/A_Visit_from_St._Nicholas) (do potwierdzenia w tekście wiersza przed rozpiską) | dachy Nowego Jorku |
| 3.01.1863: Thomas Nast, „Santa Claus in Camp”, okładka Harper's Weekly — prezenty dla żołnierzy Unii | [The Met](https://metmuseum.org/art/collection/search/429261), [Smithsonian](https://www.smithsonianmag.com/history/civil-war-cartoonist-created-modern-image-santa-claus-union-propaganda-180971074/) | obóz w śniegu |
| Nast rysował Mikołaja do 1886; płaszcz z brązowego (tan) stał się czerwony | [Coca-Cola: Haddon Sundblom](https://www.coca-colacompany.com/about-us/history/haddon-sundblom-and-the-coca-cola-santas), [PDR: A Pictorial History of Santa](https://publicdomainreview.org/collection/a-pictorial-history-of-santa-claus) | drukarnia |
| Reklamy z 1931 (Sundblom) ustaliły wygląd, ale czerwieni nie wymyśliły | j.w., [Wikipedia: Santa suit](https://en.wikipedia.org/wiki/Santa_suit) | ulica lat 30. — bez nazwy marki |
| 1927: „wujek Markus” (Markus Rautio) w radiu: Mikołaj mieszka na Korvatunturi; nagranie nie zachowało się | Yle, [Wikipedia: Markus Rautio](https://en.wikipedia.org/wiki/Markus_Rautio) | studio radiowe, pusta płyta |
| Korvatunturi = „Ucho-fjeld” na granicy z Rosją; „podobno” słyszy życzenia każdego dziecka | [Wikipedia: Korvatunturi](https://en.wikipedia.org/wiki/Korvatunturi) | góra-ucho |
| 1950: wizyta Eleanor Roosevelt na kole podbiegunowym, chata gotowa w niecałe dwa tygodnie (11.06.1950); z niej wyrosła Wioska Mikołaja | [Santa Claus Village: Roosevelt cottage](https://santaclausvillage.info/info-and-tips/roosevelt-cottage/), [Wikipedia](https://en.wikipedia.org/wiki/Santa_Claus_Village) | budowa chaty |
| W Wigilię fiński Mikołaj puka do drzwi i pyta, czy są tu grzeczne dzieci („Onkos täällä kilttejä lapsia?”) | [finland.fi](https://finland.fi/?p=113931), [Time Out](https://www.timeout.com/finland/travel/meeting-santa-in-finland-everything-you-need-to-know) | dzisiejsze drzwi |
| Gävle: kozioł ze słomy od 1966; do grudnia 2025 zniszczony lub uszkodzony 43 razy z 60, spalony 30 razy | [Wikipedia: Gävle goat](https://en.wikipedia.org/wiki/G%C3%A4vle_goat) | plac w Gävle, licznik 30 |
| 3.12.2005: dwie osoby przebrane za Mikołaja i piernikowego ludzika spaliły kozła płonącymi strzałami (wg świadków); został stalowy szkielet; nowy stał 5.12 | [Wikipedia: Gävle goat](https://en.wikipedia.org/wiki/G%C3%A4vle_goat), [NPR](https://www.npr.org/sections/thetwo-way/2016/11/30/503881528/swedish-revelers-get-their-goat-again-as-holiday-tradition-meets-annual-arson) | hak C |

- **Poprawki wobec rozmowy z Gemini (fakty, nie ocena):**
  1. „beating people with a stick” — żadne źródło tego nie mówi (Yle, SKD, PDR, JP, YG). Lektor mówi: straszyli dzieci, psocili,
     kto odmówił. Kij zostaje jako rekwizyt do walenia w drzwi.
  2. „centuries ago” — źródła pisane od połowy XIX w.; lektor: „from the mid-1800s on… probably much older”.
  3. „One American pop-culture shift” — czerwony płaszcz to Nast (XIX w.), reklamy z 1931 go utrwaliły; mit „wymyśliła go
     Coca-Cola” omijamy (nie powtarzamy go, a znaku towarowego nie pokazujemy).
  4. „pagan custom” — nie mówimy „pogański”: źródła wiążą kozła z żniwnym Kekri tylko jako możliwość (PDR), a z kozłami Thora —
     jako niepotwierdzoną „popularną teorię” (YG). W kwestiach tego nie ma.
- **Sporne albo legendarne → jak to mówi lektor:** złoto przez okno — „Legend says…”; pończochy — „In later retellings…”;
  policzek — „Another, much later legend claims…”; ucho, które słyszy dzieci — „where Santa could hear” (bajka radiowa);
  Gävle 2005 — „someone dressed as Santa Claus” (stroje znane z relacji świadków).
- **Inscenizacja wymyślona przez nas:** MATTI?! pod maską, kot na rogach, beknięcie gaszące świecę, mole z sakiewki, sakiewka
  w głowę ojca, mewa na mitrze, renifery ciągnące Mikołaja z komina, nadymany Mikołaj Nasta, „BEER!” do ucha, cieśle
  w przyspieszonym tempie, rogi pod czapką na końcu, kozioł z XIX w. w dzisiejszym domu (B), Mikołaj z rogami (C).
- Do sprawdzenia przed rozpiską: tekst wiersza z 1823 (renifery, komin); „patron dzieci” (Britannica); czy wysokość
  kozła z Gävle (ok. 13 m) jest w źródle, jeśli padnie w kwestii (dziś nie pada).

## 3. Szkice i opakowanie

- Szkice: `docs/filmy/joulupukki/szkice/{a,b,c}/szkic.json` (budowa: `szkice/buduj_szkice.py`, podsumowanie i kontrole:
  `szkice/SZKICE.md`) · wybór reżysera: **B · Puk, puk** z grzanym winem zamiast piwa (2.12.2026); B po zmianie: `szkice/SZKICE_b.md`, rozpiska z niego w `ujecia/dane.py`.
- **Ocena Gemini po szkicach (2.12, wiążące):** pochwała weryfikacji faktów, tytułów i tempa; „Najlepiej wypada B (ewentualnie z krótkim nawiązaniem do Gävle jako jednego z przykładów, jeśli nie rozciągnie to startu)” → Gävle zostaje jednym ujęciem w akcie IV (4:51), nie na starcie; zdjęcia z 1928 „krótko jako kontrast/dowód autentyczności… ostry akcent na 1–2 sekundy” → ujęcie `foto` (1:34): błysk magnezji i zdjęcie na cały kadr ok. 1,8 s, wokół teatr — czeka na zgodę reżysera na pobranie (5 plików JPG po 1,4–1,7 MB z pdr-assets.b-cdn.net, Public Domain Review).
- **Grzane wino (decyzja reżysera, księga D2):** w dzisiejszym domu kozioł chce grzanego wina (hak, gagi, miniatura „MULLED WINE?!”); w kwestiach o XIX w. „something to drink”, na obrazie dzban i beczka — glögi przyszło do Finlandii ok. 1900 i w każdym domu pije się je od lat 60.–70. ([Wikipedia: Glögg](https://en.wikipedia.org/wiki/Gl%C3%B6gg)), a źródła o kozłach mówią o osadzie piwa z beczki.

| Szkic | Długość | Ujęć | Pierwszy konflikt | Akcje przed 3:00 | Dekoracji / 2 min (min.) | Cięcie średnio | Gagi |
|---|---|---|---|---|---|---|---|
| A · Według Gemini | 5:15 | 39 | 0:04 | 9 | 11 | 3,9 s | 28 |
| B · Puk, puk | 5:23 | 46 | 0:18 | 9 | 10 | 3,7 s | 28 |
| C · Mikołaj kontra kozioł | 5:34 | 47 | 0:19 | 9 | 9 | 3,7 s | 29 |

- Zasada Gemini „cięcie co 3–5 s, żaden kadr bez zmiany dłużej niż 4–5 s” → w szkicach: ujęcie z kwestią ma 2–4 wydarzenia na
  słowach lektora, ujęcie dłuższe niż 5 s dostaje cięcie na inny plan na słowie (cięcie średnio co 3,7–3,9 s), żaden kadr nie
  stoi bez zmiany dłużej niż 4,5 s (kontrola w `buduj_szkice.py`). Zasady rytmu z 28.11 dalej obowiązują (bez samotnych
  krótkich wstawek, bez trzech równych ujęć z rzędu).
- Opakowanie — trzy pary do Test & Compare (każda obiecuje to, co pokazuje pierwsza minuta swojego szkicu; po wyborze dwie
  pozostałe pary przepiszę pod wybrany początek):

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| 1 (A) | Finland's Santa Was No Saint — His Name Means 'Christmas Goat' | po lewej uśmiechnięty papierowy Mikołaj, po prawej rogaty kozioł w czerwonej czapce z kopytem na drzwiach; NOT A SAINT (Gemini) | kozioł zrzuca Mikołaja ze sceny, CHRISTMAS GOAT, kozły u drzwi |
| 2 (B) — **główna** | Before Santa, a Goat Knocked on Your Door | nocne drzwi, w progu wielki kozioł w masce z kory z parującym kubkiem grzanego wina, przerażone dziecko; MULLED WINE?! | kozioł w progu dzisiejszego domu |
| 3 (C) | Santa Claus vs the Christmas Goat | Mikołaj z łukiem i płonącą strzałą (biały obrys, zła mina), po prawej płonący słomiany kozioł; WHY?! | płonące strzały w Gävle |

## 4. Pierwsze 3 minuty (po wyborze szkicu — dziś mapy tempa wszystkich trzech w `szkice/SZKICE.md`)

| Czas | Co się dzieje na scenie | Konflikt? | Kwestia EN |
|---|---|---|---|
| A 0:00–0:04 | uśmiechnięty Mikołaj, trzask | — | Everyone knows this Santa: red, round and generous. |
| A 0:04–0:10 | kozioł zrzuca Mikołaja ze sceny, JOULUPUKKI = CHRISTMAS GOAT | tak | But in Finland, his name is Joulupukki… |
| B 0:00–0:06 / 0:06–0:09 | zapowiedź / kurtyna | — | Finland's Santa knocks on the front door… / And it wanted beer. |
| B 0:17–0:26 | kozioł w progu, dzieci pod stół, tata z miotłą | tak | But open that door a hundred and fifty years ago… |
| C 0:00–0:06 / 0:06–0:10 | zapowiedź / kurtyna | — | Santa against a giant goat… / Guess which one is the saint. |
| C 0:18–0:27 | płonąca strzała, kozioł zapada się do stalowego szkieletu | tak | He brought a gingerbread man and flaming arrows… |

- W 0:06–0:30: A ma tabliczkę z nazwą (Gemini) w trakcie konfliktu; B i C — nazwa dopiero po konflikcie (0:26 i 0:37).
  Przedstawiania postaci z podpisami i tła od początku chronologii nie ma w żadnym.

## 5. Scenografia

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| Fińska wieś zimą | droga przez wieś o zmierzchu (jazda bokiem) | obora przy latarni (wnętrze) | zamarznięte jezioro nocą z zorzą |
| Chata chłopska XIX w. | z zewnątrz nocą, drzwi z latarnią | izba przy stole z resztkami | podwórze z boku: drwa, sanie |
| Myra, IV w. | port w słońcu | nocna uliczka z oknem | wnętrze z paleniskiem i pończochami |
| Kościół | sala soboru | kościół w Myrze nocą z sarkofagiem | — |
| Ameryka XIX w. | dachy Nowego Jorku nocą | obóz w śniegu | drukarnia |
| Dom fiński ok. 1900–1920 | izba z pierwszą choinką | szkolna zabawa gwiazdkowa | — |
| Laponia | fjeldy w dzień, Korvatunturi-ucho | koło podbiegunowe latem 1950 | wioska Mikołaja zimą nocą |
| Dzisiejsza Finlandia | dom z zewnątrz w Wigilię | pokój z choinką i drzwiami | ulica 13 stycznia w dzień |
| Pojedyncze | teatr (pusta scena, scena przedzielona, stół krawiecki), radio 1927, ulica lat 30., Gävle (noc, ogień, dzień), pracownia ludoznawcy | | |

- Dekoracji na każde 2 minuty: najmniej 9–11 (szkice) · wszystkie własne, z poprzedniego filmu tylko silnik.
- Zdjęcia nuuttipukki z 1928 (Toivo Kaukoranta, Fińska Agencja Dziedzictwa; PDR: „PD 50 Years”, kopia cyfrowa CC BY) mogłyby
  pójść jako Ken Burns „prawdziwe zdjęcie” — tylko za zgodą reżysera na pobranie i po sprawdzeniu licencji na stronie Finny.

## 6–8. Produkcja, kontrole, publikacja

- Rozpiska `dane.py` · księga · ciągłość 0/0/4 (waga 1 świadoma, księga D5) · silnik z gałęzi `dune` (`uklad.py`, `render.py`, `na_zywo.py`), zestaw `output/joulupukki/zestaw_jp.py` (część fińska na końcu: kozły z maską z kory, rogami i witką, rodzina, gospodarze, dekoracje zimy) · scenografie na końcu `scena.py` · ujęcia `ujecia_a.py` · arkusze klatek aktu I obejrzane 3.12 (poprawione: skala lalek wobec mebli, beczka w kadrze, sanie z gospodarzem w kadrze w chwili gagu, czapa śniegu ląduje na kozłach, drzwi i latarnia wyrastają z chatą) · koniec świata: 13/13 OK · dekoracji w akcie I: 8 w 1:50 · akty II–IV (3.12): ujęcia w `ujecia_b.py`, scenografie Myry, Nowego Jorku, obozu, drukarni, izby 1900, szkoły, radia, fjeldów, koła podbiegunowego, wioski, ulicy dziś, Gävle; po arkuszach poprawione: łódź w łuku (bari), czytelne głosiki (korva), cień z rogami (koniec3, puk), cieśle po bokach chaty (roosevelt), dzieci w kadrze (nuutti_dzis), płomienie i licznik (gavle), worek (grzeczne), tabliczki i pastorał (nazwa), chwyt pastorału i paczki (u = 0,79 — trzonek nie jest na środku wycinka)
- Lektor (klon, Whisper): […] · dźwięk: nowy rodzaj (fiński folk, kantele, dzwonki sań, motyw Mikołaja) → próbka · próbka: […]
- `kontrola_filmu.py joulupukki --studio --podglad`: […] błędów ([data]) · Gotowość filmu: […]
- Tury markerów: 3.12 — uwagi bez markerów: „Bezalkoholowe, bo prowadzi sanie” (etykieta ALCOHOL-FREE, kozły odjeżdżają saniami, „HE'S DRIVING THE SLEIGH!”, powrót w puencie) i „zrób dużo tych assetów, żeby się nie tak nie powtarzały” (8 kozłów, 8 świerków, 8 domów, 3 chaty, spichlerz, sauna, studnia, stodoła, domy sąsiadów; każde pukanie to inny dom) · render końcowy (reżyser): […]
- 3.12, ocena Gemini próbki aktu I (wiążące): plansza zastępcza → papierowa fotografia w sepii „Tammela, 1928”; więcej cięć, zbliżeń i drobiazgów w wsi, oborze, izbie i na podwórzu; kurtyna aktu ostra (0,3 s). Film 5:39,3.
- 4.12, reżyser po obejrzeniu całego filmu („na początku mało się dzieje, pod koniec przyspiesza”; „scena n zaczyna się na nowo”;
  kozioł znika w 30/44; „przejrzyj wszystkie ujęcia i skonfrontuj z wytycznymi i Gemini”): chwile zdarzeń ze słów nagrania,
  akcja od pierwszej klatki w 26 ujęciach, zapis ciągłości `ujecia/dane.py` → `CIAGLOSC_UJEC` (8 ciągów, 26 skoków z łącznikiem)
  i `kontrola_ciaglosci.py` (0 błędów), `kontrola_ruchu.py`, jedna przemiana biskupa (dach w „ameryka”), akt I bez czarnych
  ekranów; opisy i efekty od nowa; Wytyczne 1.35. Raport: `uwagi_rezysera_2026-12-04.md`.
- `PUBLIKACJA.md`: tytuł, opis z rozdziałami, napisy EN i PL, przypięty komentarz, Shortsy: […]
- Publikacja: [data, godzina — najpóźniej ok. 15.12] · reklama: [nie / od … — przy ≥ 60 % w 30 s z ruchu organicznego]

## 9. Prognoza w ciemno ([data] — przed statystykami, później jej nie poprawiamy)

- […]

## 10. Wyniki

| Odczyt | 48 h | 7 dni | 28 dni |
|---|---|---|---|
| Wyświetlenia miniatury / CTR | […] | […] | […] |
| Wyświetlenia: z miniatur / reklama / Shortsy / zewnętrzne | […] | […] | […] |
| Średni czas / procent obejrzenia (organiczny) | […] | […] | […] |
| Zostaje w 6 / 15 / 30 / 60 s / 3 min | […] | […] | […] |
| Sekunda wyraźnego spadku (co wtedy na ekranie) | […] | […] | […] |
| Subskrypcje / udostępnienia / komentarze | […] | […] | […] |
