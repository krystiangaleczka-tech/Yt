# Recenzja: akt 2 „Graham's Student” — film o Warrenie Buffetcie

**Status: robocza, do zatwierdzenia przez reżysera.** Miejsce docelowe: Continuity Editor → Recenzje (Podręcznik,
rozdział 5). Studio działa na komputerze reżysera, a sesja w chmurze nie ma do niego dostępu, więc recenzja i wpis do
dziennika (niżej) czekają tutaj na przeniesienie.

- **Zakres:** jednostka 2 (akt 2: `graham`–`tonie`), 2:10.3–4:26.3, 23 ujęcia — wszystkie narysowane.
- **Zapowiedź:** ożyły dwie kolejne migawki: `zap_dluto` (z `dluto`) i `zap_hak` (z `przejecie`). Żyje 6 z 10; pozostałe
  4 ożyją z aktami 3–4. Momenty wycinków są takie same jak w rozpisce, nie zmieniałem ich.
- **Wersja:** gałąź `claude/tech-company-video-strategy-m2vv29`, stan z 9.12.2026 (rozpiska 86 ujęć, 7:32.1).

| Punkt | Wynik |
|---|---|
| **Scenariusz** | Ujęcia opowiadają kwestie lektora po kolei: dolar za 40 centów i margines bezpieczeństwa, sobota 1951 r. w Waszyngtonie, zamknięte drzwi GEICO, woźny, cztery godziny z jedynym dyrektorem w pracy, praca u Grahama za darmo i odmowa („overvalued”), kurs wystąpień za 100 $, jedyny dyplom na ścianie, spółka w 1956 r. i jego 100 $, dom w 1958 r., niedopałki i młyn Berkshire w 1962 r., Stanton i 11,50 $, list z 11 3/8 $, ósemka dolara, złość, przejęcie i zwolnienie prezesa, „błąd za 200 miliardów”, pytanie, dlaczego młyn go nie zatopił. Nic z rozpiski nie wypadło; odstępstwa niżej. |
| **Chronologia** | Columbia (1950–51) → „Washington, 1951”: drzwi GEICO → szóste piętro tego samego budynku (zmrok) → „New York, 1951”: gabinet Grahama → „Omaha, 1952”: kurs wystąpień → małe biuro w Omaha (kalendarz „1952”) → salon, 1956 → dom, 1958 → „New Bedford, 1962”: brama młyna → gabinet prezesa, 1964 → biuro w Omaha (kalendarz „1964” na „1952”) → równolegle gabinet prezesa → znów Omaha → przejęcie w gabinecie (1965) → „Decades later”: kalendarz zrzuca kartki 1965 → 2010 (rok wywiadu o „błędzie za 200 miliardów”). Kolejność i lata zgadzają się z kwestiami. |
| **Beaty** | Każdy beat ma przyczynę i skutek: lekcja Grahama → sobota w GEICO → zamknięte drzwi → woźny → cztery godziny (zasiew pod `geico96` w akcie 4). Prośba o pracę → odmowa → powrót do Omaha → strach przed mówieniem → kurs → dyplom. Spółka → dom. Niedopałki → młyn → umowa za 11,50 $ → list z 11 3/8 $ → dłuto → złość (czajnik zasiany w `list`, gwiżdże w `wscieklosc`) → przejęcie → koszt tej złości → pytanie na pętlę 2, które otwiera akt 3. |
| **Tempo** | Długości z rozpiski, bez zmian: od 3,3 s (`wscieklosc`) do 8,4 s (`geico_drzwi`), akt 2: 136,0 s. Kontrola ruchu (Wytyczne 1.35) dla 23 ujęć aktu: 0 błędów, 0 uwag — akcja od 1. klatki. W całym filmie zostaje 1 stary błąd, w `najbogatszy_b` z aktu 4 (ruch od 0,75 s; do poprawy z aktem 4). |
| **Narracja** | Lektor dopowiada liczby, lata i nazwiska (Graham, GEICO, Berkshire Hathaway, Stanton). Puenty są krótkie: „Graham said no.”, „The door was locked.”, „It made Buffett mad.”. Cisza jest w gagach po kwestiach: kartka „CLOSED”, pieczątka „OVERVALUED”, palce jak wachlarz, czajnik, żółw spod tabliczki. Lektor mówi w 100% ujęć — uwaga wagi 1, przyjęta świadomie (decyzja D4). `tonie` jest poważne, bez gagu: to pętla 2. |
| **Ciągłość** | Kontrola księgi (`kontrola_ksiegi.py`, ta sama co POST /continuity/check), cały film: waga 3/2/1 = 0/0/4, wszystkie cztery uwagi wagi 1 to „lektor w 100% ujęć” (D4). Zwroty wspólne z innymi filmami kanału: brak. Kontrola ciągłości klatek (`kontrola_ciaglosci.py`), cały film: 0 błędów. Historia się nie zmieniła, więc nie ma nowej decyzji w księdze. |
| **Pary cięć** | Na cięciach „ciąg” kontrola porównuje lalki w ostatniej klatce n−1 i pierwszej klatce n: 0 błędów. Na cięciach „skok” zapisany jest łącznik (data, drzwi, kierunek koperty, dym komina → dym cygara, moneta z wycięciem). |
| **Kadr** | Wytyczne 3: kontrola układu w każdej klatce (`kontrola_ukladu.md`): 0 błędów. Sprawdzone są wszystkie narysowane ujęcia, w których jest coś do sprawdzenia (ręce, rzeczy w dłoniach, rzędy, kontakty). Sześć ujęć nie ma niczego takiego, więc nie trafia do raportu: `b_dom`, `b_sniadanie`, `b_why`, `gazety`, `geico_drzwi`, `najbogatszy_b`. Tak samo było w akcie 1. `scripts/kontrola_ujec.py` (koniec świata, gasnące elementy): akty 1–2 bez uwag. Są tylko uwagi „pusta krawędź kadru (góra)” w ujęciu 77, `najbogatszy_b` z aktu 4 (399,97–400,47 s). Poprawię je razem z błędem ruchu tego ujęcia, kiedy będę rysował akt 4. Postacie, które lektor nazywa, mają podpis albo plakietkę: „Benjamin Graham” (plakietka na biurku; podpis był w akcie 1), „GEICO executive”, „Seabury Stanton”. Woźny bez podpisu (lektor mówi tylko „a janitor”). **Dźwięku jeszcze nie ma** — punkt otwarty. |
| **Scenografia** | 10 dekoracji w akcie (sala Columbii, ulica przed GEICO, szóste piętro, gabinet Grahama, sala kursu, biuro w Omaha, salon, dom w dzień, brama młyna, gabinet prezesa), każda z własną paletą i wnętrzem. Ostatnie 45 s aktu (3:41.8–4:26.3) to na zmianę gabinet prezesa i biuro w Omaha, tak jak w rozpisce. Kontrola scenografii (`kontrola_scenografii.py`) zgłasza okna od 3:50 — obejmują nienarysowany akt 3, więc wynik wróci po akcie 3. |

## Odstępstwa od rozpiski (do oceny reżysera)

Wszystkie wynikają z zasady „akcja od 1. klatki” (Wytyczne 1.35), z kontroli albo z umowności teatru papierowego. Treść
kwestii, kolejność i długości ujęć się nie zmieniły.

**Columbia i GEICO**

- `graham`: pierwsza akcja to Graham idący na katedrę (student opuszcza rękę); czterdzieści centów leży na półce
  tablicy; przy »leave« Graham pokazuje równanie dłonią i wskazuje kredą most; w gagu ciężarówka na moście podskakuje.
- `geico_drzwi`: kamera jedzie za gazetą niesioną przez wiatr; student wchodzi już w planie »train«; zawieszka z datą
  wisi nad fasadą.
- `zamkniete`: kartka „CLOSED” zjeżdża obok nosa, student mruga.
- `wozny`: walenie w drzwi od 1. klatki, kamera drga; woźny wygląda znad kartki, miotła na progu; drzwi zamykają się za
  nimi.
- `szoste_pietro`: nadświetle „GEICO · 6” jako łącznik (ten sam budynek, szóste piętro); podpis „GEICO executive”
  (Wytyczne 1.15); dyrektor odkłada ołówek i unosi brwi, przesuwa dwie kartki, a student przyciąga wykres; dyrektor
  zapala lampkę; »four hours« zaczyna się od zbliżenia zegara z oknem, potem kamera odjeżdża na cały pokój; woźny śpi
  oparty o kij miotły („Z”); dyrektor ma podwinięte rękawy.

**Graham, kurs, dyplom**

- `za_darmo`: Graham czyta gazetę i kładzie ją płasko; na biurku plakietka „BENJAMIN GRAHAM”, na ścianie oprawiony akt
  akcji i popiersie (Graham lubił klasyków); student wchodzi z kartką; Graham pochyla się nad nią i unosi brwi; biret
  zsunięty na tył głowy.
- `odmowa`: Graham sięga po kartkę od 1. klatki i kręci głową; kamera najeżdża od 1. klatki i szarpie się za kartką;
  student wzrusza ramionami; pieczątka spada na nitce (ta sama co w „podatki” w akcie 1); auto za oknem jedzie dalej.
- `carnegie`: transparent „PUBLIC SPEAKING · EVENING COURSE” zamiast nazwy firmy (Dale Carnegie to marka); zegar 7:32,
  okna wieczorem; słuchacz ziewa, przeciąga się, drzemie i budzi się; kaszle łysy słuchacz (zamiast „z sali dochodzi
  kaszel”); Warren chowa się w przysiadzie za mównicą i zerka znad pulpitu, a kiedy banknot ląduje, powoli wstaje; gag
  w nowym planie sali.
- `dyplom`: Warren stoi przy biurku od 1. klatki i patrzy w górę, jak kartka układa się w pustej ramie; gwóźdź wlatuje
  z lewej; kartka zmienia się w dyplom przy błysku; rama przekrzywia się i kołysze; dyplomy uczelni mają napisy
  „NEBRASKA” i „COLUMBIA”, Warren zasuwa szufladę najpierw dłonią; w biurze drzwi ze szparą na listy i kalendarz „1952”
  (zasiew pod `list`).

**Spółka i dom**

- `spolka`: kamera od 1. klatki wjeżdża do salonu; wspólnicy według historycznego składu (Peterson z matką, Wood, Monen,
  teść Thompson stoi, ciotka w fotelu); przyjaciele pchają koperty po blacie, rodzina rzuca je jak karty; lampa
  z wysięgnikiem kołysze kloszem i światłem; Warren idzie za krzesłami.
- `sto_dolarow`: portfel z kieszeni marynarki; banknot zsuwa się w prawo i przechyla przez krawędź stosu, Warren łapie go
  przednią dłonią i przyklepuje dwa razy; matka przyjaciela i szwagier unoszą brwi.
- `dom_b`: sąsiednie domy to parterowe domki z lat 50., bez latarni; błękitne auto z kremowym dachem parkuje na prawo od
  ścieżki, rodzina wysiada drugą stroną; żona i dzieci niosą lampę i kartony, Warren nie nosi — zostaje przy aucie
  i liczy na serwetce na dachu; dzieci rzucają kartony na ścieżkę i biegną do huśtawki; synka Petera (ur. 1958) nie ma;
  żona z lampą zatrzymuje się na ścieżce i odwraca.
- `cena_znasz`: kamera szarpnięciem doskakuje do Warrena; tabliczka „$31,500” spada z góry w tym samym miejscu, w którym
  w haku się wychylała; żona wraca ścieżką do auta; serwetka zmienia się w klucze, ołówek upada na dach auta (wejście
  i wyjście w zapisie ciągłości poprawione).

**Młyn i gabinet prezesa**

- `berkshire`: bela płótna stacza się i rozwija pas materiału; z przekrzywionego szyldu spada śruba; Warren liczy na
  wydłużonych palcach.
- `niedopalek`: niedopałek tli się u stóp Warrena od 1. klatki, Warren dostrzega smużkę dymu.
- `stanton`: Warren kaszle od dymu cygara, prezes puszcza kółko dymu; wentylator stoi na biurku (nie na suficie); Warren
  w kapeluszu w gabinecie.
- `umowa`: tabliczka „$11.50” spada z góry (zamiast „staje na biurku”), Warren w nią stuka; prezes wstaje zza wysokiego
  biurka.
- `list`: maszyna do pisania przesunięta; Warren pisze na stojąco; koperta ląduje przy klawiszach; kalendarz „1964”
  wisi na „1952”; list jest większy niż koperta (umowność); czajnik stoi na biurku już tutaj (zasiew pod `wscieklosc`).
- `dluto`: prezes stoi z cygarem w zębach (nie siedzi przy biurku); ósemka monety odskakuje i brzęczy na blacie; po
  kwestii klepie się po kieszonce i puszcza kółko dymu.
- `wscieklosc`: moneta (większa od koperty) wyskakuje z niej jak na sprężynie; Warren trzyma list w drugiej ręce zamiast
  brać go z biurka; moneta wypada za kadr; twarz czerwienieje (rumieniec), para bucha z uszu, czajnik gwiżdże razem z nim.
- `przejecie`: akcje najpierw wylatują z worka, potem sypią się z góry; prezes wyskakuje z fotela na prawy koniec biurka;
  klinik monety spada z góry na blat i toczy się pod ręce Warrena, a nie „pod nogi” — nogi zasłania biurko. Zapis
  ciągłości dalej mówi „klinik u jego stóp”; nie zmieniałem go.
- `m200`: od 1. klatki kamera dojeżdża do Warrena; kalendarz kończy na „2010”; tabliczka „$200,000,000,000” spłaszcza
  kapelusz, wpycha Warrena za biurko i zawisa nad blatem na sznurkach.
- `tonie`: bez gagu (pętla 2); od 1. klatki tabliczka odjeżdża w górę, a kapelusz wraca do kształtu; Warren chwilę wisi
  na krawędzi blatu, a na »under« palce się zsuwają i fotel ściąga go w dół; kadr przygasa.

## Wpis do dziennika pracy (do przeniesienia: POST /api/projects/{id}/flow/log)

- **Co:** narysowany akt 2 (23 ujęcia, `graham`–`tonie`) w `output/warren-buffett/ujecia_a.py`; nowe dekoracje i rekwizyty
  w `scena.py` i `zestaw_wb.py` (m.in. GEICO, gabinet Grahama, sala kursu, biuro w Omaha, salon, dom w dzień, młyn
  w New Bedford, gabinet prezesa, czajnik, hak, worek akcji, zrywany kalendarz, tabliczka „$200,000,000,000”);
  w `uklad.py` spłaszczony kapelusz.
- **Dlaczego:** reżyser 8.12.2026: „podoba mi się akt 1, kontynuuj tworzenie”.
- **Pliki:** `output/warren-buffett/ujecia_a.py`, `scena.py`, `zestaw_wb.py`, `uklad.py`,
  `docs/filmy/warren-buffett/RECENZJA_AKT2.md`, raporty kontroli w `docs/filmy/warren-buffett/`.
- **Wynik kontroli:** układ 0 błędów. Ruch w akcie 2: 0 błędów i 0 uwag; w całym filmie zostaje 1 stary błąd, w `najbogatszy_b` (akt 4). Ciągłość klatek: 0. Księga: waga 3/2/1 = 0/0/4, wszystkie uwagi wagi 1 to „lektor w 100% ujęć” (D4). `kontrola_ujec`: akty 1–2 bez uwag, 7 uwag w `najbogatszy_b` (akt 4). Kontrola scenografii wróci po akcie 3.

## Otwarte

1. Dźwięk aktu (efekty na zdarzeniach) — jeszcze nie ma.
2. 4 ujęcia zapowiedzi czekają na akty 3–4.
3. Kontrola scenografii wróci po narysowaniu aktu 3.
4. Recenzje aktów 1 i 2 oraz wpisy do dziennika trzeba przenieść do Studio, kiedy będzie dostępne.
