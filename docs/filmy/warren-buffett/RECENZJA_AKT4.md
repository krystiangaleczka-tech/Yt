# Recenzja: akt 4 „The Oracle” — film o Warrenie Buffetcie

**Status: robocza, do zatwierdzenia przez reżysera.** Miejsce docelowe: Continuity Editor → Recenzje (Podręcznik,
rozdział 5). Studio działa na komputerze reżysera, a sesja w chmurze nie ma do niego dostępu, więc recenzja i wpis do
dziennika (niżej) czekają tutaj na przeniesienie.

- **Zakres:** jednostka 4 (akt 4: `geico96`–`obraczki`), 6:03.7–7:32.1, 15 ujęć — wszystkie narysowane: 14 nowych
  i poprawione `najbogatszy_b` (narysowane razem z prologiem, bo z niego jest migawka `zap_dom`).
- **Zapowiedź:** ożyła ostatnia migawka, `zap_kula` (z `zbocze`, chwila »really« + 0,3 s): śnieżka toczy się w dół
  i mija młyn i beczkę. Żyje 10 z 10. Moment wycinka jest taki sam jak w rozpisce, nie zmieniałem go; obejrzałem go.
- **Wersja:** gałąź `claude/tech-company-video-strategy-m2vv29`, stan z 10.12.2026 (rozpiska 86 ujęć, 7:32.1).

| Punkt | Wynik |
|---|---|
| **Scenariusz** | Ujęcia opowiadają kwestie lektora po kolei: GEICO w całości (1996) przez te same drzwi co w 1951, „Wyrocznia z Omaha”, tysiące ludzi co wiosnę i godziny pytań, przyrzeczenie majątku na cele dobroczynne (2006) i „jeden procent” dla rodziny, Forbes i najbogatszy człowiek świata (2008), został w tym samym domu, śmierć Mungera (2023) i „architekt Berkshire”, przekazanie stanowiska Gregowi Abelowi (1.01.2026), śmierć Warrena (1.12.2026, 96 lat), śnieżka i długie zbocze, dom jako trzecia najlepsza inwestycja i obrączki. Nic z rozpiski nie wypadło; odstępstwa niżej. |
| **Chronologia** | „Washington, 1996”: drzwi GEICO latem → hala zgromadzenia (bez daty, „co wiosnę”) → „2006”: gabinet w Omaha zimą → „2008”: dom nocą → „2023”: pusta hala → „1.01.2026”: gabinet w Nowy Rok → pusta scena teatru (bez daty) → zbocze zimą (wspomnienie, chłopiec z 1936) → dom zimą 2026 o zmierzchu. Kolejność i lata zgadzają się z kwestiami. |
| **Beaty** | Każdy beat ma przyczynę i skutek: drzwi, które woźny otworzył studentowi, w 1996 otwierają się na oścież, a ten sam woźny rozwija przed nim dywan → dywan przechodzi w czerwony chodnik do stołu na scenie → hala zapełnia się falami głów → odpowiedź na »Why?« z haka: stosy akcji wyjeżdżają z gabinetu, zostaje malutki stosik „1%” → najbogatszy, a dom ten sam; rezydencje rosną, on zabiera magazyn i zamyka drzwi → pożegnania: fotel Mungera w snopie, dłoń na oparciu, klucze dla następcy, pusta scena i papierowy śnieg → ten śnieg przechodzi w śnieg na zboczu, śnieżka rośnie i toczy się przez dekoracje całego filmu aż pod dom → „#3”, lampa w oknie, obrączki. Trzy ujęcia POWAGI (`krzeslo`, `architekt`, `smierc`) są bez gagu. |
| **Tempo** | Długości z rozpiski, bez zmian: od 3,0 s (`obraczki`) do 8,6 s (`przekazanie`), akt 4: 88,4 s. Kontrola ruchu (Wytyczne 1.35) dla 15 ujęć aktu: 0 błędów, 1 uwaga (`zbocze`: ostatnia ćwiartka ma 5,3 razy więcej ruchu niż pierwsza — kula przyspiesza w dół stoku, tak ma być; zostawiam). Akcja zaczyna się najpóźniej po 0,42 s (`zbocze`), w 12 ujęciach aktu po 0,08 s. Stary błąd w `najbogatszy_b` poprawiony: limuzyna jedzie od 1. klatki. Cały film: 0 błędów, 2 uwagi (`pani_b`, `zbocze`). |
| **Narracja** | Lektor dopowiada lata, wiek i nazwiska (GEICO, Oracle of Omaha, Forbes, Charlie Munger, Greg Abel). Puenty są krótkie: „He stayed put.”, „Wedding rings.”. Cisza jest w gagach po kwestiach: woźny salutuje miotłą, kapsel w okulary Mungera, cola w szufladzie, fajerwerki u sąsiadów i gaśnie jego okno, cola i jedna czekoladka na drogę. Lektor mówi w 100% ujęć — uwaga wagi 1, przyjęta świadomie (decyzja D4). |
| **Ciągłość** | Kontrola księgi (`kontrola_ksiegi.py`, ta sama co POST /continuity/check), cały film: waga 3/2/1 = 0/0/4, wszystkie cztery uwagi wagi 1 to „lektor w 100% ujęć” (D4). Zwroty wspólne z innymi filmami kanału: brak. Zwrot „at ninety five” powtarza się w `naprzeciwko` i `przekazanie` — tak jest w tekście, nie zmieniałem go. Kontrola ciągłości klatek (`kontrola_ciaglosci.py`), cały film: 0 błędów. Historia się nie zmieniła, więc nie ma nowej decyzji w księdze. |
| **Pary cięć** | Na cięciach „ciąg” (`tysiace`, `jeden_procent`, `zostal`, `architekt`, `zbocze`, `obraczki`) kontrola porównuje lalki w ostatniej klatce n−1 i pierwszej klatce n: 0 błędów. Na cięciach „skok” jest łącznik zapisany w rozpisce: data na nitce („Washington, 1996”, „2006”, „2008”, „2023”, „1.01.2026”), czerwony dywan → czerwony chodnik w hali, papierowy śnieg z rusztu → śnieg na zboczu, śnieżka wtaczająca się pod dom z lewej (na zboczu toczyła się w prawo). Do `WEJSCIA_W_UJECIU` dopisałem: tragarza (`rozdaje_b`), Warrena (`zostal`, `b_koniec`) i Grega Abla (`przekazanie`) — każdy z nich wchodzi w kadr na oczach widza. |
| **Kadr** | Wytyczne 3: kontrola układu w każdej klatce (`kontrola_ukladu.md`): cały film 0 błędów; w akcie 4 kontrole mają 12 ujęć, a `najbogatszy_b`, `krzeslo` i `smierc` nie mają ani lalek, ani rzeczy w dłoniach, więc nie ma w nich czego sprawdzać (tak ma być). `scripts/kontrola_ujec.py` (koniec świata, gasnące elementy) dla wszystkich 15 ujęć aktu (w kilku partiach): 0 problemów; ostatni arkusz klatek (`geico96`, `oracle`, `tysiace`) obejrzany. Podpis „Greg Abel”; tabliczki „ORACLE OF OMAHA”, „NOTHING TO ADD.”, „1%”, „#3”. **Dźwięku jeszcze nie ma** — punkt otwarty. |
| **Scenografia** | 8 dekoracji w 88 s, każda z własną paletą: drzwi GEICO latem, hala zgromadzenia (miodowe trybuny, śliwkowa kotara), gabinet w Omaha zimą (i w Nowy Rok), dom nocą 2008, pusta hala w półmroku ze snopem reflektora, pusta scena teatru (ciemne tło, czarne kulisy z jasnymi krawędziami), zbocze w zimowym słońcu (bladoniebieskie niebo, biel, ciemne świerki, ceglane dekoracje filmu) i dom zimą o zmierzchu (granatowe niebo, śnieg w niebieskim cieniu, ciepłe okna i latarnie). Kontrola scenografii (`kontrola_scenografii.py`): w każdym oknie 2 minut co najmniej 8 dekoracji, okien poniżej minimum brak. Uwaga o samym narzędziu: `oracle`, `tysiace`, `krzeslo`, `architekt`, `smierc`, `kula`, `zbocze`, `b_koniec` i `obraczki` mają „?”, bo dekorację stawia funkcja pomocnicza, a narzędzie czyta tylko wywołania wprost w ujęciu. Dlatego podaje „najdłużej jedna dekoracja: 25,9 s od 7:06.2”, a to trzy różne dekoracje (scena teatru, zbocze, dom). Na wynik okien to nie wpływa. |

## Odstępstwa od rozpiski (do oceny reżysera)

Wszystkie wynikają z zasady „akcja od 1. klatki” (Wytyczne 1.35), z kontroli albo z umowności teatru papierowego. Treść
kwestii, kolejność i długości ujęć się nie zmieniły.

**Wyrocznia**

- `geico96`: zawieszka „Washington, 1996”; pod progiem leży zwinięty dywan, woźny trąca go miotłą i rolka rozwija się
  do stóp Warrena; w gagu Warren kiwa woźnemu głową.
- `oracle`: Munger siedzi przy stole od początku; Warren wchodzi z lewej po chodniku i siada obok niego.
- `tysiace`: w gagu przed Warrenem stoi rząd pustych butelek; kapsel spada na obrus, a Munger mruga i marszczy brwi.

**Majątek i dom**

- `rozdaje_b`: Warren na początku pisze na stojąco i siada przy »2006«; podpisuje list „PLEDGE”. Wózki ze stosami akcji
  wyciąga przez drzwi tragarz (rozpiska: „odjeżdżają na wózkach”; rzeczy nie ruszają się same, Wytyczne 1.6), a Warren
  macha im piórem.
- `jeden_procent`: stosik ma etykietę „1%” i colę na wierzchu; w gagu Warren najpierw się rozgląda, a dopiero potem
  chowa colę do szuflady.
- `najbogatszy_b` (poprawka): limuzyna jedzie od 1. klatki, nocne niebo sięga nad kadr.
- `zostal`: po fajerwerkach gasną po kolei wszystkie okna domu, okno z telewizorem ostatnie (rozpiska: „w jego oknie
  gaśnie światło”).

**Pożegnania**

- `krzeslo`: krzesło przy stole to fotel Mungera z hali; tabliczka „NO.” leży na siedzisku odwrócona tyłem (szara
  tektura i trzonek); w snopie opadają pyłki.
- `architekt`: Warren wchodzi z półmroku; po kwestii zamyka oczy.
- `przekazanie`: Warren zarzuca płaszcz na ramię; Greg Abel staje w progu, a potem robi krok w pokój po klucze i unosi
  je; nad miastem wybuchają trzy obłoki konfetti.
- `smierc`: na ruszcie wiszą dwa worki ze śniegiem (jeden był podobny do lampy); reflektor lekko migocze; kulisy są
  czarne z jasnymi krawędziami.

**Śnieżka i dom**

- `kula`: chłopiec od 1. klatki rozciera zmarznięte rękawiczki (wcześniej pierwszy ruch był po 1,08 s); przy
  »once said« pochyla się i nabiera śniegu, lepi małą kulkę; po cięciu »snowball« kula rośnie mu w dłoniach. Nowy
  wariant lalki: W1 w zimowym płaszczyku z czerwonymi rękawiczkami.
- `zbocze`: zanim chuchnie w rękawiczki, chłopiec kładzie śnieżkę na śniegu (potrzebuje obu rąk); para z ust to dwa
  obłoczki. Przy »wet snow« pcha kulę po płaskim szczycie do krawędzi, tam kula sama rusza w dół. Dekoracje filmu
  (sklep dziadka, młyn, beczka, salon meblowy) stoją wzdłuż stoku jak papierowe makiety, a nie w tle — kula mija je
  z bliska i na końcu jest od nich większa. Za kulą zostaje wciśnięty w śnieg ślad, coraz szerszy.
- `b_koniec`: na początku zapalają się latarnie (zmierzch; akcja od 1. klatki). Śnieżka staje na trawniku z lewej
  od drzwi, a tabliczka „#3” spada z góry i wbija się palikiem w śnieg. **Przy »ever made« dodałem cięcie na plan
  okna** — w planie ogólnym Warren w oknie miałby kilka pikseli. Warren wchodzi do okna z lewej, zza ściany (z prawej
  za oknem jest już niebo nad gankiem), siada i odwraca się w stronę trawnika.
- `obraczki`: kamera od 1. klatki dojeżdża do okna; obrączki leżą na parapecie tuż obok jego dłoni; błyskają jedna po
  drugiej (poświata i czteroramienna gwiazdka).

## Wpis do dziennika pracy (do przeniesienia: POST /api/projects/{id}/flow/log)

- **Co:** narysowany akt 4 (14 nowych ujęć, `geico96`–`obraczki`, i poprawka `najbogatszy_b`)
  w `output/warren-buffett/ujecia_b.py`; nowe dekoracje i rekwizyty w `scena.py` i `zestaw_wb.py` (m.in. hala
  zgromadzenia, gabinet zimą, pusta hala, pusta scena teatru z workami śniegu, zbocze ze świerkami, dom zimą o zmierzchu
  ze śniegiem na dachu, chłopiec W1 w zimowym płaszczyku, Greg Abel, płaszcz na kołku, konfetti, śnieżka, rękawiczki,
  obrączki).
- **Dlaczego:** reżyser 8.12.2026: „kontynuuj tworzenie”; 10.12.2026: „kontynuuj rysowanie ujęć”.
- **Pliki:** `output/warren-buffett/ujecia_b.py`, `scena.py`, `zestaw_wb.py`, `docs/filmy/warren-buffett/ujecia/dane.py`
  (wejścia: tragarz, Warren w `zostal` i `b_koniec`, Greg Abel), `docs/filmy/warren-buffett/RECENZJA_AKT4.md`,
  raporty kontroli w `docs/filmy/warren-buffett/`.
- **Wynik kontroli:** układ: 0 błędów. Ruch w akcie 4: 0 błędów, 1 uwaga (`zbocze`); cały film: 0 błędów, 2 uwagi.
  Ciągłość klatek: 0 błędów. Księga: waga 3/2/1 = 0/0/4 (wszystkie uwagi wagi 1 to D4). `kontrola_ujec` dla
  aktu 4: 0 problemów. Scenografia: okien poniżej minimum brak.

## Otwarte

1. **Okno w arkuszu domu — pytanie do reżysera.** W arkuszu domu (`zestaw_wb.dom_wb`) okno parteru z prawej
   (`DOM_WB_OKNO`, to, w którym stoi Warren) zachodzi na trzecie okno piętra. Widać to w zwiastunie, prologu, akcie 1,
   `najbogatszy_b`, `zostal`, a najbardziej w planie okna w `b_koniec` i w `obraczki`. Arkusza nie ruszałem, bo
   zmienia wszystkie ujęcia z domem — czekam na decyzję. W `b_koniec` tylko mój śnieg na parapecie górnego okna jest
   przycięty, żeby nie przecinał okna z lampą.
2. Dźwięk aktu (efekty na zdarzeniach) — jeszcze nie ma.
3. Recenzje aktów 1–4 oraz wpisy do dziennika trzeba przenieść do Studio, kiedy będzie dostępne.
