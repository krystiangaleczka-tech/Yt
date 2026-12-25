# Karta filmu: In Germany, Kevin Is an Insult. In Poland, He's Christmas. (tytuł roboczy)

Paper Theatre · lektor EN · 16:9 · cel 7:30–8:30 · gałąź `claude/admiring-feynman-z4t7kh` · Studio: projekt zakłada
`python3 docs/filmy/kevin/studio_projekt.py` (sprawdzone 25.12.2026 w chmurze na próbnych danych; na komputerze reżysera trzeba go
uruchomić raz) · silnik: teatr papierowy z podglądem na żywo

## Etapy

- [x] 1. Pomysł i badanie, oryginalność (1a) — „Robimy film o fenomenie Kevin sam w domu” i kąt reżysera: „Robimy jak w różnych krajach
  jest fenomen kevina” (25.12.2026)
- [ ] 2. Szkice A/B/C — gotowe, **czekają na wybór reżysera**
- [ ] 3–4. Pierwsze 3 minuty i plan scenografii (wstępnie niżej, dla szkicu B)
- [ ] 5. Rozpiska, księga, ciągłość, rysunek po aktach
- [ ] 6. Lektor i dźwięk
- [ ] 7. Kontrole
- [ ] 8. Tury markerów, render (reżyser), zestaw publikacji
- [ ] 9. Prognoza w ciemno
- [ ] 10. Wyniki

## 1. Pomysł i badanie

Co badanie zmieniło (pełna lista ze źródłami: [FAKTY.md](FAKTY.md)):

| Zakładaliśmy | Co mówią źródła | Co z tym robimy |
|---|---|---|
| Polska kocha Kevina, Niemcy się go wstydzą | Film tak, ale imię Kevin (z Kewinem) nosi w Polsce tylko ok. 9 tys. osób i ma opinię kiczu | mówimy to wprost: `pl_imie` |
| Polska ma rekord oglądalności | Polski rekord to 8,9 mln (2000), a pierwsza emisja we Włoszech miała 13,6 mln (1993) | nigdzie nie mówimy „rekord świata”; Włochy dostają swoje ujęcie |
| Modę na imię zrobił film | We Francji Kevin był numerem 1 już w 1989 r., przed filmem (dane INSEE); w Niemczech pomógł też Costner | `fr_tonie` i `de_costner` |
| Niemieccy nauczyciele gorzej oceniają Kevinów | Tak, ale różnica to ok. ćwierć stopnia | liczba pada w filmie |
| Kevin był w Polsacie „zawsze” | Od 29.12.2000, czyli w chwili buntu od dziesięciu lat | to najlepszy żart aktu o Polsce: `pl_zawsze` |
| (nowe) Ukraina | Muzyka filmu zawiera ukraiński „Szczedryk”; kompozytora zastrzelił w 1921 r. agent Czeka, którego przyjęto na noc | finał we wszystkich szkicach, a w C także otwarcie |
| (nowe) Zełenski | W 2013 r. wyprodukował ukraińską przeróbkę i zagrał włamywacza | `ua_parodia`, `ua_komik` |

**Popyt** (wyniki wyszukiwarki YouTube, 25.12.2026; wielkości kanałów nie udało się odczytać, więc nie wiadomo, kto wybił się ponad normę):

| Film | Wyświetlenia | Co z tego wynika |
|---|---|---|
| Name Explain: Why Does Germany Hate The Name Kevin? | 77,6 tys. | wątek imienia ma widza po angielsku |
| FRANCE 24: Name shame in France: The curious case of Kevin | 26,8 tys. | to samo, wersja francuska |
| Florida Man in Poland: Poland's Home Alone Christmas Obsession | 14,1 tys. w 5 dni | wątek polski też |
| 8 nowych filmów „jak Kevina prawie skasowano” | 7 z nich do 206, najlepszy 4,6 tys. | kulisy produkcji są przesycone, u nas mają 20 sekund |

Wśród znalezionych filmów żaden nie łączy krajów w jedną historię. To mała próbka z wyszukiwarki, nie dowód popytu.

| Szkic | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu | Scena akcji na start |
|---|---|---|---|---|---|
| A · The Tape's Passport | Kaseta jedzie przez świat i zbiera pieczątki | kaseta | w paszporcie jest złe miejsce urodzenia | skąd są cztery nuty z filmu | celnicy wyrywają sobie kasetę |
| **B · Holy Here, Shameful There** (rekomendacja) | Czemu ten sam chłopiec tu jest święty, a obok wstydliwy? | kaseta między Polską a Niemcami | nikt nie oglądał Kevina, każdy oglądał siebie | jak wyżej i że chodzi o dom i o klasę | puszka farby wylatuje z telewizora na wigilijny stół |
| C · Four Stolen Notes | Rabuś z 1921 r. nie zabrał pieśni, a ona wróciła w komedii o włamywaczach | pieśń | kompozytor z pierwszej minuty to autor muzyki z filmu | jak wyżej | obcy puka w nocy do chaty |

- **Idea filmu** (wspólna): *Wielki film nie pokazuje światu Ameryki, tylko każdemu krajowi jego samego.* Pierwsze zdanie prologu:
  „A hit movie doesn't show the world America — it shows every country itself.”
- Da się z nią nie zgodzić: wielu powie, że Kevin wygrał właśnie tym, że pokazał Amerykę. Akt o Polsce daje temu głos (wielki ciepły dom).
- Próby idei (szkic B): `us_warner`, `de_ocena`, `pl_plan`, `dis_nowy`. Dowód: `ua_dom`.
- Tytuł roboczy EN: wyszukiwarka YouTube nie znalazła filmu o takim tytule (25.12.2026).

## 1a. Oryginalność

| Film | Kąt jednym zdaniem | Wiodący silnik humoru | Środek dramaturgii | Typ tytułu | Kompozycja miniatury |
|---|---|---|---|---|---|
| Who Fought Russia? (28.11) | popkultura kontra historia | legenda kontra rzeczywistość | tajemnica „kto?” | pytanie | postać po lewej, scena po prawej |
| Before Santa, a Goat Knocked on Your Door (2–4.12) | tradycja kontra prawda | legenda i gagi fizyczne | geneza, przemiana | zdanie z akcji | rekwizyt i duża postać |
| Warren Buffett (7–8.12) | paradoks bohatera | jedna cecha: oszczędność | paradoks | kontrast liczby | mały dom wśród wieżowców |
| NVIDIA | ironia kosztownych błędów | przesada skali i teatr świadomy siebie | ironia losu i zegar | „How…” | dwa obrazy obok siebie |
| Nintendo (poprzedni) | człowiek z zaplecza kontra plan z góry | lektor poważny, obraz mu przeczy | rywalizacja planu z przypadkiem | „The … Who …” | jeden przedmiot przez cały kadr |
| **ten film** | **jeden film, wiele krajów, każdy widzi co innego** | **ten sam przedmiot traktowany w każdym kraju inaczej, śmiertelnie serio** | **spór dwóch sąsiadów i świadkowie** | **dwa zdania, które sobie przeczą** | **mała postać na moście, z obu stron wyciągnięte ręce** |

- Test pięciu filmów: zaliczony moim zdaniem; ryzyko to powrót tematu świątecznego (koza). Różnica: tam pytaliśmy, skąd się wziął zwyczaj, tu nie
  ma demaskowania, tylko spór krajów.
- Punkt widzenia: oczami papierowej kasety VHS (szpulki zamiast oczu, krótkie nogi, walizka z czterema dzwonkami). Stanowisko lektora: nikt nie ma
  racji, bo każdy patrzy na siebie.
- Jedna oś (szkic B): pytanie „So how can one Christmas comedy be sacred here, and shameful next door?” (0:29) · odpowiedź w 5:43 · klamra: ten
  sam most, szlabany w górze.
- Granica tonu, bez żartów: oceny w szkole i klasa społeczna (`de_test`–`de_klasa`), listy Kevinów (`fr_500`), Ukraina od `ua_prezydent` do
  `ua_ocalala`. Śmierci kompozytora nie pokazujemy. O wojnie mówimy z datą (zima 2024), nie w czasie teraźniejszym.
- Nikogo nie wyśmiewamy za imię: żarty idą w urzędników, telewizje i nauczycieli, nigdy w dzieci.

## 2. Fakty

[FAKTY.md](FAKTY.md): 34 fakty, 39 źródeł, 34 przeczytane wprost. **Trzy fakty czekają na potwierdzenie przed lektorem:** Kevinowie z doktoratami
(`de_doktor`), na czym polegał wadliwy dubbing na Węgrzech (`hu_dubbing`), koncert w Sofii (`bg_orkiestra`). Jeśli się nie potwierdzą, wypadają bez
szkody dla historii. Chiński tytuł przetłumaczyliśmy sami, trzeba go dać do sprawdzenia.

**Prawa:** bez kadrów, plakatu, logo i muzyki z filmu, bez twarzy aktorów, telewizor zawsze tyłem. Melodia „Szczedryka” jest w domenie
publicznej (Leontowycz zm. 1921), ale nagranie musi być nasze; angielskich słów z 1936 r. nie używamy. Zełenskiego nie rysujemy z podobizny:
sylwetka i maska włamywacza. To moja ocena, nie porada prawna.

## 3. Szkice i opakowanie

- Szkice: [porównanie](szkice/SZKICE.md) · [A](szkice/a/SCENARIUSZ.md) · **[B](szkice/b/SCENARIUSZ.md)** · [C](szkice/c/SCENARIUSZ.md)
- Wybór reżysera: […]
- Opakowanie — trzy pary do Test & Compare:

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| 1 | In Germany, Kevin Is an Insult. In Poland, He's Christmas. | papierowa kaseta na środku mostu; z jednej strony ręka wkłada jej koronę, z drugiej ręka przybija czerwoną pieczątkę | dokładnie prolog szkicu B |
| 2 | Home Alone Broke Every Country Differently | otwarty paszport kasety, pieczątki przepychają się na stronie | podróż i spór krajów |
| 3 | The Christmas Movie That Became a Diagnosis | czerwony długopis nad wielkim imieniem KEVIN, obok wyrasta termometr | ankieta nauczycielki z 0:24 |

Tytuły 1 i 2 sprawdzone w wyszukiwarce YouTube 25.12.2026 (brak identycznych); tytuł 3 jeszcze nie.

## 4. Pierwsze 3 minuty (szkic B)

| Czas | Co się dzieje na scenie | Konflikt? | Kwestia EN |
|---|---|---|---|
| 0:00–0:06 | zapowiedź: 5 skrótów | tak (obraz) | idea filmu |
| 0:06–0:12 | **pierwsza akcja**: puszka farby wylatuje z telewizora, rodzina uchyla się przy wigilijnym stole | tak | On Christmas Eve, millions of Poles sit down to watch one small boy wreck two burglars. |
| 0:12–0:29 | Polska wściekła na telewizję, a w Niemczech imię to obelga i diagnoza | tak | But one border away, in Germany, that boy's name turned into an insult. |
| 0:29–0:40 | kaseta na środku mostu, tytuł na nitkach, cztery dzwonki | tak | So how can one Christmas comedy be sacred here, and shameful next door? |
| 0:40–1:03 | Hollywood prawie wyrzuca film, konkurent bierze go po cichu | tak | But a rival had already read the script in secret, and quietly took it in. |
| 1:03–1:39 | na każdej granicy nowy tytuł: Francja, Włochy, Brazylia, Meksyk, Węgry, Chiny | gagi | Same boy, same house, and nobody was looking at the same thing. |
| 1:39–2:50 | Niemcy: od plakatu przez porodówkę do klasy i ocen | tak | Maximilian scored higher, by about a quarter of a grade. |
| 2:50–3:09 | Francja: pieczątka KEVIN dymi | tak | France had it worse, because Kevin was already number one before the film arrived. |

Największe ryzyko: 1:03–1:39 (wyliczanka tytułów) i 2:18–2:39 (cztery poważne ujęcia z rzędu).

## 5. Scenografia

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| Granica | okienko celnika | most nocą | ten sam most o świcie |
| Polski salon | Wigilia 2010 | meblościanka, 1995 | marzec 2020 |
| Telewizja | gabinet ramówki | dwa studia w Budapeszcie | kabina lektorska w Kijowie |
| Szczedryk | sala w Kijowie, 1916 | chata w śniegu, 1921 | estrada w Nowym Jorku, 1922 |

Pełna lista z paletami: `MIEJSCA` w `szkice/pula.py`. Dekoracji na każde 2 minuty co najmniej 9 (minimum to 4). To dużo rysowania: w
szkicu B jest ponad 40 scenerii, więc przed rozpiską warto zdecydować, które kraje dostają pełny plan, a które prostą kartę.

## 6–10

- […] po wyborze szkicu. Przed publikacją odświeżyć liczby z sezonu (Wigilia 2026, cennik reklam).
