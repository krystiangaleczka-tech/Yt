# Szybka pracownia: ta sama jakość w połowie czasu

Reżyser 10.12.2026, po „Warrenie Buffecie”: „Film wyszedł super, tyle że musimy robić go dużo szybciej, a jakość ma być
praktycznie identyczna” — Buffett zużył ok. 10 pięciogodzinnych sesji. Ten rozdział mówi, gdzie szedł czas i jak pracować
od filmu o NVIDII (pilot). Liczby z pilota dopisuje się na końcu rozdziału.

## Gdzie szedł czas przy Buffecie (pomiar kodu, 10.12.2026)

| Co | Ile | Dlaczego drogie |
|---|---|---|
| Ręczne klatki kluczowe w ujęciach (`lerp`, `ease(pr(…))`, `pr(t…)`) | ok. 1800 wywołań na 60 funkcji ujęć | każdy ruch to 3–6 linijek arytmetyki pisanej od zera; łatwo o błąd, poprawka = kolejny podgląd |
| Ręce lalek liczone ręcznie (`w_zasiegu`, `nie_przy_barku`, `dlon_z_kata`, `spocz_dloni`) | ok. 290 wywołań | ten sam ruch (sięgnij, podaj, przyłóż do ucha) pisany za każdym razem inaczej |
| Mina i oczy z ręki (`mrug`, `brwi`, `usta_otwarte`, `usmiech_krzywy`) | ok. 125 wywołań | życie lalki dopisywane ujęcie po ujęciu zamiast w rigu |
| Wycinki rysowane wielokąt po wielokącie (`zestaw_wb.py`) | 658 funkcji, ok. 6000 linijek tylko Buffetta | każdy mebel i rekwizyt od zera, choć to ciągle biurka, krzesła, okna, regały |
| Wielkie pliki (ujęcia 7150, zestaw 11 900, scena 3660 linijek) | kilka razy na sesję | czytanie i szukanie w nich zjada kontekst; każda poprawka wymaga odszukania miejsca |
| Poprawki po obejrzeniu przez reżysera | tabela „Skąd te zasady” w Wytycznych | błąd rysunku zauważony dopiero na podglądzie = pełna runda poprawek |

Jakość Buffetta zależy od trzech rzeczy: prawdziwe, gęsto umeblowane miejsca, duże lalki, które coś robią rękami,
i kamera z cięciami na słowach. Żadna z nich nie wymaga pisania wszystkiego od zera.

## Sześć zasad szybkiej pracowni

1. **Klocki dekoracji zamiast rysowania od zera** (`output/pracownia/klocki.py`). Wnętrze składa się z opisu: ściana
   (tapeta w pasy, boazeria, cegła, kafle, panele), okna z widokiem (miasto nocą, śnieg, palmy, parking), drzwi, podłoga
   (deski, szachownica, wykładzina), lampy, obrazy, zegar, regały, i z mebli z katalogu (biurko, stół, krzesło, fotel,
   loża, lada, regał z książkami, szafka na akta, tablica, łóżko, kanapa, monitor, komputer, szafa serwerowa). Każdy
   klocek ma parametry (wymiary, paleta, wzór, ziarno), więc z tych samych klocków wychodzą różne miejsca. Ręcznie
   rysuje się tylko **rekwizyt-bohatera** miejsca (np. serwetka z nazwą, karta NV1, skrzynia DGX-1). Paleta i wzory
   należą do filmu, więc zasada 1.33 (zero wycinków z innych filmów) dalej obowiązuje: klocki to silnik, jak `papier.py`,
   a nie wycinki innego filmu. Nazwy wycinków dostają przedrostek filmu.
2. **Aktor z osią czasu zamiast arytmetyki** (`output/pracownia/aktor.py`). Lalka dostaje listę zdarzeń na słowach
   lektora: `idzie`, `siada`, `wstaje`, `siega`, `bierze`, `podaje`, `kladzie`, `wskazuje`, `telefon`, `pisze`, `pije`,
   `niesie`, `macha`, `uscisk`, `mina`, `mowi`. Zdarzenie samo liczy cel dłoni w zasięgu ręki, przygotowanie,
   przestrzał i osiadanie (Wytyczne 1.37), przepięcie rzeczy z blatu do dłoni i z dłoni do dłoni. Oddech, ciężar,
   skinienia i mrugnięcia robi rig — w ujęciu się ich nie pisze. Klatki kluczowe wartości: `tor(t, (t0, a), (t1, b), …)`.
3. **Kamera z kadru** (`kadr("Z", na="Jensen")`). Plany kamery z rozpiski (PP, PŚ, PO, Z, D) liczy się z położenia
   aktora albo rzeczy w tej klatce, a cięcia na słowach zapisuje się jak w `plany`. Liczb kamery nie stroi się na oko.
4. **Plik na miejsce** (`output/<film>/miejsca/<miejsce>.py`): opis dekoracji, rekwizyty-bohaterowie i wszystkie ujęcia
   w tym miejscu, 300–600 linijek. Pracuje się na jednym małym pliku; `render.py` zbiera ujęcia ze wszystkich miejsc.
5. **Kontrole przed oglądaniem.** Najpierw kontrola układu w każdej klatce (zasięg dłoni, kontakt, rzecz na blacie, strefy
   bezpieczne, twarz odsłonięta, rekwizyt z kwestii w kadrze), potem **jeden** arkusz stykowy miejsca (4 klatki na ujęcie,
   połowa rozdzielczości). Ogląda się tylko to, czego kontrola nie umie ocenić: grę, czytelność, nastrój.
6. **Plan miejsc z góry.** Przed rysowaniem jedna tabela: miejsce → paleta, ściana, podłoga, meble, rekwizyt-bohater,
   obsada, ujęcia. Reżyser zatwierdza ją raz (zmiana w tabeli kosztuje minutę, zmiana po narysowaniu — sesję).
   W tabeli od razu są **plenery** (od 13.12.2026): co najmniej 15 % ujęć na zewnątrz i plener w każdym oknie 2 minut
   (Rytm 7). Plener składa się z klocków plenerowych (`niebo`, `fasada` z oknami i drzwiami, `ulica`, `latarnia`,
   `drzewo`, `sylwetka`, `przechodnie`, `pierwszy_plan`, `wnetrza_okien`, `ramy_okien`) — w NVIDII sześć plenerów
   (ulica pod Segą, sklep z kolejką, ekran NASDAQ w deszczu, dom Alexa w śniegu, dziedziniec Stanforda, biurowiec
   o zmierzchu) powstało po 150–250 linijek na miejsce.

## Budżet pracy (żeby nie przepalać sesji)

- Plików nie czyta się w całości: `grep` po nazwie i fragment `sed -n`. Duże arkusze obrazów zmniejsza się do ok. 1100 px.
- Ujęcia rysuje się miejscami, nie po jednym: jeden arkusz stykowy i jeden commit na miejsce.
- Nie rysuje się od nowa tego, co się nie zmieniło (podgląd na żywo w Studio odświeża sam).
- Praca równoległa: kiedy klocki i aktor są gotowe, dwa akty mogą iść w dwóch sesjach naraz (osobne pliki miejsc, bez
  konfliktów). To skraca czas, ale nie zużycie — o tym decyduje reżyser.

## Pilot: NVIDIA (od 10.12.2026)

Kolejność: rig (1.36–1.37) → klocki i aktor → plan miejsc → prolog → akty I–IV. Po każdym akcie dopisuje się tu liczby:
linijki na ujęcie, czas na miejsce, ile poprawek wyłapała kontrola, a ile reżyser.

### Wynik pilota (11.12.2026)

| Miara | Buffett | NVIDIA (szybka pracownia) |
|---|---|---|
| Ujęcia rysowane kodem | 60 | 64 (+5 zapowiedzi z klatek innych ujęć) |
| Kod tylko tego filmu (ujęcia, dekoracje, wycinki, sceny) | ok. 22 700 linijek | ok. 9 600 linijek (miejsca 7 300, lalki `zestaw_nv.py` 1 600, wspólne 700) — o 58 % mniej |
| Linijek na ujęcie (z dekoracją) | ok. 380 | ok. 150 |
| Największy plik, który trzeba czytać przy poprawce | 5 231 (`ujecia_a.py`) | 443 (`miejsca/tatuaz.py`); miejsce ma zwykle 200–350 |
| Własne klocki filmu (rekwizyty-bohaterowie, szyldy) | — (wszystko ręcznie, 658 funkcji) | 204, średnio 7 na miejsce; meble, ściany, okna, podłogi z `klocki.py` |
| Błędy układu, ciągłości i ruchu przy oddaniu reżyserowi | wyłapywane na podglądzie | 0 / 0 / 0 we wszystkich 64 ujęciach (kontrola przed obejrzeniem; ruch dopiero po drugiej rundzie — patrz pułapki) |

Kontrola układu złapała przed oglądaniem m.in.: telefon i kołyszący się okrzyk zasłaniające twarz, dłoń tatuażysty
za krótką do wózka, ręce analityków poza zasięgiem kartki, tabliczkę obracającą się przez twarz. Kontrola ciągłości:
wejścia na cięciu (maklerzy, dorosłe dzieci) i przemiany stroju (okulary, podwinięty rękaw, usta „O”).

### Drugi film: Nintendo (od 21.12.2026)

- Układ sceny i lalka są już wspólne: `output/pracownia/uklad.py` i `lalka.py`. Film dopisuje tylko cienkie nakładki
  (`uklad_nt.py`, `zestaw_nt.py`), nie kopiuje silnika.
- Klocek jest pamiętany pod **własnym** kodem. Gdy rysuje go inny klocek (rząd automatów złożony z automatów), zmiana środka
  nie odświeża całości: trzeba podnieść `seed` klocka zewnętrznego.
- `KL.sklej` wołane w środku ujęcia robi nowy obraz w każdej klatce: podgląd na żywo dostał 1245 wycinków zamiast 61. Każdy
  arkusz, także płomyk czy kontrolka, idzie przez `@KL.klocek` (w filmie o Nintendo: `W.arkusz`).
- Rzecz, o której mówi lektor, ma być rozpoznawalna po samej sylwetce, na małym arkuszu i bez napisu. Automat od samego tyłu
  wyglądał jak szafka szatniowa, a wystarczyło pokazać jego bok z drążkiem.

### Pułapki znalezione w pilocie (sprawdzić, zanim się rysuje)

- Ręka tylna liczy się przed przednią: cel tylnej dłoni na ciele przedniej ręki trzeba policzyć z kąta (jak w `uklad.py`),
  bo `szk["przod"]` jeszcze nie istnieje.
- `@KL.klocek` zapamiętuje tylko obraz: klocek mebla z powierzchniami to `_klocek()` (obraz) i zwykła funkcja, która
  zwraca `(obraz, {"blat": …})`.
- `KL.widok(…, "parking")` ma ziemię na 78 % wysokości: przy niskim oknie widać samo niebo — wysokość widoku dobiera się
  do okna.
- Siedzący bez nóg potrzebuje przodu siedziska przed biodrami (loża, stół albo siedzisko z podnóżkiem jak w fotelu
  tatuażysty); fotel stojący za lalką nie wystarczy — lalka wygląda, jakby stała.
- Okrzyk wisi na nitce i się kołysze: co najmniej 70 px od twarzy w poziomie.
- `A.chod` zwraca też `lean`: dodatkowe pochylenie dopisuje się do słownika (`ch["lean"] += …`), nie jako drugi argument.
- Wariant miejsca (dzień/noc, rok) to parametr sceny w tym samym pliku, nie nowe miejsce (autostrada `noc`, sega,
  giełda `rok=2024`, Denny's `dzien`).
- **Kontrola ruchu przy każdym miejscu, nie na końcu.** W pilocie `kontrola_ruchu.py` poszła dopiero na cały film
  i 40 z 64 ujęć nie przeszło zasady 1.35 (pierwsza zmiana w kadrze po 0,6–10 s): akcja ruszała dopiero na pierwszym
  słowie, a ruch lalki czy małego rekwizytu (do ok. 1 % pikseli na klatkę) to za mało, żeby kadr „żył” od pierwszej
  klatki. Poprawka kosztowała osobną rundę. Teraz: kontrola ruchu ujęć miejsca razem z kontrolą układu (punkt 3
  przepisu niżej).
- Otwarcie ujęcia: czynność od pierwszej klatki (postać już idzie, rzecz już leci, ręka już sięga — `A.chod` i `A.siega`
  z chwilami ujemnymi) i kamera, która ją prowadzi: `A.kadr(…, wejscie=(dx, dy, czas))` — kamera zaczyna przesunięta
  i dochodzi do kadru, najszybciej w pierwszej klatce; kierunek za pierwszą akcją albo ciągnie ruch kamery z końca
  poprzedniego ujęcia. Zwykle 40–120 px w 0,8–1,1 s (w zbliżeniu i detalu mniej).
- Przy przesuniętej kamerze widać więcej kulis: postać, która wchodzi później, nie może czekać w kadrze (studenci
  w `hinton_studenci` stali widoczni przy prawej krawędzi) — start trasy dalej za kadrem albo mniejsze `wejscie`.

### Przepis na następny film

1. Karta, scenariusz z przeglądem faktów (decyzja w księdze), rozpiska — jak dotąd.
2. Plan miejsc (zasada 6) — zatwierdza reżyser.
3. Na każde miejsce: plik `miejsca/<miejsce>.py` = `scena()` z klocków + rekwizyty-bohaterowie + ujęcia; jeden arkusz
   klatek (6–8 klatek 640 × 360), kontrola układu `--krok 1`, kontrola ruchu (`kontrola_ruchu.py klucze`: pierwsza
   zmiana ≤ 0,5 s), kontrola ciągłości z sąsiadami, dźwięk w `efekty.py`
   zsynchronizowany z `sl(...)`, opis ujęcia w `dane.py` zgodny z tym, co narysowane; commit na miejsce.
4. Po akcie: wpis w dzienniku i recenzja (kolejka do Studio, gdy API nieosiągalne).
5. Na koniec: pełne kontrole (układ, ciągłość, księga, scenografia, `render.py kontrola`), rozpiska, plan miejsc.

