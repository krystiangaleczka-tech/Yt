# Karta filmu: jak powstała idea „Gwiezdnych wojen”

Paper Theatre · lektor EN · 16:9 · 8:56 po nowym otwarciu, dwóch prośbach o subskrypcję i finałowym pojedynku (25.12.2026) (cel 8:20–8:30) · gałąź `claude/gifted-mendel-40xcpc` · Studio: projekt „Star Wars: Where the Idea
Came From” (tytuł roboczy; zakłada go `python3 docs/filmy/gwiezdne-wojny/studio_projekt.py`, w chmurze i na komputerze reżysera) ·
silnik: teatr papierowy z podglądem na żywo, wzór `output/pracownia`

## Etapy

- [x] 1. Pomysł i badanie, oryginalność (1a) — decyzja reżysera (22.12.2026): „Robimy film paper theatre jak powstała idea gwiezdnych
  wojen i np. Porusz też m.in. wątek dlaczego wyszły 4-5-6, a potem 1-2-3”, potem „Odpal docos i lecisz”
- [x] 2. Szkice A/B/C — wybór reżysera (22.12.2026): „Bierzemy szkic A jako bazę, ale przerób go na hybrydę z faktami o numeracji ze szkicu B
  (bez wymyślonej archiwistki)” → szkic D
- [x] 2a. Szkic D — zatwierdzony (22.12.2026): „zatwierdzaj szkic D v2 i puszczaj agenta w plan pierwszych 3 minut oraz scenografię” ([KONSPEKT.md](KONSPEKT.md))
- [x] 3–4. [Pierwsze 3 minuty](PLAN_3_MINUTY.md) i [plan scenografii](PLAN_MIEJSC.md) — zatwierdzone (22.12.2026): „Zatwierdzam plan pierwszych 3 minut i scenografię.
  Przechodź do rozpiski całego filmu, księgi świata z kontrolą ciągłości i rysowania prologu”, z pięcioma korektami (niżej)
- [ ] 5. [Rozpiska całego filmu](ROZPISKA.md) i księga świata — gotowe, kontrole 0 błędów · rysunek całego filmu na polecenie reżysera („Rysuj cały film”, 22.12.2026): **narysowane wszystkie ujęcia 1–83 (cały film)**, kontrole całości 0 błędów; [odstępstwa od rozpiski](ODSTEPSTWA.md); czeka na ocenę reżysera
- [ ] 6. Lektor i dźwięk — **nagrane 25.12.2026, czeka na odsłuch reżysera**. Film ma 8:56 (cel był 8:20–8:30, próg 8:00; ponad cel wychodzą dwie prośby o subskrypcję i pojedynek, o który prosił reżyser), lektor jest 16,7 dB nad muzyką i efektami.
  Lektor: Chatterbox, `lektor_mac.py`, spokojniejsze czytanie (cfg 0,22), obróbka 0,97. Muzyka: 27 bloków z motywem „numer” (`dzwiek_baza.py`).
  Efekty: lista zdarzeń ([DZWIEK.md](DZWIEK.md)) i pliki z lokalnej paczki, licencje w [LICENCJE_DZWIEKU.md](LICENCJE_DZWIEKU.md).
  Akcja 12 ujęć dopasowana do prawdziwego głosu. Do odsłuchu: „Alan Ladd Junior”, „past” w `d_notatki` i `czekanie_dzieci`.
  **Po recenzji z 25.12.2026 („popraw to”)**: tytuł na drzwiach zamiast roboczej tabliczki, kurtyna 1, skreślone AGE 60, dwie kartki u agenta, nowa gra w szpitalu, karty THREE i FOUR;
  14 kwestii nagranych od nowa (dziesięć bez „But” na początku, dwie bez „Uh”/„Um”, nazwisko Iger). Co i dlaczego: [dziennik poprawek](../../podrecznik/13_DZIENNIK_POPRAWEK.md)
- [ ] 7. Kontrole
- [ ] 8. Tury markerów, render (reżyser), zestaw publikacji
- [ ] 9. Prognoza w ciemno
- [ ] 10. Wyniki

## Wytyczne reżysera do szkicu D (22.12.2026)

1. Haczyk 0:00–0:30 od razu od maszynopisu z 1975 r. z „Episode One” i zapowiedzią „Episode Two”. Teza: „wielka saga była improwizacją, film prawie
   nie powstał, a przesunięte numery to na to dowód”.
2. Środek z bazy A: odmowy, cięcie kosztów, jeden–dwa detale „ze złomu” z C, strach Foxa i film bez numeru w 1977 r.
3. Finał z faktami B: 1978 (ojciec, z II na V; uczciwie, że związek to wniosek z dat), 1981, przerwa 1983–1999, spór Lucas–Kurtz, konspekt
   „Episode Six”.
4. Długość 7:30–8:00. Bez postaci, statków i logo z filmu; obraz z przekreślanych okładek, pieczątek REJECTED, kalendarzy i maszynopisów.
   Znaczniki rzeczy do weryfikacji przed lektorem zostają.
5. Nowy wątek: „dlaczego mimo iż Lucas nie chciał części po 3 części, jednak wypuścili 7,8,9 i dlaczego sprzedali prawa dla Disney o dlaczego
   powstały te wszystkie serialiki”.

**Druga tura (22.12.2026), ma pierwszeństwo przed punktami 4 i 5:**

- Tytuł: „bierzemy 1 („Star Wars Was Never Planned. The Numbers Prove It.”); tytuł 3 zapisz w karcie do testu A/B”.
- „Wytnij wątek seriali (50 skryptów, ściany LED, Disney+) oraz słabą kwestię z 7:23”.
- „Dobij długość do 8:10–8:15 (próg mid-rolli)”. Odzyskany czas na finał: sprzedaż Disneya, odrzucenie konspektów Lucasa (Iger) i jednym zdaniem
  kontra Kathleen Kennedy o „paru akapitach”.
- „Wyczyść i zweryfikuj wszystkie 12 flag ⚠”.
- „Do mojego ostatecznego zatwierdzenia nadal nic nie rysuj ani nie nagrywaj.”

**Przy zatwierdzeniu (22.12.2026):**

- „W planie ujęć wymuś wyraźne pauzy „oddechowe” (1–2 s na zrywanie naklejek i rekwizyty), żeby docelowe audio dobiło bezpiecznie do 8:20–8:30”.
- „Finalną koncepcję miniatury i tytułu A/B klepnij dopiero jutro (23.12), jak odnowią się kredyty.”

**Przy planie 3 minut i scenografii (22.12.2026):**

1. Kurtyny z samą naklejką, bez pytania. Trzy podejścia tylko dla scenerii z co najmniej trzema wizytami.
2. „Nie przyspieszamy lektora w obróbce (zostawiamy 1.00) i robimy test 5 próbnych kwestii przed nagraniem całości. Zablokuj ratowanie czasu „zaworami” do średniej
   1,1 s ciszy — wolę skorygować tempo głosu niż rozwlec film pauzami”.
3. Ujęcie 6: tytuł jest placeholderem do 23.12.2026 (po vidIQ o 13:40), sekunda oddechu wycięta, „żeby uniknąć podwójnej ciszy zaraz po ujęciu 5 na progu 0:30”.
4. „Powtarzalne lokacje (np. dom pisarki + pusty, 3 wersje rancza) łącz jako warianty w jednym pliku zamiast osobnych dekoracji”.
5. „Przy ujęciach 21 (gołąb w cylindrze) i 27 (chmura z walizką) lekko uziemij gag, żeby nie odstawały kreskówkowością od reszty filmu”.

## 1. Pomysł i badanie

Odpowiedź na pytanie reżysera w jednym zdaniu: 4-5-6 wyszły przed 1-2-3, bo **1-2-3 jeszcze nie istniały**. Numery przyszły później,
a potem przez 16 lat brakowało czasu i techniki, żeby je zrobić.

Co badanie zmieniło w tym, co „każdy wie” (pełna lista ze źródłami: [FAKTY.md](FAKTY.md)):

| Popularna wersja | Co mówią źródła | Co z tym robimy |
|---|---|---|
| Lucas od początku miał dziewięć części i zaczął od czwartej | Szkic z 1975 r. ma tytuł „Episode One” i zapowiada „Episode II”. Jest też niedatowany konspekt, w którym ten sam film to „Episode Six” | główny dowód; konspekt pada w filmie wprost (`b_szesc`, w D `d_szostka`) |
| W 1977 r. film nazywał się „Episode IV” | Nie miał numeru; napis dodano w kwietniu 1981 r. | hak szkicu B |
| Numer IV wziął się z wielkiego planu | Producent Gary Kurtz: bawili się pomysłem „Episode III, IV, or V”, bo do seriali o Flashu Gordonie wchodziło się w połowie. Fox się nie zgodził | podejrzany nr 2 |
| Scenariusz był za długi, więc Lucas pociął go na części | Tak mówi Lucas. Kurtz: „That's not true”. Szkice to trzy różne historie | lektor podaje obie strony i mówi, kto tak twierdzi |
| Vader od początku był ojcem | W szkicu Leigh Brackett (luty 1978) ojciec jest duchem, a Vader kimś innym. Ojcem zostaje w szkicu z kwietnia 1978 r.; potwierdza to pracownik Lucasfilmu | główny zwrot filmu |
| (nowe) Kiedy pojawiły się puste miejsca I, II, III | Z kwietnia 1978 r. są dwie strony tytułowe dalszego ciągu: na jednej „Episode II”, na drugiej „Episode V” | najmocniejszy dowód filmu (`b_dwojka`, `numer_piec`, w D `d_skok`) |
| (nowe) Dlaczego 16 lat przerwy | Lucas: dzieci i technika („I had cities, but I couldn't build models that big”) | akt 5 szkicu B |
| (nowe) Mace Windu z 1999 r. | „Mace Windy” to nazwisko z dwóch odręcznych stron z 1973 r. | klamra szkicu B, w D nie ma |
| Lucas nie chciał 7-8-9, a Disney zrobił je wbrew niemu | Do ok. 2008 r. nie chciał. W 2012 r. sam zaczął trylogię, potem wolał wychowywać córkę i sprzedał firmę. Disney kupił konspekty, ale opowiedział inną historię (wersja Igera) | akty 6 i 7 szkicu D |
| Seriale to pomysł Disneya | Lucas szykował własny serial od 2005 r. (co najmniej 50 scenariuszy), ale był za drogi. Potem przyszła ściana ekranów i nowy serwis do zapełnienia | wycięte z filmu przez reżysera; fakty czekają na Shortsa ([FAKTY.md](FAKTY.md)) |

**Popyt: zmierzony w vidIQ 23.12.2026** (30 kredytów, zostało 120). Mnożnik = wyświetlenia filmu do normy jego kanału; przy małym kanale łatwo o wysoki.

- **Z wyszukiwarki ten film nie pożyje.** „Why star wars started with episode 4” ma poniżej 750 wyszukań miesięcznie. Dla skali: „george lucas” ok. 240 tys.,
  „star wars lore” ok. 125 tys. Widzów da strona główna i polecane, więc liczą się tytuł i miniatura, a nie słowa kluczowe.
- **Najmocniejszy jest kąt „nikt w to nie wierzył”** (tytuł 3): [How George Lucas Outsmarted Every Studio In Hollywood](https://www.youtube.com/watch?v=PVPuYeU8a9g)
  358 tys., 12× · [STAR WARS was expected to fail miserably](https://www.youtube.com/watch?v=pqlu9g7ZzUg) 79 tys., 13× ·
  [NOBODY in Hollywood wanted to make RAIDERS…](https://www.youtube.com/watch?v=0tswcntwTgc) 94 tys., 4×.
- **Kąt „plan i numery”** (tytuł 1) ma słabsze przykłady: [George Lucas' Original 12-Part Star Wars Plan](https://www.youtube.com/watch?v=RcyW0YLDxYU) 127 tys., ale tylko 1,3× ·
  [Episode VII: The George Lucas Version…](https://www.youtube.com/watch?v=Le4SeOGs45M) 60 tys., 3×.
- Jeden konkretny szczegół też się wybija: [The 30-Second Scene That Saved Star Wars](https://www.youtube.com/watch?v=nqXeLDrVvjE) 438 tys., 10×.
- O samym numerze są już filmy, np. [Why Did George Lucas Start with Episode 4? (He Didn't)](https://www.youtube.com/watch?v=ZXOXY-TyvEo). Nie bierzemy tytułu
  „Why Star Wars starts at four”, a wygrywamy dowodami i formą.
- **Okazja z datą:** 19.02.2027 wraca do kin odnowiona wersja z 1977 r.
  ([StarWars.com](https://www.starwars.com/news/star-wars-50th-anniversary-theatrical-release)), a w maju mija 50 lat od premiery. Film warto wydać
  przed 19 lutego. Szkic D o wznowieniu nie mówi, więc po tej dacie nic nie trzeba w nim zmieniać.

| Kąt | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu | Scena akcji na start |
|---|---|---|---|---|---|
| **D · Star Wars Was Never Planned** (hybryda reżysera) | Był w ogóle jakiś plan? | Lucas i jedna okładka, na której zmienia się numer | ostatnią odmowę dostaje sam autor | że numery przesuwały się razem z planem, dlaczego Lucas sprzedał firmę i skąd 7-8-9 | maszyna wybija EPISODE ONE, a dłoń zrywa ONE i nakleja FOUR |
| B · Star Wars Was Episode One. Then It Wasn't. | Jak jeden film przeszedł od „One” przez nic do „Four”? | cyfra i archiwistka, która ją goni | winny jest ojciec: przeszłość złoczyńcy potrzebowała miejsca z przodu | że początek powstał na końcu | na widownię spada ogromna papierowa IV |
| A · Everyone Said No to Star Wars | Każda odmowa zmieniła ten film | George Lucas | gdy nikt już nie odmawia, robi się trudniej | skąd różnica między 4-5-6 a 1-2-3 | bramy wytwórni zatrzaskują się falą |
| C · Star Wars Is Made of Junk | Proces o kradzież całej galaktyki | rzeczy: lampa, złom, psia obroża, numer | winny pożyczek, ale nikt nie umie wyjąć swojego kawałka | z czego to naprawdę zrobiono | na stół dowodowy spada lampa błyskowa |

- **Idea filmu**, w każdym szkicu inna i zawsze pierwsze zdanie prologu:
  - **D (obowiązuje)**: *Wielkich sag nikt nie planuje, tylko się je improwizuje, a ta ma na to dowód w swoich numerach.* „Great sagas aren't planned.
    They're improvised, and this one has the numbers to prove it.” Próby: `fox_stop`, `szpital`, `lucas_wersja`, `uczciwie`. Dowód: `d_plan`.
  - B: *Początek wielkiej historii to ostatnia rzecz, jaką znajduje jej autor.* „The beginning of a great story is the last thing its author finds.”
  - A: *Nowego świata nie rodzi natchnienie, tylko odmowa.*
  - C: *Nic nowego nie powstaje z niczego, powstaje ze skrawków, których nikt nie pomyślał połączyć.*
- Z ideą B da się nie zgodzić: Lucas mówi, że początek miał od dawna. Film podaje jego wersję, jego notatki i konspekt z „Episode Six”.
- Próby idei (B): `b_dwa` (numery idą zwyczajnie do przodu), `uczciwie` (są jednak notatki o przeszłości), `brackett_smierc` (dalszy ciąg może nie
  powstać), `czekanie` (Lucas odkłada początek na 16 lat). Dowód: `b_koniec`.

## 1a. Oryginalność

| Film | Kąt jednym zdaniem | Wiodący silnik humoru | Środek dramaturgii | Typ tytułu | Kompozycja miniatury |
|---|---|---|---|---|---|
| Who Fought Russia? (28.11) | popkultura kontra historia | legenda kontra rzeczywistość | tajemnica „kto?” | pytanie | postać po lewej, scena po prawej |
| Before Santa, a Goat Knocked on Your Door (2–4.12) | tradycja kontra prawda | legenda i gagi fizyczne | geneza, przemiana | zdanie z akcji | rekwizyt i duża postać |
| Warren Buffett (7–8.12) | paradoks bohatera | jedna cecha: oszczędność | paradoks | kontrast liczby | mały dom wśród wieżowców |
| NVIDIA | ironia kosztownych błędów | przesada skali i teatr świadomy siebie | ironia losu i zegar | „How…” | dwa obrazy obok siebie |
| Nintendo (poprzedni) | człowiek z zaplecza kontra plan z góry | lektor mówi poważnie, obraz mu przeczy | plan kontra przypadek | „The … Who …” | jeden przedmiot przez cały kadr |
| **ten film, szkic D** | **plan, którego nie było: każda odmowa zmienia numer** | **urzędowa pieczątka i naklejki, które żyją własnym życiem** | **jeden rekwizyt, który puchnie z każdą zmianą planu; odwrócenie ról przy okienku** | **teza i dowód w dwóch zdaniach** | **okładka z przekreślonym ONE i naklejonym FOUR** |

- Test pięciu filmów dla D: kąt i tytuł są inne niż w NVIDII i Nintendo. Uwaga na dwa podobieństwa. NVIDIA też jest o kimś, komu ciągle się nie
  udaje, więc tutaj śmieszy pieczątka i okładka, a nie pech bohatera. Nintendo też mówi o planie, ale tam plan przegrywa z człowiekiem, a tu
  planu nie ma.
- Punkt widzenia (D): idziemy za Lucasem, a obrazem rządzi okładka. Stanowisko lektora: improwizacja nie jest zarzutem, tylko sposobem, w jaki to
  powstało.
- Jedna oś (D): „So how does One become Four, and was there ever a plan at all?” · numer na okładce pokazuje, gdzie jesteśmy · klamra: ta sama maszyna
  do pisania w pierwszej i ostatniej klatce, a „bezwartościowa” kartka z prawami z 1:17 wraca w 6:42 w umowie za cztery miliardy.
- Granica tonu, bez żartów i bez akcentów muzycznych: `szpital`, `brackett_smierc`, `lucas_sam`, w D także `d_zdrada`, w A `a_przysiega`.
- Palety: pomarańcz i turkus kina 1977, zielona lampa i mahoń archiwum, musztarda gabinetu Foxa, ochra Tunezji, złoto Kalifornii. Bez hanafudowego
  cynobru i warsztatowego bursztynu z Nintendo.
- **W kadrze nie ma wiernych postaci, statków, logo ani kroju tytułowego z filmu** (wytyczna reżysera z 22.12.2026). Wyjątek z 25.12.2026 („ZROB TO OTWARCIE”): pierwsze 14 sekund to teatr cieni z własnymi sylwetkami (peleryna ze szpiczastym kapturem, chłopiec) i świetlnymi mieczami, bez hełmu i muzyki z filmu. W D bohatera i złoczyńcę grają linijki
  spisu ról, modeli nie widać wcale, ekran kina świeci na twarze, litery na kartkach są zatarte. Nazwy mówi tylko lektor.

## 2. Fakty

Wszystkie twierdzenia lektora, źródła i status: [FAKTY.md](FAKTY.md) (77 faktów, 82 źródła, 43 przeczytane wprost). Skrypt `fakty.py` sprawdza, czy
każda kwestia ma fakt albo jest oznaczona jako komentarz.

- Rodzaje źródeł: książka o filmie (Chris Taylor, fragment w Salonie), relacje ludzi (Lucas i Kurtz), archiwum scenariuszy (Uniwersytet
  Illinois), skany stron tytułowych, magazyny i prasa. Wikipedia tylko jako mapa.
- Fakty spoza streszczeń: w haku teczka ze złotym tłoczeniem i „Episode One”, w puencie Mace Windy z dwóch odręcznych stron.
- **Szkic D: 0 znaczników ⚠.** Dwanaście flag z pierwszej wersji sprawdzonych 22.12.2026: pięć potwierdzonych bez zmian, cztery z poprawioną
  kwestią, trzy wycięte z wątkiem seriali (tabela w [KONSPEKT.md](KONSPEKT.md) i w FAKTY.md).

**Fakty niecodzienne** (Podręcznik → Oryginalność 3), siedmiu kandydatów, z tego hak i trzy zwroty:

| „Zaraz, a dlaczego?” | Źródło | Status | Czym to pokażę (rekwizyt, ruch) | Gdzie w filmie |
|---|---|---|---|---|
| Czwarta część nosiła na okładce „Episode One” | strona tytułowa z 28.01.1975 | potwierdzony skanem | dłoń zrywa ONE i krzywo nakleja FOUR | **hak**, 0:06–0:21 |
| Z jednego miesiąca są dwie strony tytułowe: „Episode II” i „Episode V” | skany u Terence'a Edena | potwierdzony skanem | dwie kartki pod tą samą pieczątką APRIL 1978 | **zwrot 1**, 4:21 |
| Lucas sam wykluczył 7-8-9, a potem sam je zaczął | Total Film 2008; Lucas w książce z 2020 r. i w 2026 r. | potwierdzony | własne okienko: pieczątka REJECTED, potem zdrapywanie jej nocą | **zwrot 2**, 5:49 i 6:21 |
| Disney kupił jego konspekty i ich nie użył | pamiętnik Boba Igera; Kathleen Kennedy | potwierdzony, zakres sporny | trzy koperty, ramka odwrócona do ściany, nitka na palcu | **zwrot 3**, 7:04–7:32 |
| „Bezwartościowe” prawa do dalszych ciągów były w umowie za cztery miliardy | Kurtz; ABC News | potwierdzony | ta sama kartka wypada z kapelusza i szkło pęka | klamra, 6:42 |
| Plan mówił o dwunastu filmach | „Time” 1978; Lucas 1980 | potwierdzony | kartki kalendarza lecą wstecz | jedno zdanie, 5:56 |
| Lucas miał 50 scenariuszy serialu, na który nie było go stać | Den of Geek; producent | potwierdzony | półka uginająca się od scenariuszy | **Shorts** |

- **Do potwierdzenia tylko w szkicach A–C:**
  - `lucas_znika`: maszynopis pomijał ojca. Znam to z Wikipedii za książką J. W. Rinzlera „The Making of The Empire Strikes Back”, s. 38–59.
  - `burza97`: że Lucas uznał burzę za dobry znak, pisze jedno słabsze źródło.
  - `a_kina` (tylko A): wiązanie filmu z „The Other Side of Midnight”.
- **Sporne, zawsze z podaniem, kto tak mówi:** wersja Lucasa o pociętym scenariuszu, sprzeciw Kurtza, konspekty 7-8-9 (Iger kontra Kathleen Kennedy), ostra reakcja De Palmy (sam De Palma jej zaprzecza).
- Wniosek, a nie fakt: że to przeszłość ojca wymusiła numery I–III. Tak pisze badacz Michael Kaminski, a daty się zgadzają, ale Lucas tego nie
  powiedział. W szkicu D lektor mówi to wprost (`d_wniosek`).
- Wypadło po sprawdzeniu: odmowa Disneya, „burza pół wieku” w Norwegii, dokładna liczba gotowych efektów, brzmienie fałszywej kwestii na planie.
- Inscenizacja wymyślona przez nas w D: okładka, która puchnie od naklejek, ożywione pieczątki, Lucas za własnym okienkiem, umowa pod serwetką, koło sterowe, kartka w kapeluszu, nitka na palcu. W B także archiwistka i cyfry jako postacie. Wspólne: tort z teczek, kosmos na obrusie, taczka
  z maszynopisem, dłoń na pustym koszu w gabinecie Foxa. Żadna postać nie dostaje zmyślonego cytatu.

## 3. Szkice i opakowanie

- Szkice: [porównanie](szkice/SZKICE.md) · **[D](szkice/d/SCENARIUSZ.md)** (8:11) · [B](szkice/b/SCENARIUSZ.md) (7:57) · [A](szkice/a/SCENARIUSZ.md) (7:37) · [C](szkice/c/SCENARIUSZ.md) (7:46)
- Wybór reżysera (22.12.2026): baza A, przerobiona na hybrydę → szkic D; tytuł 1 (22.12.2026); zatwierdzenie D: 22.12.2026
- Opakowanie. **Tytuł filmu wybrał reżyser: 1. Do testu A/B (Test & Compare) idzie z nim tytuł 3.** Tytuł 2 zostaje w zapasie.
- **Propozycja po vidIQ (23.12.2026), czeka na zatwierdzenie reżysera:** tytuł 1 zostaje tytułem filmu, tytuł 3 idzie z nim do testu A/B, każdy ze swoją miniaturą.
  - Ocena tytułów w vidIQ: tytuł 1 — 91/100, tytuł 3 — 89/100, czyli remis. To przewidywanie modelu, nie zmierzone kliknięcia.
  - Przykłady popytu przemawiają za kątem tytułu 3, ocena i wybór reżysera za tytułem 1. Dlatego test ma sens: sprawdza dwa różne powody kliknięcia.
  - Miniatury sąsiadów (9 obejrzanych) to kadry z filmu, zdjęcia Lucasa, hełmy, statki i duże napisy. Czerwonej okładki z numerem nie ma żadna z nich.
  - Szkice z rekwizytów filmu, bez kredytów: `output/gwiezdne-wojny/miniatura/szkic_para_1.jpg` i `szkic_para_3.jpg` (skrypt `miniatura.py`). Względem pierwszego pomysłu doszedł
    Lucas z miną, bo plan bez twarzy słabo się klika (Wytyczne 5.6). Wersja 4K powstanie po zatwierdzeniu.
  - Przy ok. 120 wyświetleniach miniatury na wariant test nie wskaże zwycięzcy; wtedy zostaje para 1.

- **Miniatury do wyboru (26.12.2026):** `output/gwiezdne-wojny/publikacja/miniatura_{1..5}_1440p.jpg`, skrypt `miniatura_sceny.py`, styl „karton w warstwach” z filmu o Nintendo.
  - 1 — STAR WARS (nad głową złoczyńcy) / WAS / NEVER PLANNED? na pierwszej klatce filmu: pojedynek cieni na tle księżyca (reżyser wskazał tę klatkę po dwóch odrzuconych wersjach z rysowanym złoczyńcą).
  - 2 — młody i stary Lucas walczą na ołówki nad lawą: 4 BEFORE 1?!
  - 3 — VADER / NOT THE FATHER?!: duch z tabliczką FATHER z teczki z 1978 r. (film: 0:09 i 4:17); 4 — STAR WARS / REJECTED!: Lucas płacze, wielki stempel (1:01);
    5 — $4 BILLION / PLAN: TRASHED!: trzy konspekty w koszu (6:55–7:54; „TRASHED” to skrót: Disney je kupił i nie użył).
  - **Trzy na innych pomysłach (26.12.2026, reżyser: „1 nową”, potem „jeszcze 2 inne”; skill antialgorithm):** osobne skrypty `miniatura_6.py`, `miniatura_7.py`, `miniatura_8.py`.
    6 — THIS IS / LUKE?!: jedna twarz rozdarta na pół, stary generał i młoda kobieta (1:28 i 1:48; fakt o szkicach potwierdzony);
    7 — STAR WARS / MASTER PLAN: z wielkiego pudła wylatuje tylko mól (5:19, Kurtz; puste pudło to żart sceny, Lucas miał ok. 15 stron notatek);
    8 — STAR WARS / FROZEN!: Lucas w bryle lodu z szalikiem (2:23, Fox wstrzymał projekt w październiku 1975 r.).
  - Okładka EPISODE ONE → FOUR odpadła (reżyser). W 2–5 nie ma cudzych postaci ani mieczy świetlnych; VADER jest tylko napisem. Werdykt reżysera: czeka.

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| **1 — tytuł filmu** | Star Wars Was Never Planned. The Numbers Prove It. | okładka scenariusza: EPISODE, ONE przekreślone czerwoną kredką, krzywo naklejone FOUR; obok młody Lucas z otwartymi ustami | pierwsza klatka i zrywanie numeru w 0:15 |
| 2 (zapas) | Star Wars Crossed Out Its Own Episode One | dłoń zrywa z okładki pasek z napisem ONE | pytanie z 0:21 |
| **3 — test A/B** | Everyone Said No to Star Wars. Then It Said No to Lucas. | okładka z nazwiskiem GEORGE LUCAS, na nim ogromny odcisk REJECTED, pod spodem dwie starsze odmowy; obok siwy Lucas | deszcz pieczątek w 0:15 |

## 4. Pierwsze 3 minuty

Pełny plan ujęć 1–32, z chwilami akcji na słowach lektora, kamerą, dźwiękiem i oddechami: **[PLAN_3_MINUTY.md](PLAN_3_MINUTY.md)**. Dane: `plan/pierwsze3.py` i `plan/oddechy.py`,
składa i sprawdza je `python3 docs/filmy/gwiezdne-wojny/plan/buduj.py`.

- Cały film z oddechami 8:23, ujęcia 1–32 kończą się w 3:07. Średnia przerwa głosu 0,74 s, 0 błędów i 0 uwag kontroli retencji.
- Pierwszy konflikt 0:15, 24 ujęcia z akcją przed 3:07, 19 miejsc.

## 5. Scenografia

Miejsca, palety, warianty i kolejność rysowania: **[PLAN_MIEJSC.md](PLAN_MIEJSC.md)**, paski kolorów: [PALETY.png](PALETY.png). Dane: `plan/miejsca.py`.

- 32 miejsca w 32 plikach, 7 plenerów (18 % czasu), co najmniej 8 miejsc na każde 2 minuty. Powtarzalne lokacje są wariantami w jednym pliku.
- Każda sceneria, do której film wraca trzy razy albo częściej, ma co najmniej trzy podejścia.
- Ujęcia, w których szkic mówi o samej dłoni, mają zapisanego właściciela dłoni w kadrze (Wytyczne 1.41).

## 6–8. Produkcja, kontrole, publikacja

- Długość: przed nagraniem całości zmierzyć pięć próbnych kwestii. Szkic liczy 2,64 słowa/s, a przy tempie nagrań „NVIDII” i „Pierwszego cesarza” wyszłoby 2,86 i sam szkic miałby 7:37.
  Film ma 8:20, gdy lektor czyta najwyżej 11,2 litery na sekundę, a powyżej 11,7 spada pod 8:00.
- **Próba tempa** na PC reżysera: `output/gwiezdne-wojny/pc/0_proba_tempa.bat`, obróbka 1.00. Czytanie A ma ustawienia „NVIDII”, B jest spokojniejsze
  (niższa ekspresja zwalnia głos bez rozciągania nagrania). Skrypt podaje długość filmu przy każdym.
- Zawory są zablokowane na średniej przerwie 0,75 s. Za krótki film ratuje tempo głosu, a obróbka nie schodzi poniżej 0,97, bo mocniej rozciągnięta mowa brzmi jak autotune.
- Montaż nie skraca oddechów z listy w [PLAN_3_MINUTY.md](PLAN_3_MINUTY.md).

## 9. Prognoza w ciemno

- […] przed publikacją

## 10. Wyniki

- […]
