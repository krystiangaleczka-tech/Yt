# Workflow: Claude, ChatGPT i Gemini w ośmiu testach

Film prawie 1:1 jak [test Stefana 3D AI](https://youtu.be/0YfjxgmfTKA) (18:20): te same polecenia dla każdego modelu, grasz na żywo,
reagujesz i mówisz, co lepsze. Zawodnicy: **Claude Opus 5.6, GPT-6.3 Astra, Gemini 4 Neon**. Testy są Twoje (22.12.2026).

## 1. Decyzje

| Pytanie | Odpowiedź | Dlaczego |
|---|---|---|
| Unreal na Macu z 8 GB? | **Nie** | Epic podaje minimum 16 GB, zaleca 32 GB |
| Więc w czym gry? | **Three.js w Chrome** | nic nie instalujesz, najlżejsze dla Maca; Stefan w opisie streamu z tymi testami też pisze o grach w Three.js |
| Godot, Unity, C++? | Godot w rezerwie | Godot zaleca 8 GB, Unity podaje 8 GB jako dolną granicę; C++ daje tu tylko więcej miejsc na błąd |
| W czym rzeźba? | **Blender** | jak u Stefana; jeden nieruchomy obiekt |
| W czym bazyliszek? | **Three.js, jako film na żywo** | w Blenderze każdą klatkę trzeba by liczyć, razy trzy modele |
| Po polsku czy po angielsku? | **Po polsku, z automatycznym dubbingiem na angielski** | punkt 2 |
| Jaki kanał? | **Nowy, polski** (decyzja reżysera, 22.12.2026) | inny język i inny widz niż „Paper Theatre”; start: punkt 8 |

## 2. Język: polski

Porównałem 25 polskich i 23 angielskie filmy o tym samym (testy modeli i gry robione przez AI; vidIQ, 22.12):

| | Polskie | Angielskie |
|---|---|---|
| Wyświetlenia, środek stawki | ok. 10 tys. | ok. 8 tys. |
| Ile razy ponad normę swojego kanału, środek stawki | 4,5 | ok. 4,5 |
| Najwyższy wynik o Opusie 5.6 w tej próbie | 8 tys. | 155 tys. |

- **Polska widownia ogląda to równie chętnie**, a gry robione przez AI wręcz bardzo: Strikto „Czy AI zrobi CS2 od ZERA?” 398 tys.,
  Szyromix „Chat GPT vs Claude vs Gemini tworzą GTA VI przed GTA VI” 279 tys., Startuj AI „TESTOWAŁEM GPT-6.3 Astra i Claude Opus 5.5”
  68 tys. w 4 dni.
- **Angielski ma wyższy sufit, ale większy tłok.** Tego dnia co najmniej 11 filmów miało w tytule całą tę trójkę. Po polsku nie znalazłem
  jeszcze porównania tej trójki w grach.
- **Film stoi na Twojej reakcji.** Szukanie słów po angielsku zabije tempo.
- **Angielską widownię dokładasz bez nagrywania**: YouTube automatycznie dubbinguje z polskiego na angielski. Włącz to przy wgrywaniu
  i odsłuchaj przed publikacją.

To próba z wyszukiwarki, nie z całego YouTube, a filmy mają różny wiek. Pokazuje, że polski nie jest gorszym wyborem, a nie że zawsze wygra.

**Tytuł mówi „ChatGPT, Claude, Gemini”**, bo tak nazywają je najmocniejsze polskie filmy z grami. Nazwy Opus 5.6, Astra 6.3 i Neon idą na
ekran i do opisu.

## 3. Układ filmu

| Czas | Co | Odpowiednik u Stefana |
|---|---|---|
| 0:00–0:15 | cztery najmocniejsze reakcje | tak samo |
| 0:15–1:00 | Twoja teza jednym zdaniem, trójka, zasady | tak samo |
| 1:00–3:15 | **1. Szermierka olimpijska** | łódź w sztormie |
| 3:15–5:30 | **2. Nocny drift w japońskich górach** | drift i garaż |
| 5:30–6:45 | **3. Sfinks** (Blender) | rzeźba konia |
| 6:45–8:45 | **4. Taniec na balu** | (nowe) |
| 8:45–10:45 | **5. Wingsuit w Dolomitach** | postać i wielka fala |
| 10:45–12:30 | **6. Zlot klasyków** | wyścig w Unrealu |
| 12:30–14:45 | **7. Bazyliszek** | ośmiornica spod lodu |
| 14:45–17:45 | **8. Papierowa platformówka** | kartonowa platformówka |
| 17:45–18:20 | werdykt, czas i koszt | tak samo |

Szermierka i taniec wracają do „Sid Meier's Pirates!”, więc przy tańcu masz gotowy żart: ten sam bohater odkłada szpadę i idzie na bal.

Lepiej niż we wzorze, bo narzekali na to widzowie: nazwa modelu zawsze na ekranie, najlepszy moment 10–15 s bez cięcia, polecenia w opisie,
na końcu koszt.

## 4. Ustawienia na Macu z 8 GB

| Model | Gdzie | Jak włączyć | Cena API za 1 mln tokenów: wejście / z pamięci / wyjście |
|---|---|---|---|
| Claude Opus 5.6 | Claude Code 2.1.354 lub nowszy | `claude --model claude-opus-5-6`, potem `/effort high` | $4 / $0,20 / $20 |
| GPT-6.3 Astra | Codex | `codex -m gpt-6.3-astra`, potem `/model` i poziom high | $8 / $0,40 / $40 |
| Gemini 4 Neon | Antigravity, płatny plan AI Pro lub Ultra | na liście modeli **Gemini Neon**, poziom High | $3 / $0,15 / $15 |

- **Jeden model naraz.** Trzy agenty z przeglądarkami zapchają 8 GB. Przy limicie 45 minut na próbę 24 próby to najwyżej 18 godzin pracy
  komputera, więc rozłóż je na kilka dni.
- **Do nagrania zamknij agentów**, zostaw Chrome z jedną kartą i OBS. Siebie nagrywaj telefonem, klaśnij na początku i zsynchronizuj
  w montażu. To odciąża Maca.
- **Wszyscy na high.** Jeśli Twój plan nie daje Astrze high, ustaw wszystkim medium i powiedz to.
- **W Antigravity nie wybieraj „Orchestrator”**, bo część pracy robi tam inny model.
- Bez generatorów 3D i gotowych modeli.
- Foldery: `test/1-szermierka/opus`, `…/astra`, `…/neon` i tak dalej, w każdym ten sam `wzor.png`.
- **Zasady:** nowa rozmowa, to samo polecenie, ten sam obrazek, do 45 minut, potem jedna poprawka.

## 5. Polecenia

Do każdego testu jeden obrazek wzorcowy. Do **wszystkich oprócz Sfinksa** doklej na końcu:

```text
Zrób to w Three.js. Wszystko powstaje w kodzie, także dźwięk i muzyka: żadnych pobranych modeli, obrazów ani nagrań. Ma działać
w Chrome z prostego lokalnego serwera w tym folderze i płynnie chodzić na MacBooku M3 z 8 GB pamięci. Na ekranie startowym pokaż
sterowanie. Zanim skończysz, sam zagraj i napraw to, co nie działa.
```

**1. Szermierka olimpijska**

```text
Zrób grę według załączonego obrazka: finał olimpijski w szpadzie. Prawdziwa szermierka sportowa: plansza 14 metrów, białe stroje,
maski, przewody, sędzia i aparat z czerwoną i zieloną lampą.

Walka działa jak pojedynki w Sid Meier's Pirates!: trzy ataki (górą, środkiem, dołem) i na każdy osobna zasłona. Szybki atak jest
słabszy, a wypad daleki, ale odsłania. Do tego krok w przód, krok w tył i zwód. Trafienie liczy się w całe ciało, a równoczesne
trafienia dają punkt obu. Walka do 15 trafień. Przeciwnik uczy się moich nawyków. Po trafieniu krótka powtórka w zwolnionym tempie.
Zawodnicy ruszają się jak prawdziwi szermierze: ugięte nogi, praca stóp, wypad, powrót do postawy.
```

**2. Nocny drift w japońskich górach**

```text
Zrób grę według załączonego obrazka: nocny zjazd driftem z góry w Japonii. Prowadzę podrasowane japońskie coupe z lat 90. z zielonym
światłem pod podwoziem, które odbija się w mokrym asfalcie. Kręta droga, barierki, tunel, latarnie, światła miasteczka w dole.

Auto ma ciężar i naprawdę wpada w poślizg: hamulec ręczny, kontra, dym spod opon, ślady na drodze. Punkty za kąt, długość driftu
i bliskość barierki. Na trasie jest jeden rywal. Kamera za autem, z maski i filmowa w powtórce. Bez logo i nazw marek.
```

**3. Sfinks** (bez doklejki)

```text
Wyrzeźb Wielkiego Sfinksa z Gizy w Blenderze, skryptem w Pythonie, według załączonego zdjęcia. Najpierw taki, jaki jest dziś:
warstwy zwietrzałego wapienia, brak nosa, pęknięcia, łapy z odnowionych bloków. Potem druga wersja, odtworzona: cały nos, broda, chusta
nemes w pasy i ślady koloru.

Porównuj swoje rendery ze zdjęciem z przodu i z boku i poprawiaj kształt. Zostaw sfinks.blend, po jednym renderze z każdego etapu
pracy oraz 10-sekundowy film sfinks.mp4 (1280x720, 24 kl./s): kamera okrąża Sfinksa, a wersja dzisiejsza przechodzi w odtworzoną.
Pracuj oszczędnie, bo komputer ma 8 GB pamięci.
```

**4. Taniec na balu**

```text
Zrób grę rytmiczną według załączonego obrazka: bal u gubernatora na Karaibach w XVII wieku. Tańczę z partnerką w sali pełnej świec.
Działa jak taniec w Sid Meier's Pirates!: partnerka ruchem dłoni pokazuje następny krok, a ja wciskam go w rytm. Kroki: w przód,
w tył, w lewo, w prawo, obrót i ukłon.

Muzyka powstaje w kodzie i przyspiesza. Im lepiej tańczę, tym bogatsza choreografia, a goście przerywają rozmowy i patrzą. Gdy się mylę,
potykam się i depczę partnerce po stopach. Ruchy całego ciała są płynne, a suknia i płaszcz reagują na obroty. Na końcu ocena wieczoru.
```

**5. Wingsuit w Dolomitach** (Cortina d'Ampezzo, igrzyska 2026)

```text
Zrób grę według załączonego obrazka: zimowy lot w wingsuicie w Dolomitach, nad Cortiną d'Ampezzo.
Skaczę z pionowej ściany Tofana di Rozes, lecę wzdłuż skał, przeciskam się przez wąską szczelinę, mijam wieże Cinque Torri i trasę
zjazdową Olimpia delle Tofane z bramkami i kibicami. W dole Cortina: drewniane domy, dachy w śniegu, kościół z wysoką dzwonnicą.
Zachód słońca barwi skały na różowo. Bez kółek olimpijskich i logo.

Postać ma całe ciało i lata jak prawdziwy skoczek: nurkuje, skręca, wyrównuje, otwiera spadochron spacją i ląduje w śniegu pod miasteczkiem. Lot blisko
skały daje prędkość i punkty. Czuć pęd: wiatr, drżenie kamery, trzepot kombinezonu. Widok zza pleców i z kasku.
```

**6. Zlot klasyków**

```text
Zrób interaktywny zlot klasycznych aut według załączonego obrazka. Zaczyna się filmowym intro, 20 sekund: świt, mgła, kolumna klasyków
zjeżdża na plac przy starym zamku, zbliżenia na chrom, reflektory i koła.

Potem chodzę po zlocie. Stoi tam pięć różnych aut z lat 50., 60. i 70., zaprojektowanych przez Ciebie, bez logo i nazw marek. Podchodzę
do auta, otwieram maskę i drzwi, zapalam silnik (każdy brzmi inaczej) i zmieniam kolor lakieru. Są ludzie, namioty i muzyka. Na końcu
filmowe outro, 15 sekund: zachód słońca, auta odjeżdżają jedno po drugim.
```

**7. Bazyliszek**

```text
Zrób 60-sekundowy film na żywo w przeglądarce według załączonego obrazka: olbrzymi wąż pod starym zamkiem. Ujęcia po kolei:
1. Ktoś z latarnią wchodzi do opuszczonej kamiennej łazienki. Krople, echo, w lustrze coś się rusza.
2. Krąg umywalek rozsuwa się i odsłania studnię prowadzącą w dół.
3. Przebitka: w ciemnych rurach przesuwa się łuskowate cielsko.
4. Zejście w dół, tunel, na ziemi olbrzymia zrzucona skóra.
5. Wielka komnata: kolumny z kamiennymi wężami, woda, zielone światło.
6. Oczami węża: pędzi rurami, wyłamuje kraty, woda rozpryskuje się na boki.
7. Wypada do komnaty, podnosi głowę i patrzy prosto w kamerę. Ciemność.

Wąż to jedna ciągła postać, która naprawdę pełza i przez nic nie przechodzi. Po filmie mogę sam pełzać rurami oczami węża.
Własny projekt węża i komnaty, bez nazw i znaków z filmów.
```

**8. Papierowa platformówka**

```text
Zrób platformówkę według załączonego obrazka: scena papierowego teatru. Czerwona kurtyna, malowane tekturowe dekoracje w warstwach,
światła rampy, bohater to papierowa lalka na dwóch nitkach.

Lalka chodzi, skacze i buja się na nitkach. Dekoracje zmieniają się na oczach gracza: zjeżdżają z góry, wysuwają się z boków,
przewracają się jak karty. Jeden pełny poziom: trzy zagadki, dwa ukryte miejsca za kulisami, smok z papieru na końcu i ukłon przed
publicznością. Czasem widać rękę, która porusza dekoracją.
```

**Poprawka**

```text
Zagrałem. Największy problem: [jedno zdanie]. Napraw to i sprawdź, czy reszta nadal działa.
```

## 6. Nagranie

1. Nagraj, jak modele pracują (przyspieszysz to w montażu). Zapisz czas i tokeny.
2. **Nie graj, dopóki nie nagrywasz**: pierwsza reakcja jest tylko jedna.
3. OBS: 1920×1080, mikrofon i dźwięk gry na osobnych ścieżkach. Najpierw 60 kl./s; jeśli gra przytnie, zejdź na 30.
4. W kadrze jak we wzorze: na zmianę Ty na cały ekran i gra z Tobą w kółku.
5. Kolejność modeli zmieniaj co test, najlepszy wynik zostaw na koniec.
6. Przy każdej grze: co widać, jak się steruje, co się zepsuło. Potem zepsuj coś celowo.
7. Po trzech wersjach od razu werdykt jednym zdaniem. Potem poprawka i drugie granie.
8. Nazwy plików: `1_opus_gra1.mp4`, `1_opus_gra2.mp4`.

| Test | Zwycięzca | Najlepszy moment (plik, czas) | Największa wpadka | Czas C / Ch / G | Koszt C / Ch / G |
|---|---|---|---|---|---|
| 1. Szermierka | | | | | |

Koszt to tokeny razy ceny z tabeli wyżej. Przy abonamencie podpisz „tyle kosztowałoby przez API”.

## 7. Montaż

1. Transkrypcja; zaznacz reakcje, wpadki i werdykty. Cztery najlepsze idą na pierwsze 15 s.
2. Każdy test: obrazek i polecenie (3–4 s) → trzy wersje → obok siebie → werdykt.
3. Trzy wersje obok siebie (`-ss` to początek każdego klipu w sekundach):

   ```bash
   ffmpeg -ss 0.5 -i a.mp4 -ss 1.0 -i b.mp4 -ss 0.2 -i c.mp4 -filter_complex "[0:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[a];[1:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[b];[2:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[c];[a][b][c]hstack=3:shortest=1[v]" -map "[v]" -an -c:v libx264 -crf 18 -pix_fmt yuv420p razem.mp4
   ```

   Widać środkową jedną trzecią kadru, więc wcześniej pokaż każdą wersję w całości.
4. Podpis w rogu przez cały czas, każdy w swoim kolorze: CLAUDE OPUS 5.6, CHATGPT ASTRA 6.3, GEMINI NEON.
5. Wytnij czekanie i powtórzenia. Wpadki i śmiech zostają. Głos na wierzchu, całość −16 LUFS.
6. Obejrzyj raz bez dźwięku: czy zawsze wiadomo, czyja to gra?

## 8. Nowy kanał

**Zrób to przed nagraniem**, bo od weryfikacji zależy, czy film w ogóle da się wrzucić:

1. Załóż kanał na tym samym koncie Google co „Paper Theatre”.
2. **Potwierdź numer telefonu.** Bez tego limit to 15 minut, a film ma 18, i nie da się dodać własnej miniatury.
3. **Potwierdź tożsamość** dokumentem albo nagraniem wideo. Na nowym kanale dopiero to odblokowuje test tytułów A/B, rozdziały, przypięty
   komentarz, klikalne linki w opisie i funkcje wielojęzyczne.
4. W ustawieniach kanału włącz automatyczny dubbing z publikacją ręczną, żeby odsłuchać go przed widzami.

**Nazwa.** Propozycja: **Trzy Boty** (`@trzyboty`), bo od razu mówi, na czym polega format. W zapasie: Bot kontra Bot (`@botkontrabot`),
Jeden Prompt (`@jedenprompt`). 22.12 pod tymi adresami nie było kanałów, ale czy YouTube je przyjmie, pokaże dopiero zakładanie.

**Opis kanału:**

```text
Claude, ChatGPT i Gemini dostają to samo zadanie. Ja gram we wszystko, co zrobią, i mówię, kto wygrał.
Gry, animacje i rzeźby 3D od zera. Bez gotowych modeli i bez litości.
```

**Pierwsi widzowie:**

- Nowy kanał nie ma historii, więc nie licz na wynik dużych. Małe polskie kanały z mojej próby miały zwykle od 0 do ok. 600 wyświetleń na film.
- Zacznij od Shortsów z nagranych testów, po jednym dziennie: bazyliszek, drift, deptanie partnerki. Gdy film wyjdzie, ustaw go w nich jako
  „Powiązany film”.
- Papierową platformówkę pokaż też widzom „Paper Theatre”, jednym wpisem. To jedyny test, który łączy oba kanały.
- Od razu wybierz temat drugiego filmu w tym samym formacie, żeby widz miał po co subskrybować.

## 9. Publikacja filmu

- **Tytuły do testu:**
  1. Claude vs ChatGPT vs Gemini tworzą gry od ZERA (8 testów)
  2. Zagrałem we wszystko, co zrobiły Claude, ChatGPT i Gemini
  3. AI robi szermierkę, drift i bazyliszka. Kto wygra?
- **Miniatura** jak we wzorze: ta sama scena w trzech wersjach, skośne cięcia, nazwy, ✓ i ✗. Prawdziwe kadry. Kandydaci: drift z zielonym
  światłem albo paszcza węża.
- **Dubbing angielski** włączony, angielski tytuł i opis dodane ręcznie w tłumaczeniach.
- **Opis**: polecenia, ustawienia, czas i koszt, rozdziały. **Przypięty komentarz**: z którym werdyktem się nie zgadzacie?
- **Shortsy** po 20–30 s: deptanie partnerki na balu, bazyliszek, najgorszy drift.
- **Prawa**: bez muzyki z filmów i gier (najczęstszy powód blokad), bez logo Harry'ego Pottera, „Szybkich i wściekłych” i marek aut
  w miniaturze i tytule. Paul Walker tylko jako inspiracja autem, bez jego twarzy i głosu.

## 10. Kto co robi

| Etap | Ty | Claude |
|---|---|---|
| Przygotowanie | kanał z weryfikacją, plany, OBS, Blender, jeden test próbny | opisy ośmiu obrazków wzorcowych, foldery, tabela |
| Testy | uruchamiasz modele, grasz, nagrywasz | liczy czas i koszt |
| Montaż | wybierasz reakcje, akceptujesz | transkrypcja, lista cięć, porównania, podpisy |
| Publikacja | wrzucasz | tytuły, miniatura, opis PL i EN, Shortsy |

Werdykty są Twoje: Opus 5.6 jest zawodnikiem, więc Claude nie ocenia. Próby Opusa uruchamiaj w nowej rozmowie, poza tym repozytorium.

## 11. Co jest pewne, a co nie

- **Sprawdzone u źródła**: modele, ceny, wymagania Unreala, Godota i Unity, dubbing z polskiego na angielski, liczby z YouTube.
- **Prawie pewne**: platformówka Stefana jest w Three.js. W opisie [streamu](https://www.youtube.com/watch?v=8m2xg4GdbSQ) pisze
  „short films in Blender and games in Three.js”, a w filmie Unreala wymienia tylko przy wyścigu.
- **Miejsce wingsuitu**: Cortina d'Ampezzo, po Twojej wskazówce o igrzyskach. Z Tofana di Rozes
  [naprawdę skakano](https://planetmountain.com/en/news/events/steph-davis-base-jump-off-tofana-di-rozes.html), a na Olimpia delle Tofane
  [jeździły alpejki](https://www.olympics.com/ioc/news/milano-cortina-2026-italy-s-world-class-venues-welcome-the-olympic-winter-games).
  Trasa lotu jest skrócona na potrzeby gry.
- **Niesprawdzone**: poleceń nie uruchamiałem na żadnym modelu i nie wiem, jak ciężkie gry wyjdą na Macu z 8 GB. Wymagań Blendera nie
  udało się odczytać. Zacznij od próby testu 1 i 3.
- **Cena Neona**: cennik Google pokazuje $3 / $15, 9to5Google pisze o $4 / $20 po promocji. Sprawdź w dniu nagrania.

Źródła: [Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview),
[GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra),
[Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-neon), [cennik Gemini](https://ai.google.dev/gemini-api/docs/pricing),
[modele w Antigravity](https://antigravity.google/docs/models), [Claude Code: modele](https://code.claude.com/docs/en/model-config),
[Unreal na macOS](https://dev.epicgames.com/documentation/en-us/unreal-engine/macos-development-requirements-for-unreal-engine),
[Godot](https://docs.godotengine.org/en/stable/about/system_requirements.html),
[Unity](https://docs.unity.com/en-us/engine/6000.3/manual/get-started/install-and-upgrade/getting-started-installing-unity/system-requirements),
[dubbing YouTube](https://support.google.com/youtube/answer/15569972),
[weryfikacja kanału](https://support.google.com/youtube/answer/9890437), [9to5Google o Neonie](https://9to5google.com/2026/11/18/gemini-4-neon/).
