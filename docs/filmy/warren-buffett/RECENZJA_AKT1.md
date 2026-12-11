# Recenzja: prolog i akt 1 „The Boy Who Counted” — film o Warrenie Buffetcie

**Status: zatwierdzona** — reżyser 8.12.2026: „podoba mi się akt 1, kontynuuj tworzenie”; zapowiedź zostaje
w obecnej postaci, 10 migawek („mi się podoba jak teraz jest”). Miejsce docelowe: Continuity Editor → Recenzje
(Podręcznik, rozdział 5).
Studio działa na komputerze reżysera, a sesja w chmurze nie ma do niego dostępu, więc recenzja czeka tutaj na przeniesienie.

- **Zakres:** jednostka 0 (prolog: zapowiedź 10 ujęć + kurtyna `tytul`) i jednostka 1 (akt 1: hak `b_panika`–`b_why`,
  Omaha i dzieciństwo `cola`–`przyjety`), 0:00–2:10.3, 33 ujęcia. Narysowane: kurtyna, 8 ujęć haka, 14 ujęć aktu 1.
- **Zapowiedź:** jej ujęcia to wycinki późniejszych ujęć (`render.WYCINEK`). Żyją 4 z 10 (`zap_dom` z `najbogatszy_b`,
  `zap_pies` z `gazeciarz`, `zap_katapulta` z `odrzucony`, `zap_flipper` z `flipper`); 6 pokazuje planszę „do narysowania”
  i ożyje razem z ujęciami aktów 2–4, z których pochodzi.
- **Wersja:** gałąź `claude/tech-company-video-strategy-m2vv29`, stan z 8.12.2026 (rozpiska 86 ujęć, 7:32.1).

| Punkt | Wynik |
|---|---|
| **Scenariusz** | Ujęcia opowiadają kwestie lektora po kolei: krach 2008 i zakupy Buffetta, dom z 1958 r. za 31 500 $, śniadanie za 2,61 / 3,17 $, obietnica 99%, „Why?”; potem cola w wieku 6 lat, trzy akcje w wieku 11, spadek, sprzedaż z małym zyskiem i skok kursu, lekcja cierpliwości, Waszyngton, gazety przed świtem, rower odpisany od podatku w wieku 14 lat, flipper w zakładzie fryzjerskim, Harvard w wieku 19 lat, dziesięciominutowa rozmowa i odmowa, Graham na Columbii, przyjęcie. Nic z rozpiski nie wypadło; odstępstwa niżej. |
| **Chronologia** | 2008: parkiet giełdy → jazda nocą do domu → rano przed domem. Potem skok „Omaha, 1936” (ściemnienie), dalej po kolei, z datami w zawieszkach: sklep dziadka (1936) → biuro maklerskie (1942) → pociąg do Waszyngtonu („Washington, 1943”) → gazety przed świtem → kuchnia i zeznanie podatkowe (1944, 14 lat) → zakład fryzjerski → podanie na Harvard (19 lat) i rozmowa („Chicago, 1950”) → korytarz Columbii → sala Grahama. Kolejność i wiek zgadzają się z kwestiami. |
| **Beaty** | Każdy beat ma przyczynę i skutek: sześciopak → butelki po jednej → słoik monet przechodzi przez cięcie na ladę maklera → trzy akcje → spadek → sprzedaż → skok kursu bez niego → „BE PATIENT”. Ojciec w Kongresie → pociąg → trasa z gazetami → rower w zeznaniu podatkowym → flipper. Napięcie rośnie do odmowy Harvardu i rozwiązuje się przyjęciem do Grahama. |
| **Tempo** | Długości z kwestii i pauz (kontrola rytmu: 0 uwag). Ujęcia od 3,0 do 9,4 s, sąsiednie się różnią. `b_why` wydłużone o 0,6 s (2,5 → 3,1 s, Wytyczne 1.8): odjazd kamery od okna potrzebuje czasu, a obraz małego domu między rezydencjami musi postać przed ściemnieniem. Akt 1: 121,4 s. Kontrola ruchu (Wytyczne 1.35): 0 błędów, 0 uwag w 23 ujęciach — akcja od 1. klatki, nie zepchnięta pod cięcie. |
| **Narracja** | Lektor dopowiada to, czego obraz nie mówi (wiek, kwoty, miejsca, nazwisko Grahama). Puenty są krótkie: „Why?”, „Rejected.”, „He got in.”. Cisza jest w pauzach i gagach: łamie się ołówek, urzędnik zjeżdża po tablicy, Graham pyta salę. Lektor mówi w 100% ujęć — to uwaga wagi 1, przyjęta świadomie (decyzja D4). Nic nie zdradza przed czasem. Obietnica 99% z haku wraca w akcie 4. |
| **Ciągłość** | Kontrola księgi (`kontrola_ksiegi.py`, ta sama co POST /continuity/check): waga 3/2/1 = 0/0/4. Wszystkie cztery uwagi wagi 1 to „lektor w 100% ujęć” (D4). Kontrola ciągłości klatek (`kontrola_ciaglosci.py`, 33 ujęcia): 0 błędów, po poprawce cięcia `tytul` → `b_panika` (makler z naręczem przeskakiwał o 91 px). Historia się nie zmieniła, więc nie ma nowej decyzji w księdze; wydłużenie `b_why` to tylko czas akcji. |
| **Pary cięć** | Na cięciach „ciąg” kontrola porównuje lalki w ostatniej klatce n−1 i pierwszej klatce n: 0 błędów. Na cięciach „skok” zapisany jest łącznik (słoik monet, data, kierunek jazdy). Arkusze par obejrzane przy zmienionych ujęciach: `tytul`→`b_panika`, `b_zakupy`→`b_miliardy`, `b_pytanie`→`b_why`→`cola`, `cola`→`cola_butelki` (drzwi sklepu). |
| **Kadr** | Wytyczne 3: kontrola układu w każdej klatce (`kontrola_ukladu.md`): 19 ujęć z kontrolami, 0 błędów, żadna kontrola nie jest sprawdzona w zero klatek (`b_dom`, `b_sniadanie`, `b_why` i `gazety` nie mają rzeczy w dłoni ani mebli do sprawdzenia); `scripts/kontrola_ujec.py` (koniec świata, gasnące elementy) dla 33 ujęć: brak problemów. Arkusze klatek obejrzane dla każdego poprawionego ujęcia. Postacie, które lektor nazywa, mają podpis („Warren Buffett” w haku i przy chłopcu, „Benjamin Graham”). **Dźwięk: jeszcze go nie ma** (film nie ma `efekty.ZDARZENIA`) — punkt otwarty. Uwag ani markerów reżysera do tego filmu jeszcze nie ma. |

## Odstępstwa od rozpiski (do oceny reżysera)

Wszystkie wynikają z zasady „akcja od 1. klatki” (Wytyczne 1.35) albo z kontroli. Treść kwestii i kolejność ujęć się nie
zmieniły.

- `b_miliardy`: lewi maklerzy w 0,25 s odwracają się od krawędzi kadru i wyciągają kartki do Warrena. Warren pcha wózek
  od 1. klatki i zwalnia z każdym bankiem w koszu; 0,6 s przed cięciem stoi.
- `b_why`: od 1. klatki kamera łagodnie rusza ku domowi. Zbliżenie na okno jest ciaśniejsze (okno zajmuje ponad 1/3 kadru),
  twarz Warrena widać w prawej szybie, wzrusza ramionami dwa razy, „WHY?” wisi obok okna. Kamera powoli odjeżdża od 1,2 s
  i staje przed ściemnieniem. Ujęcie trwa 3,1 s zamiast 2,5 s.
- `cola`, `cola_butelki`: chłopiec i dziadek pojawiają się dopiero, kiedy drzwi sklepu się otwierają. Wcześniej stali przed
  zamkniętymi, namalowanymi drzwiami. Dziadek od 1. klatki staje w drzwiach.
- `akcje`: drabinka urzędnika wjeżdża w kadr, a kurs „38” pojawia się, kiedy urzędnik dojedzie.
  `akcje_spadek`: ścieranie kursu zaczyna się od 1. klatki.
- `akcje2`: siostra od 1. klatki zeskakuje z siedziska ławy (stała na nim i stukała w tablicę) i siada — koniec gagu
  z poprzedniego ujęcia. Pierwszy plan na tablicę, cięcie na »sold«. Makler pochyla się, gdy chłopiec oddaje
  akcje, a chłopiec podskakuje.
- `gazety`: kamera od 1. klatki jedzie z pociągiem. `gazeciarz`: rower wjeżdża od 1. klatki.
- `podatki`: od 1. klatki chłopiec wchodzi drzwiami kuchni i idzie do krzesła. Nowy plan na rower przy »bicycle«.
- `harvard`: student wchodzi drzwiami biura i siada na »nineteen«.
- `odrzucony`: zaczyna się blisko — rekruter czyta podanie. Dalej plan rozmowy (rekruter, student i zegar w kadrze).
  Student gestykuluje, a papiery opadają przed cięciem.
- `columbia`: bliższy plan; student idzie od 1. klatki.
- `przyjety`: student od 1. klatki pcha skrzydło drzwi wahadłowych. Ręka w górę idzie prosto z kolan (wcześniej przez jedną
  klatkę nie sięgała celu).
- `b_panika`: makler z naręczem biegnie dalej z miejsca, w którym skończył `tytul`, i potyka się w tym samym miejscu co
  wcześniej.

## Otwarte

1. Dźwięk aktu (efekty na zdarzeniach) — jeszcze nie ma.
2. 6 ujęć zapowiedzi czeka na ujęcia aktów 2–4.
3. Recenzję i wpis w dzienniku pracy trzeba przenieść do Studio (Continuity Editor → Recenzje i Dziennik), kiedy będzie
   dostępne.
