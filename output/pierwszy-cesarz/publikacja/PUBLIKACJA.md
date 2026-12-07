# The First Emperor — materiały do publikacji na YouTube (wersja EN)

Stan na 17.11.2026. Film według rozpiski: **11:18**, 80 ujęć, 69 kwestii.
`opis_en.txt` (z rozdziałami) i `napisy_en.srt` liczy skrypt z rozpiski. Po każdej zmianie długości ujęć
albo lektora uruchom go ponownie przed wklejeniem:

```bash
JEZYK=en python3 -I output/pierwszy-cesarz/publikacja.py
```

## Pliki

| Co | Plik |
|---|---|
| Film | `The_First_Emperor_1440p_YouTube.mp4` z `pc\renderuj_en.bat` (robisz Ty) |
| Miniaturka | `output/pierwszy-cesarz/miniatura/miniatura_en_4k_fuji.png` (3840 × 2160, 16 MB; z komputera YouTube przyjmuje do 50 MB). Zapas: `miniatura_en_fuji.jpg` |
| Opis z rozdziałami | `opis_en.txt` |
| Napisy angielskie | `napisy_en.srt` |

## Kanał (raz, przed pierwszym filmem)

### Nazwa

**Paper Theatre**, uchwyt **@PaperTheatre** (wybór reżysera, 17.11.2026). Tytuły filmów zostają w schemacie
„<temat>, Told in Paper Theatre”: kończą się nazwą kanału, więc kanał i tytuły to jedna marka.

Uchwyt: youtube.com/@PaperTheatre zwracał 404 (17.11.2026), ale czy da się go zająć, pokaże dopiero Studio przy
zapisie. Zapasowe: @PaperTheatreHistory (też 404), @ToldInPaperTheatre (też 404).

Na co uważać (wyszukiwarka YouTube 17.11.2026):
- co najmniej 7 kanałów nazywa się „Paper Theatre” albo „The Paper Theatre” (wszystkie poniżej 30 subskrybentów),
  a kilkanaście „Paper Theater”. Przy szukaniu po nazwie kanał nie będzie jedyny: pomaga baner, zdjęcie profilowe
  i to, że nasze filmy są o historii;
- **„Paper Theater”** (@papertheaterclips, 35 subskrybentów, 5 filmów) opowiada „epic stories, ancient legends”
  z wycinanek, czyli robi to samo co my, pod niemal tą samą nazwą. Warto go obserwować;
- pod hasłem „paper theatre” ludzie szukają majsterkowania (Ghibli, Totoro) i bajek dla dzieci. Dlatego w opisie
  kanału, w podpisie na banerze („History, staged in paper”) i w tytułach musi być widać, że to historia.

Rozważane i odrzucone: „Told in Paper Theatre” (wolne, podobny kanał „Told In Paper”), „Paper Theatre Chronicles”
(wolne). Zajęte: Paper Empires (6 kanałów), The Paper Stage, Cutout Chronicles (5), Paper Kingdoms, Paper Dynasties,
Paper Throne, Paper Proscenium, The Paper Curtain, Little Paper Histories.

Nazwę i uchwyt zmienia się w Studio → Personalizacja → Informacje podstawowe. Każde z nich można zmienić najwyżej
2 razy w ciągu 14 dni. Stary uchwyt przez 14 dni przekierowuje na kanał, potem może go zająć ktoś inny.

### Ustawienia

1. **Weryfikacja telefonem** (Ustawienia → Kanał → Dostępność funkcji). Odblokowuje funkcje średniozaawansowane:
   własną miniaturkę i filmy dłuższe niż 15 minut. **Bez tego nie wgrasz miniaturki.**
2. **Funkcje zaawansowane** (tamże): test A/B tytułów. Odblokowuje je weryfikacja tożsamości (dokument albo
   nagranie twarzy) albo historia kanału.
3. **Kanał nie jest dla dzieci:** Ustawienia → Kanał → Ustawienia zaawansowane → Odbiorcy → „Nie, ten kanał nie
   jest przeznaczony dla dzieci”.
4. **Kraj zamieszkania: Polska**, nie USA, choć filmy są dla widzów z USA (Ustawienia → Kanał → Informacje
   podstawowe). Ten kraj decyduje o programie partnerskim, wypłatach i podatkach, a AdSense wymaga prawdziwego kraju
   zamieszkania (adres sprawdza listem z kodem PIN). Tego, kto ogląda filmy, nie ustawia: decydują o tym język
   filmu, tytuł, opis i napisy po angielsku. Stawki reklam zależą od kraju widza, więc widz z USA daje
   amerykańską stawkę także na polskim kanale. Po wejściu do programu partnerskiego: AdSense → Informacje podatkowe
   → formularz W-8BEN (osoba spoza USA). Bez niego Google może potrącać 24% ze wszystkich zarobków, z nim potrąca
   tylko z zarobków od widzów z USA, po stawce z umowy Polska–USA (stawkę sprawdź z księgowym).
5. **Słowa kluczowe kanału** (tamże), o całym kanale, nie o jednym filmie (temat filmu idzie do tagów filmu):
   `history, ancient history, world history, paper theatre, paper theater, animated history, history documentary,
   history storytelling, ancient civilizations, empires, emperors`. Mają małą wagę; najważniejsze jest, żeby
   nie wprowadzały w błąd.
6. **Domyślne ustawienia przesyłania** (Ustawienia → Domyślne ustawienia przesyłania). To, co wpiszesz, pojawia się
   samo przy każdym nowym filmie; dla konkretnego filmu i tak to zmieniasz.
   - Podstawowe informacje:
     - **Tytuł:** `, Told in Paper Theatre`. Przy wgrywaniu dopisujesz temat przed przecinkiem;
     - **Opis:** stała część, która jest pod każdym filmem (część o konkretnym filmie wklejasz nad nią):
       ```
       HOW THIS VIDEO WAS MADE
       Every set, puppet and camera move in this paper theatre is drawn and animated in code. Music and sound effects are synthesized in code. Narration: my own voice, partly recorded and partly an AI clone of my voice.

       More stories from history, staged in paper: subscribe to Paper Theatre.

       #History #PaperTheatre
       ```
     - **Widoczność:** Prywatny. Każdy nowy film zaczyna jako prywatny, więc nic nie wyjdzie publicznie przez
       przypadek; potem Niepubliczny do sprawdzenia i Zaplanuj.
   - Ustawienia zaawansowane: kategoria Edukacja, język filmu angielski, certyfikat napisów „nigdy nie były
     emitowane w telewizji w USA”, licencja standardowa, umieszczanie na stronach: tak, komentarze włączone.
   - **Tagi domyślne** (Ustawienia zaawansowane), wspólne dla wszystkich filmów kanału; temat filmu dopisujesz przy
     wgrywaniu (sekcja „Tagi” niżej):
     ```
     history, ancient history, world history, history documentary, animated history, history animation, paper theatre, paper theater, history storytelling
     ```
6a. **Moderowanie społeczności** (Ustawienia → Moderowanie społeczności):
   - **Komentarze: Włączone, poziom „Podstawowe”** (przesyłaj do sprawdzenia potencjalnie nieodpowiednie
     komentarze), na kanale i pod nowymi filmami. Nie „Rygorystyczna”: przy nowym kanale każdy prawdziwy komentarz
     się liczy, a surowszy filtr zatrzymuje też zwykłe komentarze, które trzeba ręcznie zatwierdzać. Nie „Brak”
     (spam idzie od razu pod film) ani „Przesyłaj wszystkie do sprawdzenia”. „Pokaż, ilu widzów polubiło ten film”:
     zostaw zaznaczone.
   - **Filtry automatyczne:**
     - **Blokuj linki: włącz.** Komentarze z linkami i hasztagami czekają na sprawdzenie; to główna droga spamu
       („napisz na Telegramie”, kryptowaluty). Twoje komentarze i moderatorów to nie dotyczy;
     - **Zablokowane słowa** (komentarz z nimi czeka na sprawdzenie, nie znika):
       ```
       telegram, whatsapp, t.me, wa.me, crypto, bitcoin, forex, sugar daddy, onlyfans, dm me, text me, contact me, sub4sub, check my channel, free robux
       ```
     - moderatorzy i zatwierdzeni użytkownicy: na razie nikt.
     - bez „investment”, „profit”, „trader”: w filmie kupiec uznaje księcia za „investment”, więc widzowie
       cytujący film trafialiby do sprawdzenia;
   - **Kontrola treści** (Studio 17.11.2026): Moderowanie „Podstawowe”; Posty widzów „Wyłączono” (nowy kanał,
     każdy post trzeba by moderować); zablokowane słowa jak wyżej. Zarządzanie użytkownikami: na razie nic.
     Wytyczne kanału (niekonieczne): `Be respectful: argue about history, not about people. No spam, no links.`
   - W pierwszych dniach zaglądaj codziennie do Komentarze → „Wstrzymane do sprawdzenia”: filtr czasem zatrzyma
     zwykły komentarz. Historia Chin i Japonii potrafi ściągać kłótnie polityczne; obraźliwe komentarze ukrywaj,
     a rzeczową krytykę faktów zostaw i odpowiedz na nią ze źródłem.
7. **Opis kanału** (Personalizacja → Informacje podstawowe):

```
History's most dramatic stories, staged in a paper theatre.

Emperors, assassins, conquests and collapses, each told as a full play: scenery that rises out of the stage, puppets on strings, a curtain between the acts. Every set, puppet and camera move is drawn and animated in code, and the music and sound effects are synthesized the same way.

The stories follow the historical sources, and where the chronicles turn into legend, the narration says so.

Narration: my own voice, partly recorded and partly an AI clone of my voice.
```

8. **Wygląd** (Personalizacja → Branding), pliki w `output/pierwszy-cesarz/kanal/` (skrypt `kanal.py`, ten sam
   silnik i wycinki co film, wygląd Fujifilm jak miniaturka):
   - **zdjęcie profilowe:** `profil_fuji.png` (800 × 800). Scena teatru: kurtyna po bokach, złote słońce na nitce nad
     górami. Słońce jest złote, a nie czerwone, bo czerwone koło na jasnym tle wygląda jak flaga Japonii. Czyta się
     także jako kółko 98 px (`podglad_profil_98.png`);
   - **baner:** `baner_paper_theatre_fuji.jpg` (2560 × 1440, 2,3 MB; YouTube przyjmuje do 6 MB, więc nie
     PNG, który ma 6,9 MB). Nazwa i podpis „History, staged in paper” stoją w środku 1546 × 423, który widać też na
     telefonie; kurtyna ze złotymi sznurami w pasie, który widać na komputerze. Odrzucona wersja z „Told in Paper Theatre”:
     `baner_told_in_paper_theatre_fuji.jpg`. Porównanie obu: `porownanie.jpg`;
   - znak wodny „Subskrybuj” 150 × 150 (niekonieczny).
9. **Zabezpieczenie konta:** weryfikacja dwuetapowa na koncie Google.
10. **Po publikacji:** ten film jako zwiastun kanału dla niesubskrybentów (Personalizacja → Układ) i playlista
    „Ancient Asia” jako pierwsza sekcja.

Seria survivalowa 2D (zombie) to inna publiczność niż papierowa historia. Lepiej dać jej osobny kanał, bo YouTube
łatwiej poleca kanał, którego filmy oglądają ci sami widzowie.

## Tytuł

Główny (44 znaki, zatwierdzony przez reżysera 17.11.2026):

```
China's First Emperor, Told in Paper Theatre
```

Do testu A/B (YouTube Studio → **Test i porównanie**; test trwa do 14 dni, wygrywa tytuł z dłuższym czasem
oglądania):

```
The Hostage Boy Who Became China's First Emperor
```

Jeśli test skończy się bez zwycięzcy (przy nowym kanale jest mało wyświetleń), zostaje tytuł główny.

### Jak ustawić test A/B (YouTube Help, 17.11.2026)

1. **Raz, przed pierwszym testem:** Ustawienia → Kanał → Dostępność funkcji → **Funkcje zaawansowane**. Odblokowuje
   się je weryfikacją tożsamości (dokument albo nagranie twarzy) albo historią kanału. Test działa tylko na
   komputerze.
2. Przy wgrywaniu filmu, w polu **Tytuł** kliknij **Testy A/B** (ang. „A/B Testing”). Przy filmie już wgranym:
   Treści → wybierz film → to samo pole.
3. Wybierz **Tylko tytuł** (miniaturka zostaje jedna).
4. Wpisz tytuły w tej kolejności: najpierw „China's First Emperor, Told in Paper Theatre”, potem „The Hostage Boy
   Who Became China's First Emperor”. **Pierwszy wpisany zostaje, gdy test nie wyłoni zwycięzcy.**
5. Kliknij **Gotowe**. Test rusza, kiedy film jest publiczny: nie działa na filmach prywatnych ani oznaczonych jako
   „dla dzieci”. Jeśli Studio nie pozwoli go ustawić przy filmie niepublicznym albo zaplanowanym, dodaj go zaraz po
   publikacji przez Treści.
6. **Podczas testu nie zmieniaj tytułu ani miniaturki** — test sam się zatrzyma i trzeba go zaczynać od nowa.
7. Wyniki: film → Statystyki → **Zasięg** → „Jak przebiega test A/B” → **Zarządzaj testem**. Test trwa od kilku dni
   do 2 tygodni. Wygrywa tytuł z większym czasem oglądania, nie z większą liczbą kliknięć.
8. Możliwe wyniki: **Zwycięzca** (YouTube sam ustawia go wszystkim), **Podobny wynik** (wybierasz sam),
   **Brak rozstrzygnięcia** (zostaje pierwszy wpisany tytuł).

### Dlaczego „Told in Paper Theatre” (wyszukiwarka YouTube, 17.11.2026)

- **Tylko on wyróżnia film.** Nikt na YouTube nie opowiada historii w papierowym teatrze: pod hasłem
  „paper theatre history” są tylko majsterkowanie i spektakle. Temat cesarza zalewają za to małe kanały, które
  w ostatnich tygodniach wrzucały filmy o niemal identycznych tytułach, każdy z kilkudziesięcioma wyświetleniami:
  „The Hostage Kid Who Became China's First Emperor” (5 dni temu, 24 wyświetlenia), „How a Hostage Boy Became
  China's First Emperor” (13 dni, 29), „POV: You Are the Hostage Who Became China's First Emperor”,
  „Qin Shi Huang: The Hostage Prince Who Became China's First Emperor”, trzy razy „The Boy Who Became China's First
  Emperor”. Tytuł z „hostage boy” zginąłby wśród nich.
- **„China's First Emperor” to fraza, którą ludzie wpisują.** Podpowiedzi YouTube: „documentary”, „tomb”,
  „tomb booby traps”, „mercury”. Pierwsze miejsca zajmują duże kanały (National Geographic, Biographics,
  Xiran Jay Zhao, Odyssey, filmy po 0,3–4,5 mln wyświetleń), więc nowy kanał nie wygra samą frazą. Wyróżnia go
  forma i miniaturka.
- **Słabość:** ludzie, którzy szukają „paper theatre”, szukają majsterkowania (zestawy z Ghibli, Totoro), nie
  historii. Ta część tytułu nie przyprowadzi widzów z wyszukiwarki. Jej rola to przekonać widza, który zobaczy nasz
  film obok innych o cesarzu.
- **Odpadły też:**
  - „He United China, Then Tried to Cheat Death”: „He Conquered All of China. Then He Tried to Cheat Death.”
    wrzucił inny kanał 10 dni temu;
  - „How One King Swallowed Six Kingdoms in Nine Years”: „How Qin Took Six States in Nine Years — and Lost It All
    in Fifteen” jest sprzed 6 dni;
  - „Qin Shi Huang: …”: podpowiedzi pod tym imieniem to głównie anime „Record of Ragnarok” („qin shi huang vs
    hades”), czyli inna publiczność.
- **Tytuły z grobowcem i rybami** obiecują fragment, który w filmie trwa kilka sekund. Lepiej nadają się na Shorty.
- **Na przyszłość:** „X, Told in Paper Theatre” może stać się nazwą serii. Każdy następny film z tym dopiskiem
  wzmacnia rozpoznawalność kanału.

## Tagi

Tagi ogólne (historia, papierowy teatr) wstawiają się same z domyślnych ustawień przesyłania (sekcja „Kanał”, punkt 6).
Przy wgrywaniu dopisz tylko tagi tego filmu:

```
Qin Shi Huang, First Emperor of China, Terracotta Army, Qin dynasty, ancient China, Chinese history, Warring States, Jing Ke, Lü Buwei, Li Si, Great Wall of China, Xu Fu, immortality elixir
```

Razem z domyślnymi to ok. 340 znaków; YouTube pozwala na 500. Tagi mają małą wagę: pomagają głównie przy
literówkach w nazwach (Qin Shi Huang, Lü Buwei). Hasztagi są na końcu opisu (`#QinShiHuang #AncientChina #History`).
Pierwsze trzy YouTube pokazuje nad tytułem.

## Przypięty komentarz

Dopisz go zaraz po publikacji i przypnij. Jest w nim świeża wiadomość, której nie ma w filmie, i pytanie,
które zachęca do komentarzy:

```
New this October: fingerprints left in the clay suggest that women and teenagers helped make the Terracotta Army, not only adult men (Journal of Cultural Heritage, 2026).

So: would you open the First Emperor's tomb, or leave it sealed forever?
```

## Ustawienia w YouTube Studio

1. **Szczegóły:** tytuł, opis z `opis_en.txt`, miniaturka, playlista „Ancient Asia” (utwórz ją; wejdzie tam też film o Japonii).
2. **Odbiorcy:** „Nie, to nie jest film dla dzieci”. Papierowe lalki mogą wyglądać dziecięco, ale w filmie są
   egzekucje, trucizna i zamach. Bez ograniczenia wiekowego.
3. **Pokaż więcej:**
   - Płatna promocja: nie.
   - **Użycie AI / treści zmienione lub syntetyczne: NIE.** Oficjalna strona YouTube wymienia wprost
     „Cloning one's own voice to create voice overs or dubs” wśród rzeczy, których nie trzeba oznaczać.
     Animacja, która nie udaje rzeczywistości, też nie wymaga oznaczenia. Muzyka nie jest z generatora AI, tylko
     z syntezy w kodzie, i nie jest głównym tematem filmu. To, że lektor jest klonem Twojego głosu, i tak
     piszemy w opisie (`docs/LEGAL.md`). Jeśli mimo to wolisz zaznaczyć „Tak”: YouTube pisze, że samo oznaczenie
     nie ogranicza zasięgu ani zarabiania.
   - Rozdziały automatyczne: wyłącz (rozdziały są w opisie).
   - Tagi: z sekcji wyżej.
   - Język filmu: angielski. Certyfikat napisów: „Te treści nigdy nie były emitowane w telewizji w USA”.
   - Licencja: standardowa licencja YouTube; umieszczanie na stronach: tak; powiadom subskrybentów: tak.
   - Kategoria: **Edukacja**.
   - Komentarze: włączone, moderacja podstawowa.
4. **Elementy filmu:**
   - **Napisy:** wgraj `napisy_en.srt` jako napisy angielskie. Napisy są też wypalone w obrazie, więc przy
     włączonym CC widz zobaczy je podwójnie. Plik i tak się opłaca: nazwy (Lü Buwei, Jing Ke) są poprawne,
     a automatyczne tłumaczenie napisów na inne języki bierze się z dobrego tekstu, nie z błędów rozpoznawania mowy.
   - **Ekran końcowy:** ostatnie ujęcie to podziękowanie (11:11–11:18). Ustaw ekran końcowy od 11:12: przycisk
     subskrypcji i „Najlepszy dla widza” film. Elementy połóż tak, żeby nie zasłaniały tabliczki „THANK YOU”.
   - Karty: niepotrzebne.
5. **Kontrole:** prawa autorskie. Muzyka i efekty są własne (synteza w kodzie), więc zgłoszeń nie powinno być.
6. **Widoczność:** najpierw **Niepubliczny**. Obejrzyj na YouTube, czy jest już 1440p, czy działają rozdziały
   i napisy. Potem **Zaplanuj**.
7. **Kiedy:** pierwszy film nie ma jeszcze danych o widzach. Na angielską publiczność dobra jest amerykańska
   wczesna popołudniowa pora, np. czwartek albo piątek o 20:00 czasu polskiego (14:00 w Nowym Jorku). Po kilku
   filmach patrz w Analytics → Odbiorcy → „Kiedy Twoi widzowie są na YouTube”.

## Reklama i promocja

1. **Nie płać od razu.** Przez pierwsze 3–7 dni zobacz, jak film radzi sobie sam: CTR miniaturki (4–6% to dobry
   wynik w większości nisz) i wykres utrzymania widzów. Promowanie filmu, który sam się nie broni, to
   hazard; promowanie filmu, który już łapie widzów, to inwestycja.
2. **Jeśli wyniki są dobre:** YouTube Studio → Promocje. Cel „Wyświetlenia filmu” albo „Subskrybenci”,
   budżet na próbę 20–50 USD na 7 dni. Kraje: USA, Wielka Brytania, Kanada, Australia; zainteresowania: historia,
   filmy dokumentalne. Wyświetlenie z reklamy kosztuje szacunkowo 0,01–0,05 USD. Wyświetlenia i subskrypcje
   z reklamy **nie liczą się** do progu programu partnerskiego (1000 subskrybentów, 4000 godzin).
3. **Za darmo, w odpowiednim momencie:**
   - 11.12.2026 w Canberze rusza wystawa „Terracotta Warriors: Immortality & Empire” (potem Brisbane). To okazja
     do wpisu w społeczności kanału i do udostępnienia filmu australijskiej publiczności.
   - Fora historyczne (np. r/ChineseHistory, r/AncientCivilizations) i papieroplastyka (papierowy teatr to
     wyróżnik kanału). Przed wpisem przeczytaj zasady autopromocji każdego forum.
4. **Zarabianie a AI:** od lipca 2025 YouTube nie płaci za „treści nieautentyczne”, czyli masowe, szablonowe filmy
   bez pracy człowieka. Własny scenariusz, własny głos (także sklonowany) i ręcznie prowadzona animacja są
   w porządku. Opis „How this video was made” to pokazuje.

## Shorty (na później)

Shorty muszą być pionowe (9:16, do 3 minut). Teatr rysowany kodem można wyrenderować w pionie, ale to osobna
praca. Fragmenty, które same w sobie są historią:

| Fragment | Czas w filmie | Haczyk |
|---|---|---|
| Zamach Jing Ke: sztylet w mapie, ucieczka wokół kolumny, lekarz rzuca torbą | 3:04–4:03 | „His sword was too long to draw” |
| Ukryta śmierć: wóz z solonymi rybami, sfałszowany list | 9:33–10:05 | „They hid the Emperor's death with rotting fish” |
| Skąd nazwa „China” + armia odkryta przy kopaniu studni | 10:41–11:11 | „Farmers digging a well found an army” |

## Skąd te wskazówki (sieć, 17.11.2026)

Większość to blogi narzędzi i agencji, nie YouTube. Liczby (CTR, ceny reklam) traktuj jako przybliżone.
Strona YouTube o oznaczaniu AI jest oficjalna.

- YouTube Help — [Disclosing use of GenAI content](https://support.google.com/youtube/answer/14328491)
- Test i porównanie tytułów i miniaturek: [vidIQ](https://vidiq.com/blog/post/youtube-launches-new-thumbnail-testing-tool), [thumbnailtest.com](https://thumbnailtest.com/guides/types-of-youtube-testing/), [creatorhandbook.net](https://www.creatorhandbook.net/youtube-expands-a-b-testing-for-titles-and-thumbnails/)
- Zadowolenie widza ponad sam klik: [vidIQ — algorytm 2026](https://vidiq.com/blog/post/youtube-algorithm/), [AIR — zmiany 2026](https://air.io/en/trending/youtube-algorithm-in-2026-month-by-month-changes-that-affect-your-views), [creatorsignal](https://creatorsignal-site.pages.dev/blog/youtube-satisfaction-algorithm-2026/)
- Miniaturki i tytuły 2026: [Longwave](https://www.longwave.media/blog/youtube-thumbnail-best-practices-2026), [miraflow](https://miraflow.ai/blog/youtube-thumbnail-trends-2026)
- Treści nieautentyczne i AI: [lenspov](https://lenspov.com/articles/youtube-ai-content-demonetization-2026), [vidpal](https://www.vidpal.ai/blog/youtube-ai-content-monetization-policy-2026)
- Płatna promocja: [Google — Promote playbook](https://services.google.com/fh/files/misc/youtube_promote_creator_playbook_in.pdf), [AIR — kiedy reklama się opłaca](https://air.io/en/audience-growth/paid-youtube-ads-for-creators-when-promotion-makes-sense-and-when-it-doesnt)
- Terakotowa armia, październik 2026: [Archaeology Magazine](https://archaeology.org/news/2026/10/23/who-crafted-chinas-terracotta-army/), [phys.org](https://phys.org/news/2026-10-china-terracotta-army-fingerprints-reveal.html); wystawa w Australii: [Time Out](https://www.timeout.com/australia/news/australia-is-scoring-a-brand-new-terracotta-warriors-exhibition-with-more-than-100-rare-artefacts-111326)
