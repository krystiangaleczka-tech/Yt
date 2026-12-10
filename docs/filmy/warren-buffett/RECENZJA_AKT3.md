# Recenzja: akt 3 „The Machine from the Mill” — film o Warrenie Buffetcie

**Status: robocza, do zatwierdzenia przez reżysera.** Miejsce docelowe: Continuity Editor → Recenzje (Podręcznik,
rozdział 5). Studio działa na komputerze reżysera, a sesja w chmurze nie ma do niego dostępu, więc recenzja i wpis do
dziennika (niżej) czekają tutaj na przeniesienie.

- **Zakres:** jednostka 3 (akt 3: `mlyn_traci`–`kupil_tez`), 4:26.3–6:03.7, 15 ujęć — wszystkie narysowane.
- **Zapowiedź:** ożyły trzy kolejne migawki: `zap_beczka` (z `beczka`), `zap_grizzly` (z `grizzly`) i `zap_czekoladki`
  (z `czekoladki`). Żyje 9 z 10; ostatnia (`zap_kula`) ożyje z aktem 4. Momenty wycinków są takie same jak w rozpisce,
  nie zmieniałem ich. Obejrzałem je: w `zap_czekoladki` trzecia pralinka trafia do ust w drugiej połowie wycinka.
- **Wersja:** gałąź `claude/tech-company-video-strategy-m2vv29`, stan z 10.12.2026 (rozpiska 86 ujęć, 7:32.1).

| Punkt | Wynik |
|---|---|
| **Scenariusz** | Ujęcia opowiadają kwestie lektora po kolei: gotówka z tonącego młyna idzie w ubezpieczalnię (1967), float, klienci płacą dziś, a odszkodowania przychodzą po latach, Munger i koniec z niedopałkami, wspaniałe firmy po uczciwej cenie, See's za 25 mln (1972) i czekolada, która spłaca się przez dekady, udziały w Washington Post (1973), sklep pani B na uścisk dłoni (1983), grizzly z listu, zamknięcie młyna (1985), Coca-Cola (1988) i „ćwierć coli”, pani B w wieku 95 lat zakłada sklep naprzeciwko i Warren kupuje także ten. Nic z rozpiski nie wypadło; odstępstwa niżej. |
| **Chronologia** | „1967”: brama młyna jesienią → biuro ubezpieczalni w Omaha (beczka, »years later« w tym samym biurze) → restauracja z Mungerem → „1972”: fabryka See's (tabliczka lat 1972 → 2020 w gagu) → „Washington, 1973” → „Omaha, 1983”: salon pani B → ring z listu (wyobrażenie, bez daty) → „1985”: hala młyna → „1988”: gabinet w Omaha → ten sam gabinet (`cwierc`) → „Omaha, 1989”: ulica z dwoma sklepami → „1992”: ta sama ulica. Kolejność i lata zgadzają się z kwestiami. |
| **Beaty** | Każdy beat ma przyczynę i skutek: tonący młyn → worek monet do ubezpieczalni → float (beczka, z której wolno czerpać) → Munger gasi mu niedopałek (koniec z niedopałkami) → wspaniała firma po uczciwej cenie → See's → pudełka, które sypią monetami przez dekady → gazeta, którą roznosił jako chłopiec (wywołanie z aktu 1) → pani B i uścisk dłoni (drugi raz palce jak wachlarz, pierwszy w `umowa`) → grizzly → młyn zamknięty: koniec historii z aktu 2 → cola, którą sprzedawał w wieku sześciu lat (wywołanie z aktu 1, ten sam chłopiec) → pani B wraca: kłótnia, sklep naprzeciwko, Warren płaci i za karę dostaje kołem po palcach. Akt kończy się żartem; poważna pętla przychodzi dopiero w akcie 4. |
| **Tempo** | Długości z rozpiski, bez zmian: od 3,5 s (`float`) do 8,8 s (`naprzeciwko`), akt 3: 97,4 s. Kontrola ruchu (Wytyczne 1.35) dla 15 ujęć aktu: 0 błędów, 1 uwaga (`pani_b`: ostatnia ćwiartka ma 2,3 razy więcej ruchu niż pierwsza — gag z wachlarzem palców jest na końcu; zostawiam). Akcja zaczyna się przed 0,2 s w każdym ujęciu aktu. W całym filmie zostaje 1 stary błąd, w `najbogatszy_b` z aktu 4 (do poprawy z aktem 4). |
| **Narracja** | Lektor dopowiada kwoty, lata i nazwiska (Charlie Munger, See's, Washington Post, Rose Blumkin, Coca-Cola). Puenty są krótkie: „Insurance came with float.”, „He bought that one too.”. Cisza jest w gagach po kwestiach: beczka, która sama się dopełnia, tabliczka Mungera „NO.”, pralinka do ust, siwy pies i ciche „woof.”, sędzia unosi rękę pani B, bąbel coli z ucha, koło wózka na palcach. Lektor mówi w 100% ujęć — uwaga wagi 1, przyjęta świadomie (decyzja D4). |
| **Ciągłość** | Kontrola księgi (`kontrola_ksiegi.py`, ta sama co POST /continuity/check), cały film: waga 3/2/1 = 0/0/4, wszystkie cztery uwagi wagi 1 to „lektor w 100% ujęć” (D4). Zwroty wspólne z innymi filmami kanału: brak. Zwrot „at ninety five” powtarza się w `naprzeciwko` i `przekazanie` (akt 4) — tak jest w tekście, nie zmieniałem go. Kontrola ciągłości klatek (`kontrola_ciaglosci.py`), cały film: 0 błędów. Historia się nie zmieniła, więc nie ma nowej decyzji w księdze. |
| **Pary cięć** | Na cięciach „ciąg” (`beczka`, `wspaniale`, `czekoladki`, `cwierc`, `kupil_tez`) kontrola porównuje lalki w ostatniej klatce n−1 i pierwszej klatce n: 0 błędów. Na cięciach „skok” jest łącznik zapisany w rozpisce: data na nitce, worek monet przez drzwi, wiadro → kubełek z lodem, pudełko czekoladek, gazeta z prasy, wózek pani B wjeżdżający z lewej (dwa razy), ring z listu. W `naprzeciwko` dopisałem wnuków do `WEJSCIA_W_UJECIU` (wychodzą w próg salonu za otwierającym się skrzydłem drzwi). |
| **Kadr** | Wytyczne 3: kontrola układu w każdej klatce (`kontrola_ukladu.md`): 15 ujęć aktu, 0 błędów, każde ujęcie aktu ma co najmniej jedną kontrolę. `scripts/kontrola_ujec.py` (koniec świata, gasnące elementy) dla 15 ujęć aktu 3 (co 2. klatka): 0 problemów; arkusz klatek obejrzany. Postacie, które lektor nazywa, mają podpis: „Charlie Munger”, „Rose Blumkin, »Mrs. B«”, „Mrs. B, 95”; przy firmach i latach są zawieszki („FLOAT”, „1967”, „1972”, „Washington, 1973”, „Omaha, 1983”, „1985”, „1988”, „Omaha, 1989”, „1992”). **Dźwięku jeszcze nie ma** — punkt otwarty. |
| **Scenografia** | 10 dekoracji w 97 s, każda z własną paletą i wnętrzem: brama młyna jesienią, biuro ubezpieczalni (złoto żniw, butelkowa zieleń), restauracja z Mungerem, fabryka See's, drukarnia Washington Post, salon meblowy pani B, ring, hala młyna, gabinet w Omaha (szałwia, miodowy dąb), ulica z dwoma sklepami w złotej godzinie (nowa: cegła salonu, kremowy sklep z morską markizą, ulica w głąb do nisko stojącego słońca). Kontrola scenografii (`kontrola_scenografii.py`): w każdym oknie 2 minut co najmniej 6 dekoracji, okien poniżej minimum brak. Dwie uwagi o samym narzędziu: `munger` i `wspaniale` mają „?”, bo restaurację stawia funkcja pomocnicza (narzędzie czyta tylko wywołania wprost w ujęciu); `naprzeciwko` i `kupil_tez` liczy jako dwa warianty ulicy (parametr `swiatlo`), a to ta sama ulica. Na wynik okien nie wpływa ani jedno, ani drugie. |

## Odstępstwa od rozpiski (do oceny reżysera)

Wszystkie wynikają z zasady „akcja od 1. klatki” (Wytyczne 1.35), z kontroli albo z umowności teatru papierowego. Treść
kwestii, kolejność i długości ujęć się nie zmieniły.

**Młyn, float, Munger**

- `float`: worek z monetami jest do połowy schowany za rampą; w gagu beczka unosi się i kołysze jak boja.
- `beczka`: Warren wybiega z wiadrem drzwiami do sieni i wraca tą samą drogą; po »years later« ci sami klienci stoją
  w kolejce z urazami (bandaż na głowie, kołnierz ortopedyczny, kula) — zapisane w `PRZEMIANY`, bo to ci sami ludzie
  lata później.
- `munger`: Warren nurkuje pod stolik i szuka niedopałków przez lupę; przy »cigar« pochyla się z niedopałkiem do świecy,
  a Munger wyjmuje mu go z ust i gasi w popielniczce.
- `wspaniale`: pudełko czekoladek przynosi kelner (łącznik do `sees`); w gagu ręka Warrena pełznie do popielniczki,
  a Munger podnosi tabliczkę „NO.”.

**See's i Washington Post**

- `czekoladki`: Warren łapie dwa pudełka odbite od kopca w kartonie; taśma przyspiesza, a na tabliczce lecą lata.
- `post`: łącznikiem jest pierwsza strona gazety, która koziołkuje nad prasą; chłopiec z 1943 na tym samym rowerze
  w barwie starej fotografii (wywołanie z aktu 1); w gagu biegnie za nim ten sam pies, już siwy, i szczeka cicho
  „woof.”.

**Pani B i grizzly**

- `pani_b`: wózek pani B przemyka tylną alejką między kanapami; sprzedawca macha metką z ceną; klienci przestają
  podskakiwać na kanapach, kiedy pani B wjeżdża.
- `grizzly`: dzwonek rundy na słupku narożnika; niedźwiedź wypełza z cienia; drugi snop reflektora omiata
  halę; sędzia daje znak; paszcza niedźwiedzia otwiera się nakładką.

**Młyn i cola**

- `koniec_mlyna`: kurz wiruje w smugach światła z okien; Warren zatrzymuje krosna dźwignią w rozdzielni na słupie;
  w gagu kamera najeżdża na ostatnie krosno, które drży i zamiera, z płochy zwisa zerwana czerwona nitka.
- `cola88`: Warren dzwoni do maklera przy »started buying«; ticker stoi na postumencie z lewej od biurka; na ścianie
  proporczyk „NEBRASKA” i dyplom kursu (wywołanie z aktu 2); chłopiec z aktu 1 podaje Warrenowi butelkę; kapsle lecą na
  blat, butelki dzwonią o siebie.
- `cwierc`: chłopiec na początku wybiega z gabinetu w lewo (rozpiska: „chłopiec poza kadrem” — był w gabinecie na końcu
  `cola88`, więc musi wyjść na oczach widza); butelki wyskakują ze skrzynki jedna po drugiej; Warren wznosi toast
  w otwartych drzwiach; obok podziałka jak w termometrze, cola w sylwetce Warrena dochodzi do ¼, czerwone kółko
  zakreśla „¼”; w gagu bąbel wylatuje mu z ucha i pęka.

**Sklep naprzeciwko**

- `naprzeciwko`: nowa dekoracja „ulica_meble”; pani B staje wózkiem tuż przy drzwiach salonu; wnukowie wychodzą w próg
  i wymachują rękami, a ona zadziera nos; przy »quit« sięga ręką za siebie i pcha skrzydło — drzwi trzaskają, szyld
  „SINCE 1937” bije o łańcuszki, wnukowie zostają za szybą; przy »rival store« pani B przejeżdża przez zebrę, szyld
  „MRS. B'S” wysuwa się zza attyki, kartka „FOR RENT” znika, witryny się zapalają; pani B na końcu obraca się przodem do
  salonu (tak zaczyna się `kupil_tez`). Rozpiska mówi „wnukowie wychodzą za nią” — wychodzą w drzwi, nie na chodnik,
  bo potem ona zamyka im drzwi przed nosem.
- `kupil_tez`: Warren idzie przez zebrę z otwartą książeczką czekową i wyrywa czek, zanim go poda; gag: przednie koło
  wózka wjeżdża mu na palce (wózek podskakuje, „AW!”), pani B cofa się i macha czekiem, Warren skacze, trzymając się za
  kolano. Stopa jest za rampą (jak u wszystkich lalek), więc najazd widać po podskoku wózka i po butach Warrena, które
  przy pierwszym skoku wychodzą nad rampę.

## Wpis do dziennika pracy (do przeniesienia: POST /api/projects/{id}/flow/log)

- **Co:** narysowany akt 3 (15 ujęć, `mlyn_traci`–`kupil_tez`) w `output/warren-buffett/ujecia_b.py`; nowe dekoracje
  i rekwizyty w `scena.py` i `zestaw_wb.py` (m.in. biuro ubezpieczalni z beczką, restauracja, fabryka See's, drukarnia,
  salon pani B, ring, hala młyna, gabinet w Omaha z tickerem, ulica z dwoma sklepami, wnukowie pani B, czek
  i książeczka czekowa).
- **Dlaczego:** reżyser 8.12.2026: „kontynuuj tworzenie”; 10.12.2026: „kontynuuj rysowanie ujęć”.
- **Pliki:** `output/warren-buffett/ujecia_b.py`, `scena.py`, `zestaw_wb.py`, `docs/filmy/warren-buffett/ujecia/dane.py`
  (wejście wnuków w `naprzeciwko`), `docs/filmy/warren-buffett/RECENZJA_AKT3.md`, raporty kontroli
  w `docs/filmy/warren-buffett/`.
- **Wynik kontroli:** układ: 0 błędów. Ruch w akcie 3: 0 błędów, 1 uwaga (`pani_b`); w całym filmie zostaje 1 stary błąd, w `najbogatszy_b` (akt 4). Ciągłość klatek: 0. Księga: waga 3/2/1 = 0/0/4 (wszystkie uwagi wagi 1 to D4). `kontrola_ujec` dla aktu 3: 0 problemów. Scenografia: okien poniżej minimum brak.

## Otwarte

1. Dźwięk aktu (efekty na zdarzeniach) — jeszcze nie ma.
2. Ostatnia migawka zapowiedzi (`zap_kula`) czeka na akt 4.
3. Recenzje aktów 1–3 oraz wpisy do dziennika trzeba przenieść do Studio, kiedy będzie dostępne.
