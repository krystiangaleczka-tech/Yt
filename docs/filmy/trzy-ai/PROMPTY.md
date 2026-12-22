# Prompty: osiem testów

Każdy blok jest kompletny: skopiuj cały i wklej do Claude, ChatGPT i Gemini bez zmian. Nie potrzebują obrazków. Wersja na silnik Godot jest
na końcu. Zasady testu i ustawienia modeli: [WORKFLOW.md](WORKFLOW.md).

## 1. Szermierka olimpijska

```text
Zrób grę 3D: finał olimpijski w szpadzie. Ja przeciwko mistrzowi, do 15 trafień.

Wygląd: ciemna hala, mocno oświetlona plansza długości 14 metrów, widownia w półmroku. Białe stroje, maski z metalowej siatki, przewody
z tyłu, sędzia, aparat z czerwoną i zieloną lampą. Kamera z boku jak w transmisji, zbliża się, gdy zawodnicy wchodzą w zwarcie.

Ruch ma wyglądać jak prawdziwa szermierka: ugięte nogi, krok w przód, krok w tył, wypad i powrót do postawy. Stopy nie ślizgają się po
planszy. Klinga uderza o klingę, a przy trafieniu się wygina.

Walka działa jak pojedynki w Sid Meier's Pirates!:
- Trzy ataki: górą, środkiem i dołem. Na każdy działa jedna właściwa zasłona.
- Po udanej zasłonie mam krótką chwilę na szybką odpowiedź.
- Wypad sięga daleko, ale nieudany mnie odsłania. Zwód zmyla przeciwnika.
- Kto naciera, spycha rywala. Zejście za koniec planszy to punkt dla przeciwnika.
- Trafienie liczy się w całe ciało. Równoczesne trafienia zapalają obie lampy i dają punkt obu.

Przeciwnik zaczyna spokojnie, potem uczy się moich nawyków i karze powtarzanie tego samego ataku. Widać po jego ciele, co szykuje.

Sterowanie: strzałki to kroki, A S D ataki, Q W E zasłony, spacja wypad, Shift zwód.

Po każdym trafieniu sygnał aparatu, okrzyk i krótka powtórka w zwolnionym tempie z innej kamery. Na końcu zdjęcie masek, podanie ręki
i podium.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 2. Nocny drift w japońskich górach

```text
Zrób grę 3D: nocny zjazd driftem z góry w Japonii.

Auto: niskie, szerokie japońskie coupe z lat 90., podrasowane, z dużym spoilerem i zielonym światłem pod podwoziem. Zielona poświata
płynie po mokrym asfalcie i odbija się w kałużach. Bez logo i nazw marek.

Trasa: około dwóch minut jazdy w dół. Ciasne serpentyny, barierki, skalna ściana z jednej strony i przepaść z drugiej, tunel
z pomarańczowymi lampami, most, brama świątyni przy drodze, mgła między drzewami, światła miasta daleko w dole.

Jazda:
- Auto ma ciężar: przechyla się, tył ucieka, koła kontrują, zawieszenie pracuje.
- Drift zaczynam hamulcem ręcznym albo przerzuceniem auta i utrzymuję go gazem oraz kontrą. Da się go nauczyć w minutę.
- Z opon idzie dym podświetlony na zielono, a na drodze zostają ślady.
- Punkty za kąt, długość driftu i bliskość barierki. Mnożnik rośnie, gdy łączę zakręty, i przepada po uderzeniu.
- Uderzenie zostawia rysy, iskry i wgniecenia.
- Przede mną jedzie jeden rywal, który też driftuje i popełnia błędy.

Sterowanie: strzałki, spacja to hamulec ręczny, Shift nitro, C zmienia kamerę (za autem, z maski, z kabiny).

Dźwięk: silnik zależny od obrotów, turbina, pisk opon, pogłos w tunelu, szybka elektroniczna muzyka. Na mecie wynik i filmowa powtórka
najlepszego driftu z kamer przy drodze.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 3. Sfinks

```text
Zrób w przeglądarce trójwymiarową rzeźbę Wielkiego Sfinksa z Gizy, która powstaje na moich oczach.

Część pierwsza, animacja około 40 sekund: z pustyni wystaje surowy blok wapienia. Odpadają wielkie kawały skały, wyłania się ciało
lwa, potem łapy, chusta, twarz i na końcu drobne szczegóły. Lecą odłamki i pył. Kamera powoli okrąża rzeźbę i kończy na twarzy.

Rzeźba ma być wierna oryginałowi:
- Leżący lew z wyciągniętymi do przodu łapami i ludzką głową, wyraźnie za małą w stosunku do ciała. Około 73 metry długości i 20 wysokości.
- Chusta królewska opadająca po bokach twarzy, szerokie uszy, spokojne oczy, lekko zaznaczone usta.
- Poziome warstwy zwietrzałej skały na ciele i szyi, pęknięcia, łapy obłożone kamiennymi blokami, między nimi kamienna tablica.
- Wszystko jest prawdziwą bryłą, a nie obrazkiem nałożonym na prosty kształt.

Część druga, oglądanie: obracam i przybliżam myszą. Suwak „Dziś / Dawniej” płynnie zmienia rzeźbę. Dziś: brak nosa i brody, starta skała.
Dawniej: cały nos, broda, gładki kamień, chusta w pasy i kolory. Drugi suwak zmienia porę dnia od świtu do nocy z gwiazdami.
W tle piramidy, piasek niesiony wiatrem i mali ludzie, żeby było widać skalę.

Sterowanie: mysz obraca i przybliża, spacja zatrzymuje i wznawia animację.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 4. Taniec na balu

```text
Zrób grę rytmiczną 3D: bal u gubernatora na Karaibach w XVII wieku. Jestem kapitanem i tańczę z córką gubernatora.

Wygląd: wysoka sala, setki świec, żyrandole odbite w wypolerowanej podłodze, okna otwarte na nocne morze ze statkami. Goście w perukach
i sukniach stoją wokół parkietu, z boku gra mała orkiestra.

Taniec działa jak w Sid Meier's Pirates!:
- Partnerka tuż przed krokiem pokazuje dłonią, dokąd idziemy. Patrzę na nią, a nie na strzałki na ekranie.
- Wciskam krok w rytm: w przód, w tył, w lewo, w prawo, obrót albo ukłon. Ocena: idealnie, dobrze, za późno.
- Trzy części: spokojny menuet, żywszy gawot i szybka giga. Razem około dwóch minut.
- Seria dobrych kroków odblokowuje ozdobne figury, a goście przerywają rozmowy, podchodzą i klaszczą.
- Pomyłka to potknięcie: depczę jej po stopach, ona się krzywi, ktoś z gości parska śmiechem. Po kilku pomyłkach z rzędu odchodzi.

Ruch: oboje mają całe ciała i trzymają się za ręce. Kroki trafiają w rytm muzyki, suknia faluje przy obrotach, płaszcz i włosy
nadążają z opóźnieniem. Kamera krąży wokół pary, a przy najlepszych figurach pokazuje salę z góry.

Sterowanie: strzałki to kroki, spacja obrót, Shift ukłon.

Muzyka w stylu epoki powstaje w kodzie i idealnie zgadza się z krokami. Na końcu ocena wieczoru i jedna z trzech scen: spacer na taras,
uprzejme pożegnanie albo wyproszenie z balu.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 5. Wingsuit w Dolomitach

```text
Zrób grę 3D: zimowy lot w wingsuicie nad Cortiną d'Ampezzo w Dolomitach.

Miejsce: skaczę z pionowej ściany Tofana di Rozes. Lecę wzdłuż skał, przeciskam się przez wąską szczelinę, mijam skalne wieże Cinque Torri
i trasę zjazdową z bramkami i kibicami. W dole Cortina: drewniane domy, dachy w śniegu, kościół z wysoką dzwonnicą. Zachód słońca barwi
skały na różowo. Góry mają kształt Dolomitów: jasne, pionowe ściany nad łagodnymi zboczami i lasem. Bez kółek olimpijskich i logo.

Lot:
- Zaczynam na krawędzi: widzę swoje buty i przepaść. Skok, dwie sekundy ciszy, potem kombinezon łapie powietrze.
- Nurkowanie daje prędkość, wyrównanie zamienia ją na dystans. Zbyt wolny lot kończy się przepadaniem.
- Lot blisko skał, drzew i dachów daje punkty, tym więcej, im bliżej i szybciej.
- Uderzenie kończy próbę koziołkowaniem w śniegu, bez krwi.
- Spadochron muszę otworzyć na czas i wylądować na oznaczonym polu pod miasteczkiem.

Postać ma całe ciało i reaguje na każdy ruch: ręce, nogi, napięty materiał. Czuć pęd: wiatr rośnie z prędkością, obraz drży, śnieg sypie się
ze skał, które mijam.

Sterowanie: strzałki to pochylenie i skręt, spacja otwiera spadochron, C przełącza widok zza pleców i z kasku.

Cały lot trwa około dwóch minut. Na końcu wynik, najwyższa prędkość, najbliższe minięcie skały i powtórka tego momentu z boku.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 6. Zlot klasyków

```text
Zrób w przeglądarce interaktywny zlot klasycznych aut 3D z filmowym początkiem i końcem.

Intro, 20 sekund: świt i mgła. Kolumna pięciu klasyków jedzie aleją do starego zamku. Zbliżenia na reflektory, chrom, kręcące się koła
i odbicie nieba w lakierze. Auta wjeżdżają na dziedziniec, silniki gasną i pojawia się tytuł.

Zlot, zwiedzam sam:
- Pięć różnych aut własnego projektu, bez logo i nazw marek: skrzydlaty krążownik z lat 50., mały włoski miejski samochód, brytyjski
  roadster, niemieckie sportowe coupe i amerykański muscle car z 1970 roku. Sylwetkę każdego poznaję z daleka.
- Lakier odbija otoczenie, chrom błyszczy, w środku są fotele, zegary i kierownica.
- Podchodzę do auta i otwieram drzwi, maskę albo bagażnik. Pod maską jest silnik z widocznymi częściami.
- Zapalam silnik: auto drży, z wydechu leci dym, a każde brzmi inaczej.
- Zmieniam kolor lakieru i czytam krótką kartę auta.
- Mogę wsiąść i przejechać się jednym wybranym autem wokół zamku.
- Wokół chodzą ludzie, robią zdjęcia i rozmawiają. Są namioty, chorągiewki i orkiestra.

Sterowanie: WASD i mysz, E to działanie, K zmienia kolor, spacja kończy zwiedzanie.

Outro, 15 sekund: zachód słońca, światła zapalają się po kolei, auta odjeżdżają jedno po drugim. Zostaje pusty dziedziniec i ślad opony.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 7. Bazyliszek

```text
Zrób w przeglądarce 60-sekundowy film 3D liczony na żywo, a po nim krótką grę: olbrzymi wąż pod starym zamkiem. Nastrój grozy,
zielonkawe światło, wilgotny kamień. Własny projekt węża i miejsc, bez nazw i znaków z filmów.

Film, ujęcie po ujęciu:
- 0–8 s: ktoś z latarnią wchodzi do opuszczonej kamiennej łazienki. Kapie woda, a w lustrze coś się porusza.
- 8–16 s: krąg umywalek drży, rozsuwa się i zapada. Odsłania się ciemna studnia.
- 16–21 s: przebitka, w rurach przesuwa się ogromne łuskowate cielsko. Nie widać końca.
- 21–30 s: postać zjeżdża w dół i ląduje wśród kości. Latarnia oświetla zrzuconą skórę węża, długą jak pociąg.
- 30–38 s: wielka komnata, kolumny z kamiennymi wężami, czarna woda, na końcu olbrzymi kamienny posąg.
- 38–50 s: oczami węża, pędzimy rurami, wyłamujemy kraty, woda i kamienie lecą na boki. Słychać kroki ofiary.
- 50–60 s: wąż wypada do komnaty, podnosi łeb pod sufit i patrzy prosto w kamerę. Żółte oczy. Ciemność.

Wąż to jedna ciągła postać z łuskami i zębami. Naprawdę pełza: ciało idzie śladem głowy, ociera się o ściany i przez nic nie przechodzi.
Cięcia, ruch kamery i dźwięk budują napięcie. Muzyka jest własna.

Gra po filmie: pełznę rurami oczami węża, wyłamuję kraty i szukam po dźwięku drogi do komnaty. Około minuty.

Sterowanie: Enter pomija film i zaczyna grę. W grze mysz albo strzałki to kierunek, Shift przyspiesza, spacja uderza łbem.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## 8. Papierowa platformówka

```text
Zrób platformówkę 3D widzianą z boku, w której cały świat jest sceną papierowego teatru.

Wygląd: drewniana rama sceny, czerwona kurtyna, światła rampy, przed sceną cienie widzów. Dekoracje to malowana tektura w kilku warstwach:
widać grubość papieru, krawędzie cięcia, ślady pędzla i cienie rzucane na tło. Bohater to papierowy rycerz na dwóch nitkach, z rękami
i nogami na nitach.

Ruch: rycerz chodzi drobnym krokiem lalki, a po skoku buja się na nitkach. Mogę złapać rozbujanie i polecieć dalej. Gdy spadnie, nitki
wciągają go z powrotem na scenę.

Jeden przejściowy poziom na trzy do pięciu minut, trzy akty: wieś, las i jaskinia smoka.
- Dekoracje zmieniają się na oczach gracza: zjeżdżają z góry, wysuwają się z boków, przewracają się jak karty książki.
- Trzy zagadki z teatru: przesuwam reflektor, żeby cień kładki stał się mostem; ciągnę za linę i opuszczam dekorację; obracam scenę.
- Dwa ukryte miejsca za kulisami, z widokiem na liny i drewniane koła.
- Czasem widać rękę maszynisty, która porusza dekoracją. Raz myli się i trzeba sobie z tym poradzić.
- Na końcu smok składany z papieru, pokonany sprytem, a nie siłą.

Sterowanie: strzałki to ruch, spacja skok, E działanie.

Dźwięk: szelest papieru, skrzypienie desek, mała orkiestra, reakcje publiczności. Na końcu ukłon, kwiaty i opadająca kurtyna.

Technika:
- Three.js zapisany w tym folderze, plik index.html, uruchamiane przez: python3 -m http.server 8080. Możesz dodać bibliotekę fizyki,
  nic więcej.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik ani nagrań.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom to w przeglądarce, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle,
przenika przez siebie albo nie działa. W konsoli nie może być błędów.
```

## Poprawka

Jedna na próbę, w tej samej rozmowie, po pierwszym graniu:

```text
Zagrałem. Największy problem: [jedno zdanie]. Napraw to i sprawdź, czy reszta nadal działa.
```

## Wersja na silnik Godot

Jeśli wolisz silnik gry, w wybranym prompcie zamień cały fragment od „Technika:” do końca na ten. W jednym teście wszystkie trzy modele muszą
dostać tę samą wersję.

```text
Technika:
- Projekt Godot 4 w tym folderze, GDScript. Otwieram go w edytorze, naciskam F5 i gra działa.
- Modele, tekstury, animacje, dźwięki i muzyka powstają w kodzie. Żadnych pobranych modeli, grafik, nagrań ani dodatków.
- Płynnie, około 60 klatek na sekundę w 1920x1080 na MacBooku M3 z 8 GB pamięci.
- Ekran startowy po polsku: tytuł, sterowanie, przycisk Start. R zaczyna od nowa, H chowa wszystkie napisy.

Zanim skończysz, uruchom projekt, przejdź od początku do końca i obejrzyj zrzuty ekranu. Popraw wszystko, co wygląda źle, przenika
przez siebie albo nie działa. W konsoli nie może być błędów.
```
