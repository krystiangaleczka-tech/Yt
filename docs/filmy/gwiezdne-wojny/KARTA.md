# Karta filmu: jak powstała idea „Gwiezdnych wojen”

Paper Theatre · lektor EN · 16:9 · cel 8:10–8:15 · gałąź `claude/gifted-mendel-40xcpc` · Studio: projekt „Star Wars: Where the Idea
Came From” (tytuł roboczy; zakłada go `python3 docs/filmy/gwiezdne-wojny/studio_projekt.py`, w chmurze i na komputerze reżysera) ·
silnik: teatr papierowy z podglądem na żywo, wzór `output/pracownia`

## Etapy

- [x] 1. Pomysł i badanie, oryginalność (1a) — decyzja reżysera (22.12.2026): „Robimy film paper theatre jak powstała idea gwiezdnych
  wojen i np. Porusz też m.in. wątek dlaczego wyszły 4-5-6, a potem 1-2-3”, potem „Odpal docos i lecisz”
- [x] 2. Szkice A/B/C — wybór reżysera (22.12.2026): „Bierzemy szkic A jako bazę, ale przerób go na hybrydę z faktami o numeracji ze szkicu B
  (bez wymyślonej archiwistki)” → szkic D
- [ ] 2a. Szkic D — poprawiony po drugiej turze uwag, tytuł wybrany, **czeka na ostateczne zatwierdzenie** ([KONSPEKT.md](KONSPEKT.md))
- [ ] 3–4. Pierwsze 3 minuty i plan scenografii (wstępnie niżej, dla szkicu D)
- [ ] 5. Rozpiska, księga, ciągłość, rysunek po aktach
- [ ] 6. Lektor i dźwięk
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

**Popyt: niesprawdzony liczbami.** vidIQ ma 0 kredytów (odnowienie 23.12.2026), a TubeAlfred wymaga logowania. Wiem tylko tyle:

- O samym numerze są już filmy, np. [Why Did George Lucas Start with Episode 4? (He Didn't)](https://www.youtube.com/watch?v=ZXOXY-TyvEo)
  i [Why George Lucas Really Began Star Wars With Episode 4](https://www.youtube.com/watch?v=BL_i7OitCow). Ich wyświetleń nie znam. Wniosek:
  nie bierzemy tytułu „Why Star Wars starts at four”, a wygrywamy dowodami i formą.
- **Okazja z datą:** 19.02.2027 wraca do kin odnowiona wersja z 1977 r.
  ([StarWars.com](https://www.starwars.com/news/star-wars-50th-anniversary-theatrical-release)), a w maju mija 50 lat od premiery. Film warto wydać
  przed 19 lutego. Szkic D o wznowieniu nie mówi, więc po tej dacie nic nie trzeba w nim zmieniać.
- Do zrobienia po odnowieniu kredytów: jedno wyszukiwanie filmów, które wybiły się ponad normę kanału.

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
- **W kadrze nie ma postaci, statków, logo ani kroju tytułowego z filmu** (wytyczna reżysera z 22.12.2026). W D bohatera i złoczyńcę grają linijki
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
- Wybór reżysera (22.12.2026): baza A, przerobiona na hybrydę → szkic D; tytuł 1 (22.12.2026); zatwierdzenie D: […]
- Opakowanie. **Tytuł filmu wybrał reżyser: 1. Do testu A/B (Test & Compare) idzie z nim tytuł 3.** Tytuł 2 zostaje w zapasie.

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| **1 — tytuł filmu** | Star Wars Was Never Planned. The Numbers Prove It. | okładka scenariusza, ONE przekreślone, krzywo naklejone FOUR | pierwsza klatka i zrywanie numeru w 0:15 |
| 2 (zapas) | Star Wars Crossed Out Its Own Episode One | dłoń zrywa z okładki pasek z napisem ONE | pytanie z 0:21 |
| **3 — test A/B** | Everyone Said No to Star Wars. Then It Said No to Lucas. | okładka cała w pieczątkach REJECTED, ostatnia przykrywa nazwisko autora | deszcz pieczątek w 0:15 |

## 4. Pierwsze 3 minuty (szkic D)

| Czas | Co się dzieje na scenie | Konflikt? | Kwestia EN |
|---|---|---|---|
| 0:00–0:06 | maszyna wybija EPISODE ONE; bez zapowiedzi ze skrótów (wytyczna reżysera) | nie | idea filmu |
| 0:06–0:28 | teczka z 1975 r., zapowiedź Episode Two, zrywanie ONE, deszcz pieczątek REJECTED, pytanie | tak, od 0:15 | But today that same movie is Episode Four, and it almost never got made. |
| 0:28–0:33 | karta tytułowa spada z drzwi | tak | It starts with a refusal that had nothing to do with Star Wars. |
| 0:33–1:23 | Flash Gordon, drzwi, obrus z kosmosem, agent, Kurosawa, bramy wytwórni, Fox | tak | But the people who owned the rights sent him away with nothing. |
| 1:23–2:27 | spis ról z trzema bohaterami, zamknięty dział efektów, bryła lodu, lampa błyskowa, złom | tak | Those aren't slices of one master plan; they're three different stories. |
| 2:27–3:02 | deszcz w Tunezji, hala, rachunek, szpital, montaż do kosza | tak | The next day, Lucas was in the hospital with chest pains. |

## 5. Scenografia

Powtarzające się miejsca i ich podejścia (pełna lista z paletami: `MIEJSCA` w `szkice/pula.py`):

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| Maszynopis (D) | biurko z maszyną, 1975 | okładka i spis ról na całą scenę | magazyn scenariuszy |
| Odmowy (D) | aleja bram z pieczątkami, 1973 | okienka podawcze, Lucas za szybą, 2008 | puste okienko, Lucas przed szybą, 2013 |
| Kalifornia (D) | ranczo w latach 80. | ta sama huśtawka, 2011–2012 | to samo wzgórze dzisiaj |
| Kontrakt i narada (D) | szklany stół nad miastem, 2012 | pusta restauracja o świcie, 2011 | stół na ranczu pod jedną lampą |
| Kino | ulica z kolejką, 1977 | ciemna sala, 1980 i 1981 | hol i namioty, 1998–1999 |
| Archiwum | stół z teczkami | ściana z korkiem | regały i drabina |
| Drzwi | biuro właściciela praw | aleja wytwórni | gabinet Foxa |
| Pokój do pisania | zima 1973 | deszcz, 1978 | jesień 1994 |
| Burze | Tunezja 1976 | Norwegia 1979 (tylko A) | Tunezja 1997 |

- Szkic D: co najmniej 9 dekoracji na każde 2 minuty (minimum to 4) · plenery 18 %.

## 6–8. Produkcja, kontrole, publikacja

- […] po zatwierdzeniu szkicu D

## 9. Prognoza w ciemno

- […] przed publikacją

## 10. Wyniki

- […]
