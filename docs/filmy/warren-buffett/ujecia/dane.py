"""Rozpiska filmu o Warrenie Buffetcie — teatr papierowy, lektor EN, ok. 7:30: akt → scena → beat → ujęcie.

Źródło: szkic B „Dom” (wybór reżysera 7.12.2026: „Weź ten co będzie się lepiej ogladal”), fakty i źródła: ../KARTA.md.
Reżyser 8.12.2026: „To przy takiej długości musi być co najmniej 80 ujęć” → wybrał „Krótszy tekst, ok. 7:30”: ujęć 86
(zapowiedź 10, kurtyna 1, ciało 75), tekst lektora krótszy o poboczne szczegóły, każda kwestia pełnym zdaniem; zdania szkicu
rozcięte na osobne ujęcia na granicy zdań. Lista cięć tekstu: ZMIANY_TEKSTU (pokazuje ją ROZPISKA.md). Wygenerowana raz;
od teraz to jest jedyne źródło (szkic się z niej nie odbudowuje).
- **Ujęcie = kwestia + 1–4 wydarzenia na słowach** (sekundy w opisie, Wytyczne 1.9), gag w pauzie po kwestii; zapowiedź
  i kurtyna bez wydarzeń na słowach; ujęcie dłuższe niż 6 s ma „CIĘCIE na inny plan” na słowach.
- Pierwszy konflikt ok. 0:09 (parkiet w panice), akcje w `AKCJA`, pętle: „Why?” (ok. 0:55), tonący młyn (koniec aktu II),
  cola wraca, drzwi GEICO wracają, koniec życia.
- **Słowa liczy `slowa_kwestii`** (liczby z SLOWNIE, łącznik dzieli słowo: „thirty-one” to dwa słowa, tak jak mówi lektor);
  silnik (`sl`, `slowa_nagrania`) musi liczyć tak samo.

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — nazwa funkcji ujęcia w output/warren-buffett (`s_<klucz>`);
- kadr: TYT karta, PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal;
  ruch: stat, naj (najazd), odj (odjazd), pan (panorama), jaz (jazda za postacią), szarp (szarpnięcie);
- sekundy — None: długość z kwestii (oddech + słowa / TEMPO_EN + pauza + WYDLUZ); liczba: zapowiedź i kurtyna;
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku;
- sekundy wydarzeń w opisie to czas akcji w tempie lektora (tak liczy kod ujęć: `sl`, `po_kw`).
"""
import json
import re
from pathlib import Path


N = None
AKTY = [
 (0, "Prologue",
  "Zapowiedź 6,1 s z lektorem od pierwszej sekundy (skróty najmocniejszych ujęć) i kurtyna startu 2,8 s z pytaniem; za kurtyną stoi gotowy parkiet 2008 (bez kurtyn aktów — film krótszy niż 8 min).",
  [
   ("Zapowiedź", "Skróty najmocniejszych ujęć filmu", [
     ("Zapowiedź — skróty", [
      ("zap_dom", "PP", "szarp", 0.7,
       "skrót ujęcia „najbogatszy_b”: mały dom nocą, rezydencje wokół rosną w górę; uderzenie na cięciu · pierwsza klatka = obraz, który obiecuje tytuł · lektor od 0,2 s, kwestia biegnie przez całą zapowiedź",
       "L: One of the richest men on Earth never moved out of his first house."),
      ("zap_pies", "PP", "szarp", 0.4,
       "skrót ujęcia „gazeciarz”: pies goni rower z gazetami; uderzenie na cięciu",
       "uderzenie"),
      ("zap_katapulta", "PP", "szarp", 0.7,
       "skrót ujęcia „odrzucony”: krzesło wystrzeliwuje studenta przez drzwi; uderzenie na cięciu",
       "uderzenie"),
      ("zap_dluto", "PP", "szarp", 0.4,
       "skrót ujęcia „dluto”: dłuto odcina klinik z monety, iskry; uderzenie na cięciu",
       "uderzenie"),
      ("zap_hak", "PP", "szarp", 0.7,
       "skrót ujęcia „przejecie”: hak ściąga prezesa ze sceny; uderzenie na cięciu",
       "uderzenie"),
      ("zap_beczka", "PP", "szarp", 0.4,
       "skrót ujęcia „beczka”: Warren biegnie z wiadrem monet od beczki; uderzenie na cięciu",
       "uderzenie"),
      ("zap_grizzly", "PP", "szarp", 0.7,
       "skrót ujęcia „grizzly”: niedźwiedź ucieka z ringu przed wózkiem pani B; uderzenie na cięciu",
       "uderzenie"),
      ("zap_flipper", "PP", "szarp", 0.4,
       "skrót ujęcia „flipper”: kulka wylatuje z flippera, klient dostaje pianą; uderzenie na cięciu",
       "uderzenie"),
      ("zap_czekoladki", "PP", "szarp", 0.7,
       "skrót ujęcia „czekoladki”: co trzecia czekoladka znika Warrenowi w ustach; uderzenie na cięciu",
       "uderzenie"),
      ("zap_kula", "PP", "szarp", 1.0,
       "skrót ujęcia „zbocze”: śnieżka toczy się w dół i rośnie, dwa razy większa niż w oryginale (reżyser 11.12.2026: tylko "
       "w tym ujęciu, nie w oryginale); uderzenie na cięciu; przyciemnienie na kurtynę",
       "uderzenie"),
     ]),
   ]),
   ("Kurtyna", "Kurtyna startu rozsuwa się na parkiet giełdy jesienią 2008", [
     ("Kurtyna startu", [
      ("tytul", "TYT", "naj", 2.8,
       "kurtyna startu rozsuwa się na gotową dekorację haka (bez pustej sceny) · 0,1 s kurtyna rusza: za nią parkiet giełdy jesienią 2008, tablice kursów migają na czerwono, maklerzy biegają z papierami · 1,3 s »money«: nad parkietem przelatuje na nitce kilka banknotów i znika za kulisą · 2,0 s makler z naręczem papierów wbiega z lewej (tak zaczyna się „b_panika”)",
       "L: Where did all that money go?"),
     ]),
   ]),
  ]),
 (1, "The Boy Who Counted",
  "Hak w akcji: jesień 2008, wszyscy sprzedają, jeden starszy pan idzie na zakupy i wraca do domu za $31,500; śniadanie według giełdy; pytanie: mógł kupić wszystko, a obiecał oddać ponad 99 % — dlaczego? Potem dzieciństwo: cola, pierwsze akcje i lekcja cierpliwości, gazety w Waszyngtonie, rower w zeznaniu podatkowym, flipper; odrzucony przez Harvard, dostaje się do Grahama na Columbii.",
  [
   ("Krach 2008", "Parkiet giełdy jesienią 2008; dom przy Farnam Street nocą i rano; okienko drive-thru", [
     ("Wszyscy sprzedają", [
      ("b_panika", "PO", "naj", N,
       "HAK · PIERWSZY KONFLIKT · od 1. klatki: tablice migają na czerwono, papiery fruwają · ciągłość: ciąg · parkiet giełdy jesienią 2008, tablice kursów, fasada banku w głębi · 0,8 s »2008«: zawieszka „Wall Street, 2008” zjeżdża na nitce nad parkietem · 1,8 s: makler z naręczem papierów potyka się, papiery fruwają nad tłumem · AKCJA",
       "L: Fall 2008."),
      ("b_banki", "PP", "szarp", N,
       "od 1. klatki: tablice migają na czerwono, papiery fruwają · ciągłość: ciąg · parkiet giełdy jesienią 2008, tablice kursów, fasada banku w głębi · 0,4 s »Banks«: CIĘCIE na fasadę banku w głębi parkietu: kolumny pękają · 1,2 s »collapsing«: fasada osuwa się za rampę w kłębie kurzu · 2,7 s »Wall Street«: CIĘCIE: maklerzy tratują się przy tablicy kursów · 3,8 s »selling«: wszyscy naraz podnoszą ręce z papierami; tabliczka „SELL!” · 4,5 s po kwestii: GAG: makler ucieka z tablicą kursów na plecach · AKCJA",
       "L: Banks are collapsing, and everyone on Wall Street is selling."),
     ]),
     ("Pod prąd", [
      ("b_zakupy", "PP", "jaz", N,
       "od 1. klatki: tablice migają na czerwono, papiery fruwają · ciągłość: ciąg · Buffett W5 · parkiet giełdy jesienią 2008, tablice kursów, fasada banku w głębi · 0,8 s »old man«: pod prąd tłumu wjeżdża siwy Warren w swetrze z pustym wózkiem sklepowym · 1,9 s »Omaha«: maklerzy z naręczami odbijają się od wózka · 3,1 s »opposite«: CIĘCIE: tłum rozstępuje się przed nim jak morze · AKCJA",
       "L: One old man from Omaha did the opposite."),
      ("b_miliardy", "PŚ", "jaz", N,
       "od 1. klatki: tablice migają na czerwono, papiery fruwają · ciągłość: ciąg · Buffett W5 · parkiet giełdy jesienią 2008, tablice kursów, fasada banku w głębi · 0,8 s »went shopping«: Warren pcha wózek wzdłuż tablic jak alejką w sklepie · 1,5 s »five billion«: CIĘCIE: do wózka spada z nitki wieżowiec banku · 2,7 s »three billion«: drugi wieżowiec ląduje obok — wózek się ugina · AKCJA",
       "L: He went shopping: five billion here, three billion there."),
     ]),
     ("Dom i śniadanie", [
      ("b_dom", "PO", "pan", N,
       "ZWROT · dom · od 1. klatki: w rezydencjach migają okna, przejeżdża limuzyna · ciągłość: skok — łącznik: kierunek — wózek wyjeżdża z parkietu w prawo, stary sedan wjeżdża nocą z lewej · Buffett W5 · dom w Omaha nocą 2008: skromny dom wśród rezydencji · 1,2 s »drove home«: CIĘCIE na inny plan: stary sedan jedzie nocą ulicą rezydencji · 2,7 s »house«: CIĘCIE: sedan wciska się między dwie limuzyny przed skromnym domem · 4,2 s »1958«: CIĘCIE na inny plan: w oknie na chwilę sepiowe zdjęcie młodej rodziny · 5,7 s »thirty-one«: CIĘCIE: z trawnika wychyla się tabliczka „$31,500” · 8,3 s po kwestii: GAG: Warren wysiada — drzwi sedana stukają o limuzynę, alarm limuzyny piszczy, Warren kłania się jej na przeprosiny",
       "L: Then he drove home, to the house he'd bought in 1958 for thirty-one thousand five hundred dollars."),
      ("b_sniadanie", "PŚ", "stat", N,
       "od 1. klatki: kolejka aut posuwa się, para bucha z kubków · ciągłość: skok — łącznik: rano — ten sam sedan wjeżdża z lewej pod okienko drive-thru · Buffett W5 · okienko drive-thru o poranku (bez logo) · 0,4 s »Every morning«: rano: stary sedan podjeżdża pod okienko drive-thru · 1,5 s »market«: CIĘCIE: na desce rozdzielczej drży strzałka wykresu · 3,1 s »two sixty-one«: CIĘCIE: strzałka w dół — Warren odlicza na ladę monety: „$2.61” · 5,7 s »three seventeen«: CIĘCIE: strzałka w górę — dokłada monetę: „$3.17” · 8,3 s po kwestii: GAG: z okienka wyjeżdża kanapka dwa razy wyższa, Warren mruga",
       "L: Every morning, the market picked his breakfast: two sixty-one on a bad day, three seventeen on a good one."),
     ]),
     ("Pytanie", [
      ("b_pytanie", "PO", "odj", N,
       "HOOK · pytanie · od 1. klatki: sedan staje pod domem, Warren z torebką śniadania wchodzi do domu, drzwi się zamykają · ciągłość: skok — łącznik: sedan wraca z drive-thru pod dom (wjeżdża z lewej), rano · Buffett W5 · ten sam dom rano (2008), poranne światło · 1,5 s »bought anything«: CIĘCIE: za domem wyrastają na nitkach stosy banknotów aż do chmur · 3,8 s »give away«: CIĘCIE na inny plan: stosy odjeżdżają na nitkach za kulisy, zostaje jeden malutki stosik · 4,9 s »ninety-nine«: CIĘCIE: nad dachem zjeżdża tabliczka „99%”",
       "L: He could have bought anything, but he promised to give away over ninety-nine percent of it."),
      ("b_why", "Z", "naj", N,
       "od 1. klatki: kamera rusza ku domowi, zraszacz kręci się na trawniku, w rezydencjach gasną okna · ciągłość: ciąg · Buffett W5 · ten sam dom rano (2008), poranne światło · 0,4 s »Why«: CIĘCIE na okno: Warren w swetrze staje w oknie i dwa razy wzrusza ramionami; tabliczka „WHY?” · 1,2 s: kamera powoli odjeżdża: mały dom wciśnięty między rezydencje, stoi przed ściemnieniem",
       "L: Why?"),
     ]),
   ]),
   ("Omaha, dzieciństwo", "Ulica przed sklepem dziadka w upale 1936; biuro maklerskie 1942", [
     ("Cola", [
      ("cola", "PP", "naj", N,
       "AKT I · Chłopiec, który liczył (1936–1950) · od 1. klatki: upał drga nad jezdnią, osa krąży nad skrzynką · ciągłość: skok — łącznik: data „Omaha, 1936” zjeżdża na nitce; przemiana W5 → W1 na skoku daty · Buffett W1 · ulica przed sklepem spożywczym dziadka w upale 1936, skrzynka po napojach · 0,6 s »At six«: chłopiec wybiega z drzwi sklepu dziadka z sześciopakiem butelek (bez etykiet, czerwone kapsle) · 1,7 s »Buffett«: podpis „Warren Buffett” (zawieszka z nazwiskiem) · 3,3 s »business«: CIĘCIE: stawia skrzynkę na chodniku, butelki dzwonią",
       "L: At six, Warren Buffett was already in business."),
      ("cola_butelki", "Z", "stat", N,
       "od 1. klatki: upał drga nad jezdnią, osa krąży nad skrzynką · ciągłość: ciąg · Buffett W1 · ulica przed sklepem spożywczym dziadka w upale 1936, skrzynka po napojach · 0,9 s »bought«: przez drzwi sklepu dziadek podaje mu sześciopak za ćwierćdolarówkę · 3,9 s »sold«: CIĘCIE: pierwszy przechodzień sięga po butelkę · 4,7 s »one bottle«: moneta wpada do słoika — brzdęk · 6,9 s po kwestii: GAG: chłopiec gryzie monetę jak złoty medal i chowa słoik pod koszulę",
       "L: He bought Coca-Cola by the six-pack and sold it one bottle at a time."),
     ]),
     ("Pierwsze akcje", [
      ("akcje", "PŚ", "naj", N,
       "od 1. klatki: urzędnik na drabince ściera i dopisuje kursy; siostra siedzi w ławie dla klientów · ciągłość: skok — łącznik: słoik monet przechodzi przez cięcie — z chodnika na ladę maklera; data „1942” · Buffett W1 · biuro maklerskie 1942: kredowa tablica kursów, lada, ława dla klientów · 1,0 s »eleven«: chłopiec wysypuje słoik monet na ladę maklera · 2,5 s »first stock«: CIĘCIE: makler przelicza monety palcem · 3,3 s »three shares«: trzy papierowe akcje zjeżdżają mu na nitce do rąk",
       "L: At eleven, he bought his first stock: three shares."),
      ("akcje_spadek", "Z", "szarp", N,
       "od 1. klatki: urzędnik na drabince ściera i dopisuje kursy · ciągłość: ciąg · Buffett W1 · biuro maklerskie 1942: kredowa tablica kursów, lada, ława dla klientów · 0,5 s »Almost«: urzędnik na drabince ściera kurs na tablicy · 2,0 s »price fell«: CIĘCIE: pisze niżej — akcje opadają chłopcu na nos · 3,1 s po kwestii: GAG: siostra w ławie stuka palcem w tablicę i kręci głową",
       "L: Almost at once, the price fell."),
      ("akcje2", "PŚ", "pan", N,
       "od 1. klatki: urzędnik na drabince ściera i dopisuje kursy · ciągłość: ciąg · Buffett W1 · biuro maklerskie 1942: kredowa tablica kursów, lada, ława dla klientów · 0,9 s »sold«: chłopiec oddaje akcje i zgarnia monety do słoika · 2,0 s »tiny profit«: CIĘCIE: pokazuje maklerowi jedną monetę zysku · 3,9 s »shot up«: CIĘCIE: kurs na tablicy pnie się w górę, urzędnik nie nadąża z kredą · 5,7 s po kwestii: GAG: drabinka urzędnika przechyla się i urzędnik zjeżdża po tablicy jak po zjeżdżalni · AKCJA",
       "L: He sold at a tiny profit, and the stock shot up without him."),
      ("cierpliwosc", "D", "naj", N,
       "od 1. klatki: urzędnik na drabince ściera i dopisuje kursy · ciągłość: ciąg · Buffett W1 · biuro maklerskie 1942: kredowa tablica kursów, lada, ława dla klientów · 0,5 s »Lesson«: CIĘCIE na zeszyt: chłopiec pisze „BE PATIENT” · 1,3 s »patience«: podkreśla dwa razy · 1,9 s po kwestii: GAG: ołówek łamie się od podkreślania",
       "L: Lesson learned: patience."),
     ]),
   ]),
   ("Waszyngton", "Ulica szeregowych domów o świcie; kuchnia przy lampie; zakład fryzjerski", [
     ("Gazety", [
      ("gazety", "PO", "pan", N,
       "od 1. klatki: latarnie gasną jedna po drugiej, para bucha z kratki ściekowej · ciągłość: skok — łącznik: pociąg wjeżdża z lewej (kierunek); data na słowie »Washington« · Buffett W1 · ulica szeregowych domów o świcie, w tle tor na nitce · 1,4 s »father«: CIĘCIE na inny plan: w tle po nitce przejeżdża z lewej pociąg, ojciec w kapeluszu macha z okna · 2,9 s »Congress«: CIĘCIE: nad dachami zjeżdża na nitce kopuła Kapitolu · 4,8 s »Washington«: CIĘCIE: zawieszka „Washington, 1943” nad ulicą",
       "L: When his father was elected to Congress, the family moved to Washington."),
      ("gazeciarz", "PP", "jaz", N,
       "od 1. klatki: latarnie gasną jedna po drugiej, para bucha z kratki ściekowej · ciągłość: ciąg · Buffett W1 · ulica szeregowych domów o świcie, w tle tor na nitce · 0,9 s »delivered newspapers«: chłopiec na rowerze wypada zza rogu i rzuca gazety na ganki · 2,0 s »before dawn«: CIĘCIE: zza dachów wschodzi słońce na nitce · 3,1 s po kwestii: GAG: pies wyskakuje zza płotu i goni rower przez cały kadr · AKCJA",
       "L: He delivered newspapers there before dawn."),
     ]),
     ("Interesy", [
      ("podatki", "PŚ", "naj", N,
       "od 1. klatki: firanka faluje, zegar tyka, mama miesza w garnku · ciągłość: skok — łącznik: rower z ulicy wtacza się drzwiami do kuchni (kierunek z lewej); data „1944” · Buffett W1 · kuchnia przy lampie, stół z formularzem · 1,0 s »fourteen«: chłopiec siada przy kuchennym stole nad formularzem · 2,9 s »bicycle«: CIĘCIE: rower wtacza się przez drzwi kuchni i staje kołem na formularzu · 4,4 s »tax return«: CIĘCIE: pieczątka wbija w formularz „BICYCLE $35” · 5,4 s po kwestii: GAG: mama przy kuchni unosi brwi, rower sam dzwoni dzwonkiem",
       "L: At fourteen, he wrote off his bicycle on his first tax return."),
      ("flipper", "PŚ", "pan", N,
       "od 1. klatki: fryzjer strzyże klienta, nożyczki kłapią · ciągłość: skok — łącznik: dzwonek roweru przechodzi w dzwonek drzwi zakładu (dźwięk); chłopcy wchodzą drzwiami z lewej · Buffett W1 · zakład fryzjerski z miejscem na flipper przy oknie · 1,4 s »friend«: CIĘCIE na inny plan: dwaj chłopcy pchają przez drzwi wózek z flipperem · 2,9 s »twenty-five-dollar«: CIĘCIE: na szybie flippera tabliczka „$25” · 4,0 s »pinball machine«: lampki flippera zapalają się, kulka strzela · 5,5 s »barbershop«: CIĘCIE: klienci odwracają się od luster · 6,2 s po kwestii: GAG: kulka wylatuje z flippera i ląduje w misce z pianą — klient na fotelu dostaje pianą w twarz · AKCJA",
       "L: With a friend, he put a twenty-five-dollar pinball machine in a barbershop."),
     ]),
   ]),
   ("Uczelnie", "Pokój rozmów w Chicago 1950; korytarz i sala wykładowa Columbii", [
     ("Harvard", [
      ("harvard", "PŚ", "naj", N,
       "ZWROT · odrzucony · od 1. klatki: wentylator sufitowy się kręci · ciągłość: skok — łącznik: data „Chicago, 1950”; przemiana chłopiec → student na skoku daty · Buffett W2 · pokój rozmów w Chicago 1950: biurko, dwa krzesła, zegar, drzwi na korytarz · 1,0 s »nineteen«: student w za dużym garniturze siada naprzeciw rekrutera · 1,7 s »applied«: kładzie na biurku gruby plik dokumentów · 2,5 s »Harvard«: CIĘCIE: rekruter otwiera teczkę i unosi brew",
       "L: At nineteen, he applied to Harvard Business School."),
      ("odrzucony", "PP", "szarp", N,
       "od 1. klatki: wentylator sufitowy się kręci · ciągłość: ciąg · Buffett W2 · pokój rozmów w Chicago 1950: biurko, dwa krzesła, zegar, drzwi na korytarz · 0,9 s »interview«: rekruter zerka na zegar · 2,4 s »ten minutes«: CIĘCIE: wskazówka zegara przeskakuje, rekruter zamyka teczkę · 3,2 s »Rejected«: krzesło wystrzeliwuje studenta przez drzwi; w locie pieczątka „REJECTED” · 3,8 s po kwestii: GAG: ląduje na korytarzu na stosie teczek innych kandydatów · AKCJA",
       "L: The interview in Chicago took ten minutes. Rejected."),
     ]),
     ("Columbia", [
      ("columbia", "PP", "jaz", N,
       "ZWROT · nauczyciel · od 1. klatki: przez okienko w drzwiach widać, jak kreda stuka o tablicę · ciągłość: skok — łącznik: kierunek — w Chicago wylatuje drzwiami w prawo, tu wchodzi w kadr z lewej · Buffett W2 · korytarz pod drzwiami sali i sala wykładowa Columbii: tablica, ławki · 1,4 s »learned«: CIĘCIE na inny plan: student na korytarzu przykłada ucho do drzwi sali wykładowej · 2,5 s »favorite author«: z kieszeni wystaje mu zaczytana książka · 3,3 s »Benjamin Graham«: CIĘCIE: w sali Graham przy tablicy odwraca się do studentów; podpis „Benjamin Graham” · 4,8 s »Columbia«: CIĘCIE: student zagląda przez okienko w drzwiach",
       "L: Then he learned that his favorite author, Benjamin Graham, taught at Columbia."),
      ("przyjety", "PŚ", "stat", N,
       "od 1. klatki: przez okienko w drzwiach widać, jak kreda stuka o tablicę · ciągłość: ciąg · Buffett W2 · korytarz pod drzwiami sali i sala wykładowa Columbii: tablica, ławki · 0,9 s »got in«: drzwi wahadłowe — student wpada do sali i siada w pierwszej ławce · 1,9 s po kwestii: GAG: podnosi rękę, zanim Graham skończy pytanie",
       "L: He got in."),
     ]),
   ]),
  ]),
 (2, "Graham's Student",
  "Margines bezpieczeństwa; zamknięte drzwi GEICO i cztery godziny rozmowy; praca za darmo — odmowa; strach przed mówieniem i jedyny dyplom na ścianie; spółka i 100 $; dom za 31 500 $; niedopałki i młyn Berkshire; ósemka dolara, przejęcie na złość, „błąd za 200 mld”; pętla: czemu tonący młyn go nie zatopił?",
  [
   ("Columbia i GEICO", "Sala Columbii; drzwi GEICO w zimową sobotę 1951 i biuro na szóstym piętrze; gabinet Grahama", [
     ("Lekcja Grahama", [
      ("graham", "PŚ", "naj", N,
       "AKT II · Uczeń Grahama (1950–1964) · od 1. klatki: przez okienko w drzwiach widać, jak kreda stuka o tablicę · ciągłość: ciąg · Buffett W2 · korytarz pod drzwiami sali i sala wykładowa Columbii: tablica, ławki · 0,9 s »idea«: Graham stuka kredą w tablicę · 2,8 s »dollar«: CIĘCIE: przypina do tablicy banknot dolarowy · 3,5 s »forty cents«: obok kładzie czterdzieści centów i rysuje kredą znak „=” · 5,8 s »margin of safety«: CIĘCIE: rysunek mostu na tablicy ożywa — ogromny most, po nim jedzie malutka ciężarówka · 7,2 s po kwestii: GAG: ciężarówka trąbi, most nawet nie drgnie",
       "L: Graham's idea was simple: buy a dollar for forty cents, and leave yourself a margin of safety."),
     ]),
     ("Zamknięte drzwi", [
      ("geico_drzwi", "PO", "naj", N,
       "ZWROT · zamknięte drzwi · od 1. klatki: wiatr niesie gazetę po chodniku · ciągłość: skok — łącznik: data „Washington, 1951”; pociąg wjeżdża z lewej · Buffett W2 · drzwi siedziby GEICO w zimową sobotę 1951, pusta ulica · 1,7 s »1951«: CIĘCIE na inny plan: zawieszka „Washington, 1951” · 4,0 s »train«: CIĘCIE: w tle po nitce przejeżdża z lewej malutki pociąg z pióropuszem pary · 5,5 s »insurance company«: CIĘCIE: student staje pod szyldem „GEICO” (sama nazwa, bez znaku firmowego)",
       "L: One Saturday in 1951, he took a train to visit an insurance company Graham chaired."),
      ("zamkniete", "Z", "szarp", N,
       "od 1. klatki: wiatr niesie gazetę po chodniku · ciągłość: ciąg · Buffett W2 · drzwi siedziby GEICO w zimową sobotę 1951, pusta ulica · 0,9 s »door«: student szarpie klamkę — drzwi ani drgną · 2,3 s po kwestii: GAG: na sznurku zjeżdża mu przed nos kartka „CLOSED”",
       "L: The door was locked."),
      ("wozny", "PP", "stat", N,
       "od 1. klatki: wiatr niesie gazetę po chodniku · ciągłość: ciąg · Buffett W2 · drzwi siedziby GEICO w zimową sobotę 1951, pusta ulica · 0,9 s »pounded«: pięść wali w drzwi, szyld nad drzwiami podskakuje · 2,0 s »janitor«: CIĘCIE: woźny z miotłą uchyla drzwi i mruży oczy · 3,2 s: woźny wpuszcza go do środka, drzwi zamykają się za nimi, kartka „CLOSED” kołysze się na sznurku · AKCJA",
       "L: He pounded until a janitor let him in."),
      ("szoste_pietro", "PŚ", "odj", N,
       "ZWROT · cztery godziny · od 1. klatki: za oknem prószy śnieg, wahadło zegara chodzi · ciągłość: skok — łącznik: szóste piętro tego samego budynku — student wchodzi drzwiami z lewej, za nim woźny z miotłą · Buffett W2 · biuro na szóstym piętrze 1951: biurko przy oknie, zegar ścienny · 1,4 s »executive«: CIĘCIE na inny plan: mężczyzna przy biurku podnosi głowę znad papierów · 2,9 s »talked«: CIĘCIE: student siada, obaj rozkładają papiery i gestykulują · 4,4 s »four hours«: CIĘCIE: zegar ścienny pędzi, za oknem zapada zmrok · 5,4 s po kwestii: GAG: woźny w drzwiach zasypia na stojąco, wsparty o miotłę",
       "L: The one executive working that day talked with him for four hours."),
     ]),
     ("Za darmo", [
      ("za_darmo", "PŚ", "naj", N,
       "ZWROT · odmowa · od 1. klatki: za oknem przesuwa się ruch uliczny · ciągłość: skok — łącznik: data „New York, 1951”; wejście przez drzwi — wychodzi z biura GEICO w prawo, wchodzi drzwiami gabinetu z lewej · Buffett W2 · gabinet Grahama na Wall Street: biurko, regał, okno na ulicę · 1,0 s »graduating«: student w birecie wchodzi do gabinetu · 2,5 s »work for Graham«: CIĘCIE: staje przed biurkiem Grahama · 3,6 s »for free«: kładzie na biurku kartkę „$0”",
       "L: After graduating, he offered to work for Graham for free."),
      ("odmowa", "Z", "szarp", N,
       "od 1. klatki: za oknem przesuwa się ruch uliczny · ciągłość: ciąg · Buffett W2 · gabinet Grahama na Wall Street: biurko, regał, okno na ulicę · 0,9 s »said no«: Graham odsuwa kartkę jednym palcem · 2,0 s »joked«: CIĘCIE: student uśmiecha się krzywo · 3,5 s »overvalued«: pieczątka „OVERVALUED” ląduje studentowi na czole · 4,2 s po kwestii: GAG: student zezuje na pieczątkę na własnym czole",
       "L: Graham said no. Buffett joked that he'd been overvalued."),
     ]),
   ]),
   ("Omaha, początki", "Sala kursu przemawiania; małe biuro; salon ze stołem; dom przy Farnam Street w 1958", [
     ("Strach przed mówieniem", [
      ("carnegie", "PP", "naj", N,
       "ZWROT · strach przed mówieniem · od 1. klatki: reflektor drga, słuchacz w pierwszym rzędzie ziewa · ciągłość: skok — łącznik: data „Omaha, 1952”; przemiana student → młody inwestor na skoku daty · Buffett W3 · sala kursu przemawiania: mównica, rzędy krzeseł · 1,7 s »terrified«: CIĘCIE: przy mównicy kolana mu stukają, kartka w dłoni drży · 2,5 s »public speaking«: z sali dochodzi kaszel, Warren chowa się za mównicę · 4,4 s »hundred dollars«: CIĘCIE: banknot „$100” zjeżdża na mównicę na nitce · 6,6 s po kwestii: GAG: kartka z przemówieniem wyfruwa mu z rąk jak ptak, robi kółko nad salą i siada słuchaczowi na głowie",
       "L: Back in Omaha, terrified of public speaking, he paid a hundred dollars for a course."),
      ("dyplom", "Z", "stat", N,
       "od 1. klatki: wentylator na biurku obraca głowę · ciągłość: skok — łącznik: kartka, która wyfrunęła na kursie, przelatuje przez cięcie i wpada w ramkę na ścianie biura (przedmiot) · Buffett W3 · małe biuro w Omaha 1952–1964: maszyna do pisania, szpara na listy w drzwiach · 1,7 s »only diploma«: dyplom kursu wbija się gwoździem w ścianę biura · 3,3 s »office wall«: CIĘCIE: Warren prostuje ramę i chowa dyplomy uczelni do szuflady · 4,3 s po kwestii: GAG: szuflada się nie domyka, Warren dopycha ją kolanem",
       "L: It became the only diploma on his office wall."),
     ]),
     ("Spółka", [
      ("spolka", "PŚ", "pan", N,
       "ZWROT · własna spółka · od 1. klatki: lampa stojąca kołysze cieniem · ciągłość: skok — łącznik: data „1956”; Warren wchodzi do salonu drzwiami z lewej · Buffett W3 · salon 1956, stół z kopertami wspólników · 1,0 s »1956«: zawieszka „1956” zjeżdża nad stół, Warren wchodzi drzwiami z lewej · 3,6 s »partnership«: CIĘCIE: przy stole siedmioro wspólników kładzie koperty na stos · 4,4 s »family and friends«: siostra, ciotka i teść wyciągają koperty z kieszeni",
       "L: In 1956, he opened an investment partnership with family and friends."),
      ("sto_dolarow", "D", "naj", N,
       "od 1. klatki: lampa stojąca kołysze cieniem · ciągłość: ciąg · Buffett W3 · salon 1956, stół z kopertami wspólników · 0,9 s »put in«: Warren wyjmuje z portfela jeden banknot · 2,0 s »hundred dollars«: CIĘCIE: kładzie na szczycie stosu banknot „$100” · 3,5 s po kwestii: GAG: banknot zsuwa się ze stosu, Warren przyklepuje go dłonią",
       "L: He put in a hundred dollars himself."),
     ]),
     ("Dom", [
      ("dom_b", "PO", "odj", N,
       "ZWROT · dom · od 1. klatki: chmury płyną, huśtawka się kołysze · ciągłość: skok — łącznik: data „1958”; auto z kartonami wjeżdża z lewej · Buffett W3 · ten sam dom w 1958, dzień: młode drzewo, huśtawka na gałęzi · 1,0 s »1958«: auto z kartonami podjeżdża pod dom · 3,3 s »five-bedroom«: CIĘCIE: rodzina wnosi kartony, żona niesie lampę · 4,8 s »Omaha«: CIĘCIE na inny plan: dzieci biegną przez trawnik do huśtawki",
       "L: In 1958, he bought that five-bedroom house in Omaha."),
      ("cena_znasz", "Z", "szarp", N,
       "od 1. klatki: chmury płyną, huśtawka się kołysze · ciągłość: ciąg · Buffett W3 · ten sam dom w 1958, dzień: młode drzewo, huśtawka na gałęzi · 0,9 s »already«: Warren przy aucie liczy coś na serwetce · 2,0 s »price«: CIĘCIE: tabliczka „$31,500” wbija się w trawnik — ta sama co w haku · 2,7 s po kwestii: GAG: żona zabiera mu serwetkę i podaje klucze",
       "L: You already know the price."),
     ]),
   ]),
   ("Młyn w New Bedford", "Fabryka z zewnątrz; gabinet prezesa; małe biuro w Omaha", [
     ("Niedopałek", [
      ("berkshire", "PO", "naj", N,
       "ZWROT · młyn · od 1. klatki: dym z kominów, w oknach stukają krosna · ciągłość: skok — łącznik: data „New Bedford, 1962”; Warren wychodzi z domu w prawo, tu wchodzi w kadr z lewej · Buffett W3 · fabryka z zewnątrz: ceglane hale, kominy, szyld nad bramą · 1,0 s »1962«: Warren z teczką staje przed bramą fabryki · 3,3 s »cheap shares«: CIĘCIE: liczy na palcach, kiwa głową · 4,8 s »struggling«: CIĘCIE: z bramy wytacza się zakurzona bela materiału · 5,9 s »Berkshire«: nad bramą szyld „BERKSHIRE HATHAWAY” przekrzywia się · 7,0 s po kwestii: GAG: z szyldu odpada śruba i stuka go w kapelusz",
       "L: In 1962, he started buying cheap shares of a struggling textile mill, Berkshire Hathaway."),
      ("niedopalek", "Z", "stat", N,
       "od 1. klatki: dym z kominów, w oknach stukają krosna · ciągłość: ciąg · Buffett W3 · fabryka z zewnątrz: ceglane hale, kominy, szyld nad bramą · 2,4 s »cigar butts«: CIĘCIE: Warren podnosi z chodnika niedopałek cygara · 3,9 s »free puff«: CIĘCIE: zaciąga się i zanosi kaszlem · 5,4 s »throw them away«: CIĘCIE: rzuca niedopałek — ten wpada prosto w komin fabryki · 6,9 s po kwestii: GAG: komin bucha czarnym kłębem i kaszle razem z nim",
       "L: He called stocks like that cigar butts: one last free puff, then you throw them away."),
     ]),
     ("Ósemka", [
      ("stanton", "PŚ", "naj", N,
       "od 1. klatki: wentylator mieli dym cygara, za szybą chodzą krosna · ciągłość: skok — łącznik: dym z komina przechodzi w dym cygara prezesa (przedmiot); data „1964” · Buffett W3 · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami · 1,0 s »1964«: prezes w kłębach cygara za biurkiem · 2,5 s »mill's boss«: CIĘCIE: podpis „Seabury Stanton” · 4,4 s »sell«: CIĘCIE na inny plan: prezes wskazuje cygarem na Warrena · 5,1 s »shares«: Warren przyciska teczkę z akcjami do piersi",
       "L: In 1964, the mill's boss asked what he'd sell his shares for."),
      ("umowa", "PP", "szarp", N,
       "od 1. klatki: wentylator mieli dym cygara, za szybą chodzą krosna · ciągłość: ciąg · Buffett W3 · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami · 0,5 s »Eleven and a half«: CIĘCIE: tabliczka „$11.50” staje na biurku · 2,8 s »Fine«: CIĘCIE: prezes odkłada cygaro i podnosi się zza biurka · 4,3 s »deal«: uścisk dłoni nad biurkiem (inscenizacja umowy) — prezes miażdży Warrenowi palce · 5,0 s po kwestii: GAG: Warren rozprostowuje zmiażdżone palce jak wachlarz",
       "L: Eleven and a half, Buffett said. Fine, we have a deal."),
      ("list", "Z", "naj", N,
       "ZWROT · list · od 1. klatki: wentylator na biurku obraca głowę · ciągłość: skok — łącznik: kierunek — koperta wylatuje z gabinetu prezesa w prawo i wpada przez szparę w drzwiach w Omaha z lewej · Buffett W3 · małe biuro w Omaha 1952–1964: maszyna do pisania, szpara na listy w drzwiach · 1,4 s »written offer«: koperta wpada przez szparę w drzwiach biura w Omaha · 2,1 s »arrived«: Warren rozcina kopertę nożykiem · 3,3 s »three-eighths«: CIĘCIE: w liście cena „$11 3/8”",
       "L: Then the written offer arrived: eleven and three-eighths."),
      ("dluto", "D", "szarp", N,
       "od 1. klatki: wentylator mieli dym cygara, za szybą chodzą krosna · ciągłość: skok — łącznik: równolegle w gabinecie w New Bedford (kwestia „He had chiseled…”) — ten sam prezes przy biurku · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami · 1,4 s »chiseled«: prezes przykłada dłuto do brzegu wielkiej monety i uderza młotkiem — iskry · 2,9 s »eighth«: CIĘCIE: klinik monety odpada na biurko · 4,0 s »dollar«: prezes chowa klinik do kieszeni kamizelki, a monetę z wycięciem wrzuca do koperty · AKCJA",
       "L: He had chiseled Buffett for an eighth of a dollar."),
      ("wscieklosc", "Z", "naj", N,
       "od 1. klatki: z koperty wypada moneta z wyciętą ósemką; Warren patrzy przez wycięcie jak przez lunetę · ciągłość: skok — łącznik: z powrotem w biurze w Omaha — moneta z wycięciem z koperty prezesa (przedmiot) · Buffett W3 · małe biuro w Omaha 1952–1964: maszyna do pisania, szpara na listy w drzwiach · 1,0 s »made«: opuszcza monetę, twarz mu czerwienieje · 1,7 s »mad«: CIĘCIE: para bucha mu z uszu, gniecie list w kulkę · 2,4 s po kwestii: GAG: czajnik na biurku zaczyna gwizdać razem z nim",
       "L: It made Buffett mad."),
     ]),
     ("Przejęcie", [
      ("przejecie", "PP", "pan", N,
       "od 1. klatki: wentylator mieli dym cygara, prezes za biurkiem; drzwi z lewej się otwierają · ciągłość: skok — łącznik: Warren wchodzi drzwiami gabinetu w New Bedford z lewej, z workiem akcji (kierunek koperty) · Buffett W3 · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami · 1,4 s »more shares«: CIĘCIE na inny plan: Warren wchodzi z workiem, akcje sypią się z sufitu na biurko prezesa · 2,1 s »took control«: CIĘCIE: Warren siada w fotelu prezesa i obraca się w nim, prezes stoi obok · 4,4 s »fired«: CIĘCIE: hak zza kulis łapie prezesa za kołnierz i ściąga go ze sceny · 5,8 s po kwestii: GAG: z kieszeni prezesa wypada klinik monety i toczy się pod nogi Warrena · AKCJA",
       "L: He bought more shares, took control of the company, and fired the boss."),
      ("m200", "PŚ", "stat", N,
       "od 1. klatki: wentylator mieli dym cygara, za szybą chodzą krosna · ciągłość: ciąg · Buffett W3 · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami · 0,5 s »Decades later«: na nitce zjeżdża kalendarz i zrzuca kartki · 2,8 s »two-hundred-billion-dollar«: CIĘCIE: tabliczka „$200,000,000,000” zjeżdża i spłaszcza mu kapelusz · 5,0 s po kwestii: GAG: Warren wystawia głowę spod tabliczki jak żółw spod skorupy",
       "L: Decades later, he called it his two-hundred-billion-dollar mistake."),
      ("tonie", "PO", "szarp", N,
       "PĘTLA 2 · dlaczego młyn go nie zatopił? · od 1. klatki: wentylator mieli dym cygara, za szybą chodzą krosna · ciągłość: ciąg · Buffett W3 · gabinet prezesa 1964: biurko, fotel, okno na halę z krosnami · 1,6 s »sinking mill«: CIĘCIE: za szybą hala przechyla się jak tonący statek · 2,8 s »dragging him under«: Warren łapie się biurka, fotel zjeżdża z nim w dół o piętro",
       "L: What kept the sinking mill from dragging him under?"),
     ]),
   ]),
  ]),
 (3, "The Machine from the Mill",
  "Odpowiedź: pieniądze z młyna idą w ubezpieczenia, a ubezpieczenia dają float; Munger: wspaniałe firmy po uczciwej cenie; See's; udziały w gazecie, którą roznosił; pani B i grizzly; koniec młyna; Coca-Cola wraca; sklep naprzeciwko.",
  [
   ("Pieniądze z młyna", "Brama fabryki jesienią 1967; biuro ubezpieczalni z beczką; stolik w restauracji; fabryka czekoladek", [
     ("Float", [
      ("mlyn_traci", "PO", "jaz", N,
       "AKT III · Maszyna z młyna (1965–1989) · od 1. klatki: jesień: liście lecą na bramę fabryki, z kominów idzie rzadki dym · ciągłość: skok — łącznik: data „1967”; przemiana młody → dojrzały za bramą fabryki · Buffett W4 · fabryka z zewnątrz: ceglane hale, kominy, szyld nad bramą · 1,4 s »1967«: CIĘCIE na inny plan: zawieszka „1967” zjeżdża nad bramę · 2,9 s »took cash«: CIĘCIE: z dziury w murze sypią się monety, Warren łapie je do worka · 4,4 s »losing mill«: CIĘCIE na inny plan: w oknach hali gasną krosna, jedno po drugim · 6,3 s »insurance company«: CIĘCIE: Warren niesie worek do budynku z szyldem „INSURANCE” · 7,3 s po kwestii: GAG: worek przecieka — za Warrenem ścieżka monet, gołębie je dziobią",
       "L: Because in 1967, he took cash from the losing mill and bought an insurance company."),
      ("float", "PŚ", "naj", N,
       "ZWROT · pieniądze z beczki · od 1. klatki: telefony dzwonią, wentylator się kręci · ciągłość: skok — łącznik: worek monet przechodzi przez cięcie — Warren wchodzi drzwiami z lewej z workiem · Buffett W4 · biuro ubezpieczalni 1967 z wielką beczką na środku · 0,6 s »Insurance«: Warren wchodzi drzwiami z workiem i stawia go obok wielkiej beczki · 1,7 s »float«: CIĘCIE: tabliczka „FLOAT” zjeżdża nad beczkę · 2,4 s po kwestii: GAG: beczka unosi się nad podłogą i dryfuje jak boja — Warren łapie ją za obręcz",
       "L: Insurance came with float."),
      ("beczka", "PŚ", "pan", N,
       "od 1. klatki: telefony dzwonią, wentylator się kręci · ciągłość: ciąg · Buffett W4 · biuro ubezpieczalni 1967 z wielką beczką na środku · 0,5 s »Customers pay«: klienci wrzucają monety do beczki · 2,4 s »years later«: CIĘCIE: z kranika beczki kapie po monecie do rąk klientów w gipsie · 3,9 s »money in between«: CIĘCIE: beczka pełna po brzegi · 5,8 s »invested«: CIĘCIE na inny plan: Warren czerpie z beczki wiadro i biegnie z nim za kulisy · 6,5 s po kwestii: GAG: beczka sama się dopełnia, zanim Warren wróci z pustym wiadrem",
       "L: Customers pay today, claims come years later, and the money in between can be invested."),
     ]),
     ("Munger", [
      ("munger", "PŚ", "naj", N,
       "ZWROT · Munger · od 1. klatki: kelner przechodzi z tacą, świeca migocze · ciągłość: skok — łącznik: wiadro z beczki przechodzi w kubełek z lodem przy stoliku (przedmiot); wejście przez drzwi restauracji · Buffett W4 · stolik w restauracji w Omaha wieczorem · 1,4 s »Charlie Munger«: CIĘCIE na inny plan: Munger siada naprzeciw Warrena; podpis „Charlie Munger” · 3,3 s »stop hunting«: CIĘCIE: Warren z lupą wypatruje niedopałków pod stolikiem · 4,4 s »cigar butts«: Munger wyjmuje mu niedopałek z ust i gasi w popielniczce",
       "L: His friend Charlie Munger pushed him to stop hunting for cigar butts."),
      ("wspaniale", "Z", "stat", N,
       "od 1. klatki: kelner przechodzi z tacą, świeca migocze · ciągłość: ciąg · Buffett W4 · stolik w restauracji w Omaha wieczorem · 1,3 s »wonderful businesses«: CIĘCIE: Munger otwiera przed nim pudełko czekoladek · 2,4 s »fair prices«: Warren zagląda do pudełka i kiwa głową · 3,5 s po kwestii: GAG: Warren sięga jeszcze po niedopałek z popielniczki — Munger podnosi tabliczkę „NO.”",
       "L: Instead, buy wonderful businesses at fair prices."),
     ]),
     ("Czekoladki", [
      ("sees", "PŚ", "pan", N,
       "od 1. klatki: taśma jedzie, polewarka leje czekoladę · ciągłość: skok — łącznik: pudełko czekoladek z restauracji przechodzi przez cięcie (przedmiot); data „1972” · Buffett W4 · fabryka czekoladek: taśma, polewarka (bez logo) · 1,0 s »1972«: Warren wchodzi z pudełkiem czekoladek między taśmy · 2,9 s »twenty-five million«: CIĘCIE: nad taśmą tabliczka „$25,000,000” · 4,4 s »See's«: CIĘCIE: polewarka leje czekoladę na rzędy pralinek",
       "L: In 1972, he paid twenty-five million for See's Candies."),
      ("czekoladki", "PP", "stat", N,
       "od 1. klatki: taśma jedzie, polewarka leje czekoladę · ciągłość: ciąg · Buffett W4 · fabryka czekoladek: taśma, polewarka (bez logo) · 0,9 s »chocolate«: pudełka czekoladek zjeżdżają z taśmy · 1,6 s »paying him back«: CIĘCIE: pudełka brzęczą jak skarbonki i sypią monetami · 3,2 s »decades«: taśma przyspiesza, kolejne pudełka wpadają mu w ramiona · 3,8 s po kwestii: GAG: Warren pakuje czekoladki — co trzecia znika mu w ustach",
       "L: The chocolate kept paying him back for decades."),
     ]),
   ]),
   ("Gazeta i pani B", "Redakcja i drukarnia w Waszyngtonie; hala sklepu meblowego; ring", [
     ("Gazeta", [
      ("post", "PP", "jaz", N,
       "PĘTLA · gazeta wraca · od 1. klatki: prasa drukarska chodzi, maszyny stukają · ciągłość: skok — łącznik: data „Washington, 1973”; gazeta z prasy wpada w kadr z lewej · Buffett W4 · redakcja i drukarnia gazety w Waszyngtonie, 1973 · 1,0 s »1973«: gazety spadają z prasy na stos · 2,5 s »bought into«: CIĘCIE: Warren wchodzi między maszyny z teczką pod pachą · 3,6 s »Washington Post«: podnosi gazetę ze stosu (winieta nieczytelna) · 5,5 s »delivered«: CIĘCIE: przez redakcję przejeżdża chłopiec z 1943 na rowerze z torbą gazet · 7,3 s po kwestii: GAG: za rowerem biegnie ten sam pies, już siwy · AKCJA",
       "L: In 1973, he bought into the Washington Post, the paper he'd delivered as a boy."),
     ]),
     ("Pani B", [
      ("pani_b", "PP", "naj", N,
       "ZWROT · pani B · od 1. klatki: klienci przysiadają na kanapach, sprzedawca macha metką · ciągłość: skok — łącznik: data „Omaha, 1983”; wózek pani B wjeżdża z lewej · Buffett W4 · hala sklepu meblowego, kanapy po horyzont · 2,5 s »bought most«: CIĘCIE: Warren wchodzi między kanapy · 3,6 s »Rose Blumkin«: pani B wjeżdża na wózku elektrycznym; podpis „Rose Blumkin, »Mrs. B«” · 5,9 s »handshake«: CIĘCIE: uścisk dłoni — tym razem to ona miażdży mu palce · 6,6 s po kwestii: GAG: Warren rozprostowuje palce jak wachlarz, drugi raz w życiu",
       "L: In 1983, he bought most of Rose Blumkin's furniture store on a handshake."),
      ("grizzly", "PO", "szarp", N,
       "od 1. klatki: flesze błyskają, tłum faluje · ciągłość: skok — łącznik: do wyobrażenia z listu (kwestia „He wrote…”) — ring; pani B wjedzie z lewej, tak jak jechała w sklepie · Buffett W4 · ring zapaśniczy (wyobrażenie z listu z 1983) · 1,0 s »wrote«: ring: Warren w trykocie, gong · 2,5 s »wrestle grizzlies«: CIĘCIE: naprzeciw niego staje niedźwiedź · 4,4 s »Mrs. B«: CIĘCIE: do ringu wjeżdża z lewej pani B na wózku — niedźwiedź ucieka przez liny · 5,4 s po kwestii: GAG: sędzia unosi rękę pani B · AKCJA",
       "L: He wrote that he'd rather wrestle grizzlies than compete with Mrs. B."),
     ]),
   ]),
   ("Koniec młyna i cola", "Hala młyna 1985; gabinet w Omaha 1988; ulica z dwoma sklepami", [
     ("Koniec młyna", [
      ("koniec_mlyna", "PO", "odj", N,
       "od 1. klatki: kurz wiruje w smugach światła, ostatni rząd krosien jeszcze stuka · ciągłość: skok — łącznik: data „1985” zjeżdża na nitce · Buffett W4 · hala młyna 1985: większość krosien pod płachtami, smugi światła · 1,0 s »1985«: zawieszka „1985”, hala prawie pusta · 2,1 s »twenty years«: CIĘCIE: Warren wchodzi między krosna · 4,8 s »shut down«: CIĘCIE: Warren przekręca wielki wyłącznik — krosna stają, światła gasną rzędami · 6,6 s po kwestii: GAG: ostatnie krosno stęka i zamiera z nitką w zębach",
       "L: In 1985, twenty years after the takeover, he finally shut down the mills."),
     ]),
     ("Cola", [
      ("cola88", "PŚ", "naj", N,
       "PĘTLA 3 · cola wraca · od 1. klatki: taśma tickera się przesuwa · ciągłość: skok — łącznik: data „1988” · Buffett W4 · gabinet 1988: biurko, ticker, drzwi z lewej · 1,0 s »1988«: na biurko wjeżdża skrzynka butelek z czerwonymi kapslami · 3,3 s »Coca-Cola«: CIĘCIE: ticker wyrzuca taśmę z kursem · 5,5 s »sold«: CIĘCIE: w drzwiach staje chłopiec z 1936 z sześciopakiem · 6,3 s »six«: chłopiec podaje mu butelkę przez biurko · 7,0 s po kwestii: GAG: obaj otwierają butelki jednym ruchem i stukają się",
       "L: In 1988, he started buying Coca-Cola stock, the drink he'd sold at six."),
      ("cwierc", "Z", "naj", N,
       "od 1. klatki: taśma tickera się przesuwa · ciągłość: ciąg · Buffett W4 · gabinet 1988: biurko, ticker, drzwi z lewej · 1,3 s »five Cokes«: CIĘCIE: pięć butelek staje rzędem na biurku · 3,2 s »called himself«: CIĘCIE: Warren unosi butelkę jak do toastu · 3,9 s »one-quarter«: jego sylwetka napełnia się do ćwierci ciemnym płynem z bąbelkami, jak termometr · 5,7 s po kwestii: GAG: z ucha ulatuje mu bąbelek i pęka",
       "L: He drank five Cokes a day and called himself one-quarter Coca-Cola."),
     ]),
     ("Sklep naprzeciwko", [
      ("naprzeciwko", "PO", "pan", N,
       "od 1. klatki: auta przejeżdżają, szyld się kołysze · ciągłość: skok — łącznik: data „1989”; wózek pani B wjeżdża z lewej przed jej sklep · Buffett W4 · ulica z dwoma sklepami naprzeciw siebie (1989–1992) · 1,0 s »ninety-five«: pani B na wózku przed sklepem · 2,5 s »fell out«: CIĘCIE: wnukowie wychodzą za nią i wymachują rękami · 4,4 s »quit«: CIĘCIE: pani B trzaska drzwiami sklepu · 5,9 s »rival store«: CIĘCIE: po drugiej stronie ulicy wyrasta szyld „MRS. B'S” · AKCJA",
       "L: At ninety-five, Mrs. B fell out with her family, quit, and opened a rival store across the street."),
      ("kupil_tez", "PP", "szarp", N,
       "od 1. klatki: auta przejeżdżają, szyld się kołysze · ciągłość: ciąg · Buffett W4 · ulica z dwoma sklepami naprzeciw siebie (1989–1992) · 0,9 s »bought«: CIĘCIE: Warren przechodzi przez ulicę z książeczką czekową; zawieszka „1992” · 2,0 s »too«: podaje pani B czek · 2,7 s po kwestii: GAG: pani B przejeżdża mu wózkiem po stopie",
       "L: He bought that one too."),
     ]),
   ]),
  ]),
 (4, "The Oracle",
  "GEICO po 45 latach, Wyrocznia z Omaha i zgromadzenia; oddaje majątek (odpowiedź na „Why?”), najbogatszy na świecie — zostaje w domu; śmierć Mungera, przekazanie firmy Abelowi, śmierć Buffetta; śnieżka i puenta: trzecia najlepsza inwestycja, dwie lepsze to obrączki.",
  [
   ("Wyrocznia", "Drzwi GEICO w słońcu 1996; hala zgromadzenia akcjonariuszy", [
     ("Drzwi wracają", [
      ("geico96", "PP", "naj", N,
       "AKT IV · Wyrocznia (1996–2026) · PĘTLA 4 · drzwi wracają · od 1. klatki: flagi łopoczą nad wejściem · ciągłość: skok — łącznik: data „1996”; przemiana dojrzały → starszy pan za drzwiami · Buffett W5 · te same drzwi GEICO w słońcu 1996, otwarte na oścież · 1,0 s »1996«: te same drzwi co w 1951, w słońcu, otwarte na oścież · 4,0 s »GEICO«: CIĘCIE: siwy Warren wchodzi pod szyldem „GEICO” · 5,9 s »that Saturday«: CIĘCIE: ten sam woźny, siwy, rozwija przed nim czerwony dywan · 7,0 s po kwestii: GAG: woźny salutuje miotłą",
       "L: In 1996, Berkshire took over all of GEICO, forty-five years after that Saturday."),
     ]),
     ("Oracle", [
      ("oracle", "PO", "naj", N,
       "od 1. klatki: flesze błyskają, tłum faluje · ciągłość: skok — łącznik: czerwony dywan z GEICO przechodzi w czerwony chodnik na scenę (przedmiot) · Buffett W5 · hala pełna ludzi, stół na scenie, czerwony chodnik · 1,7 s »called him«: Warren idzie po czerwonym chodniku na scenę · 2,9 s »Oracle of Omaha«: CIĘCIE: na nitce zjeżdża tabliczka „ORACLE OF OMAHA”",
       "L: By then they called him the Oracle of Omaha."),
      ("tysiace", "PO", "odj", N,
       "od 1. klatki: flesze błyskają, tłum faluje · ciągłość: ciąg · Buffett W5 · hala pełna ludzi, stół na scenie, czerwony chodnik · 1,3 s »thousands«: CIĘCIE: hala zapełnia się falami głów · 3,5 s »answer questions«: CIĘCIE: Warren odpowiada, a Munger obok podnosi tabliczkę „NOTHING TO ADD.” · 4,7 s »hours«: CIĘCIE na inny plan: zegar nad sceną pędzi · 5,3 s po kwestii: GAG: Warren otwiera kolejną colę, kapsel trafia Mungera w okulary",
       "L: Every spring, thousands flew in to hear him answer questions for hours."),
     ]),
   ]),
   ("Majątek i dom", "Gabinet w Omaha zimą 2006; dom przy Farnam Street nocą 2008", [
     ("Oddaje", [
      ("rozdaje_b", "PŚ", "naj", N,
       "ZWROT · odpowiedź na »Why?« z haka · od 1. klatki: pióro skrzypi, za oknem pada śnieg · ciągłość: skok — łącznik: data „2006” · Buffett W5 · ten sam gabinet w 2006: biurko z listami, za oknem zima · 1,0 s »2006«: Warren siada przy biurku z listem; na biurku stosy akcji · 2,5 s »pledged«: CIĘCIE: podpisuje list wiecznym piórem · 4,8 s »charity«: CIĘCIE: stosy akcji odjeżdżają z biurka na wózkach za drzwi",
       "L: In 2006, he pledged most of his fortune to charity."),
      ("jeden_procent", "Z", "stat", N,
       "od 1. klatki: pióro skrzypi, za oknem pada śnieg · ciągłość: ciąg · Buffett W5 · ten sam gabinet w 2006: biurko z listami, za oknem zima · 0,9 s »reason«: Warren odkłada pióro · 2,0 s »one percent«: CIĘCIE: na biurku zostaje jeden malutki stosik · 3,9 s »family«: CIĘCIE: ramka ze zdjęciem rodziny, wszyscy się uśmiechają · 5,3 s po kwestii: GAG: z ostatniego stosika wyjmuje butelkę coli i chowa ją do szuflady",
       "L: His reason: more than one percent wouldn't make his family any happier."),
     ]),
     ("Najbogatszy", [
      ("najbogatszy_b", "PO", "odj", N,
       "ZWROT · najbogatszy · od 1. klatki: w rezydencjach migają okna, przejeżdża limuzyna · ciągłość: skok — łącznik: data „2008”; noc, ten sam dom co w haku · Buffett W5 · dom w Omaha nocą 2008: skromny dom wśród rezydencji · 1,0 s »2008«: mały dom nocą, w oknie niebieskie światło telewizora · 2,1 s »Forbes«: CIĘCIE: magazyn z jego twarzą spada na wycieraczkę (okładka bez winiety) · 3,6 s »richest«: CIĘCIE: rezydencje wokół rosną w górę jak na drożdżach · 5,1 s »world«: CIĘCIE na inny plan: drzwi domu się uchylają",
       "L: In 2008, Forbes ranked him the richest man in the world."),
      ("zostal", "PP", "stat", N,
       "od 1. klatki: w rezydencjach migają okna, przejeżdża limuzyna · ciągłość: ciąg · Buffett W5 · dom w Omaha nocą 2008: skromny dom wśród rezydencji · 0,9 s »stayed«: Warren w swetrze zabiera magazyn z wycieraczki i zamyka drzwi · 1,9 s po kwestii: GAG: w rezydencji obok strzelają fajerwerki, a w jego oknie gaśnie światło",
       "L: He stayed put."),
     ]),
   ]),
   ("Pożegnania", "Pusta sala zgromadzenia 2023; gabinet 1.01.2026; pusta scena teatru", [
     ("Munger", [
      ("krzeslo", "PŚ", "naj", N,
       "od 1. klatki: reflektor powoli przesuwa się po stole · ciągłość: skok — łącznik: data „2023” · ta sama scena przy pustej sali, jedno puste krzesło przy stole · 1,0 s »2023«: na scenie przy stole puste krzesło · 2,1 s »Charlie Munger«: CIĘCIE: reflektor zatrzymuje się na krześle · 4,4 s »one hundred«: CIĘCIE: na krześle leży odwrócona tabliczka „NO.” (bez żartu) · POWAGA: bez gagu, bez muzycznego akcentu",
       "L: In 2023, Charlie Munger died, weeks before turning one hundred."),
      ("architekt", "Z", "stat", N,
       "od 1. klatki: reflektor powoli przesuwa się po stole · ciągłość: ciąg · Buffett W5 · ta sama scena przy pustej sali, jedno puste krzesło przy stole · 0,9 s »called him«: Warren wchodzi z lewej w krąg reflektora · 2,0 s »architect«: CIĘCIE: kładzie dłoń na oparciu krzesła · POWAGA: bez gagu, bez muzycznego akcentu",
       "L: Buffett called him the architect of Berkshire."),
     ]),
     ("Przekazanie", [
      ("przekazanie", "PŚ", "pan", N,
       "od 1. klatki: konfetti sypie się za szybą · ciągłość: skok — łącznik: data „1.01.2026” · Buffett W5 · ten sam gabinet 1.01.2026 · 1,0 s »New Year's Day«: Warren przy biurku, za oknem wybuchają noworoczne konfetti · 3,6 s »ninety-five«: CIĘCIE: Warren wstaje zza biurka i zdejmuje z kołka płaszcz · 4,8 s »handed«: wyjmuje z szuflady pęk kluczy, w drzwiach staje następca · 6,7 s »Greg Abel«: CIĘCIE: podaje mu klucze; podpis „Greg Abel” · 7,7 s po kwestii: GAG: Warren zabiera z biurka tylko butelkę coli i jedną czekoladkę",
       "L: On New Year's Day 2026, at ninety-five, he handed the CEO job to Greg Abel."),
     ]),
     ("Koniec", [
      ("smierc", "PP", "stat", N,
       "PĘTLA 5 · koniec życia · od 1. klatki: reflektor lekko drży nad pustym krzesłem · ciągłość: skok — łącznik: bez daty — pusta scena teatru, na krześle sweter i butelka coli · pusta scena teatru, reflektor, krzesło ze swetrem i butelką coli · 1,4 s »died«: CIĘCIE: reflektor nad krzesłem z jego swetrem przygasa do połowy · 4,4 s »ninety-six«: CIĘCIE: z rusztu sceny zaczyna sypać śnieg · POWAGA: bez gagu, bez muzycznego akcentu",
       "L: Warren Buffett died on December first, 2026, at ninety-six."),
     ]),
   ]),
   ("Śnieżka i dom", "Długie zbocze zimą; dom przy Farnam Street zimą 2026", [
     ("Śnieżka", [
      ("kula", "PO", "naj", N,
       "od 1. klatki: wiatr niesie płatki śniegu · ciągłość: skok — łącznik: śnieg z rusztu sceny przechodzi w śnieg na zboczu (przedmiot) · Buffett W1 · długie zbocze zimą · 1,0 s »once said«: na szczycie zbocza chłopiec z 1936 lepi śnieżkę · 3,3 s »snowball«: CIĘCIE: śnieżka rośnie mu w rękach",
       "L: He once said: life is like a snowball."),
      ("zbocze", "PO", "jaz", N,
       "od 1. klatki: wiatr niesie płatki śniegu · ciągłość: ciąg · Buffett W1 · długie zbocze zimą · 0,9 s »important«: chłopiec chucha w rękawiczki · 2,4 s »wet snow«: CIĘCIE: kładzie śnieżkę na zboczu i popycha · 3,9 s »really long hill«: CIĘCIE: śnieżka toczy się w dół, rośnie i mija w tle dekoracje z całego filmu (sklep dziadka, młyn, beczka, sklep meblowy)",
       "L: The important thing is finding wet snow and a really long hill."),
     ]),
     ("Puenta", [
      ("b_koniec", "PO", "naj", N,
       "PUENTA · od 1. klatki: śnieg pada, z komina idzie dym · ciągłość: skok — łącznik: śnieżka ze zbocza toczy się pod dom (przedmiot, kierunek) · Buffett W5 · ten sam dom zimą 2026 o zmierzchu: śnieg na dachu, światło w oknie · 1,2 s »that house«: śnieżka ze zbocza wtacza się z lewej i zatrzymuje na trawniku przed domem · 2,3 s »third best«: CIĘCIE: na trawniku tabliczka „#3” wbija się w śnieg · 3,8 s »ever made«: w oknie zapala się lampa, siwy Warren siada przy parapecie",
       "L: He called that house the third best investment he ever made."),
      ("obraczki", "Z", "naj", N,
       "od 1. klatki: śnieg pada, z komina idzie dym · ciągłość: ciąg · Buffett W5 · ten sam dom zimą 2026 o zmierzchu: śnieg na dachu, światło w oknie · 0,9 s »top two«: CIĘCIE: zbliżenie na parapet przy jego dłoni · 1,6 s »Wedding rings«: na parapecie błyskają dwie obrączki; twarde cięcie, kurtyna na ostatniej klatce · PUENTA: twarde cięcie zaraz po błysku",
       "L: His top two? Wedding rings."),
     ]),
   ]),
  ]),
]

# ---- Ciągłość ujęć (Wytyczne 1.35). Dla każdego ujęcia: (rodzaj, wejście, wyjście).
#  "ciąg" — to samo miejsce i ta sama chwila: pierwsza klatka = ostatnia klatka poprzedniego ujęcia; cięcie zmienia tylko plan;
#  "skok: <łącznik>" — inne miejsce albo czas; łącznik mówi, co przenosi widza (data, kierunek, przedmiot, drzwi, dźwięk).
# Przemiany wieku Buffetta (W1–W5) tylko na skoku daty. Sprawdza: output/warren-buffett/kontrola_ciaglosci.py.
CIAGLOSC_UJEC = {
 "tytul": ("skok: kurtyna startu po zapowiedzi rozsuwa się na parkiet giełdy jesienią 2008", "zasunięta kurtyna",
           "parkiet w panice, makler z naręczem papierów wbiega z lewej"),
 "b_panika": ("ciąg", "parkiet jak na końcu „tytul”: tablice migają na czerwono, makler z naręczem papierów wbiega z lewej",
  "zawieszka odjeżdża w górę, papiery opadają na tłum maklerów"),
 "b_banki": ("ciąg", "ten sam parkiet: tłum maklerów, papiery opadają",
  "tłum maklerów z papierami w górze, makler z tablicą ucieka w prawo"),
 "b_zakupy": ("ciąg", "tłum maklerów z papierami w górze",
  "tłum rozstąpiony, Warren z pustym wózkiem na środku parkietu"),
 "b_miliardy": ("ciąg", "Warren z pustym wózkiem na środku parkietu",
  "wózek z dwoma wieżowcami, ugięty; Warren pcha go w prawo"),
 "b_dom": ("skok: kierunek — wózek wyjeżdża z parkietu w prawo, stary sedan wjeżdża nocą z lewej", "sedan jedzie nocą ulicą rezydencji",
  "sedan między limuzynami przed domem, tabliczka „$31,500” na trawniku, Warren przy sedanie"),
 "b_sniadanie": ("skok: rano — ten sam sedan wjeżdża z lewej pod okienko drive-thru", "sedan w kolejce do okienka",
  "Warren w sedanie z wysoką kanapką"),
 "b_pytanie": ("skok: sedan wraca z drive-thru pod dom (wjeżdża z lewej), rano", "sedan staje pod domem, Warren z torebką wchodzi do domu",
  "Warren w domu, malutki stosik za domem, tabliczka „99%” nad dachem"),
 "b_why": ("ciąg", "ten sam dom rano, tabliczka „99%” odjeżdża",
  "Warren w oknie, tabliczka „WHY?”, mały dom między rezydencjami"),
 "cola": ("skok: data „Omaha, 1936” zjeżdża na nitce; przemiana W5 → W1 na skoku daty", "chłopiec wybiega z drzwi sklepu z sześciopakiem",
  "chłopiec przy skrzynce na chodniku"),
 "cola_butelki": ("ciąg", "chłopiec przy skrzynce; dziadek czeka w sklepie za zamkniętym skrzydłem drzwi (niewidoczny)",
  "chłopiec gryzie monetę jak medal, słoik z monetami schowany pod koszulą"),
 "akcje": ("skok: słoik monet przechodzi przez cięcie — z chodnika na ladę maklera; data „1942”", "chłopiec stawia słoik na ladzie, siostra w ławie",
  "chłopiec z trzema akcjami przy ladzie"),
 "akcje_spadek": ("ciąg", "chłopiec z akcjami przy ladzie, siostra w ławie",
  "akcje na nosie chłopca, siostra stuka w tablicę"),
 "akcje2": ("ciąg", "chłopiec przy ladzie, siostra w ławie, urzędnik na drabince",
  "urzędnik na podłodze pod tablicą, chłopiec ze słoikiem"),
 "cierpliwosc": ("ciąg", "chłopiec przy ladzie otwiera zeszyt",
  "zeszyt z „BE PATIENT”, złamany ołówek"),
 "gazety": ("skok: pociąg wjeżdża z lewej (kierunek); data na słowie »Washington«", "ulica o świcie, pociąg na nitce w tle",
  "zawieszka „Washington, 1943”, kopuła nad dachami"),
 "gazeciarz": ("ciąg", "ta sama ulica o świcie",
  "chłopiec na rowerze ucieka w prawo przed psem"),
 "podatki": ("skok: rower z ulicy wtacza się drzwiami do kuchni (kierunek z lewej); data „1944”", "chłopiec siada przy stole, mama przy kuchni",
  "rower kołem na formularzu, pieczątka „BICYCLE $35”, mama z uniesionymi brwiami"),
 "flipper": ("skok: dzwonek roweru przechodzi w dzwonek drzwi zakładu (dźwięk); chłopcy wchodzą drzwiami z lewej", "chłopcy pchają przez drzwi wózek z flipperem",
  "flipper przy oknie, klient w pianie"),
 "harvard": ("skok: data „Chicago, 1950”; przemiana chłopiec → student na skoku daty", "student siada naprzeciw rekrutera",
  "rekruter z otwartą teczką"),
 "odrzucony": ("ciąg", "student naprzeciw rekrutera",
  "student na stosie teczek na korytarzu"),
 "columbia": ("skok: kierunek — w Chicago wylatuje drzwiami w prawo, tu wchodzi w kadr z lewej", "student na korytarzu pod drzwiami sali",
  "student przy okienku w drzwiach, Graham przy tablicy"),
 "przyjety": ("ciąg", "student pod drzwiami, Graham przy tablicy",
  "student w pierwszej ławce z ręką w górze"),
 "graham": ("ciąg", "ta sama sala: student w pierwszej ławce, Graham przy tablicy",
  "most na tablicy, ciężarówka trąbi"),
 "geico_drzwi": ("skok: data „Washington, 1951”; pociąg wjeżdża z lewej", "pusta ulica w zimową sobotę",
  "student pod szyldem przed zamkniętymi drzwiami"),
 "zamkniete": ("ciąg", "student pod drzwiami",
  "kartka „CLOSED” przed nosem studenta"),
 "wozny": ("ciąg", "student pod drzwiami, kartka „CLOSED” na sznurku",
  "drzwi zamknięte, kartka kołysze się"),
 "szoste_pietro": ("skok: szóste piętro tego samego budynku — student wchodzi drzwiami z lewej, za nim woźny z miotłą", "student i woźny w drzwiach biura, mężczyzna przy biurku",
  "zmrok za oknem, woźny śpi wsparty o miotłę"),
 "za_darmo": ("skok: data „New York, 1951”; wejście przez drzwi — wychodzi z biura GEICO w prawo, wchodzi drzwiami gabinetu z lewej", "student w birecie wchodzi do gabinetu, Graham za biurkiem",
  "kartka „$0” na biurku Grahama"),
 "odmowa": ("ciąg", "student przed biurkiem, Graham za biurkiem, kartka „$0”",
  "pieczątka „OVERVALUED” na czole studenta"),
 "carnegie": ("skok: data „Omaha, 1952”; przemiana student → młody inwestor na skoku daty", "Warren W3 przy mównicy w sali kursu",
  "kartka z przemówieniem na głowie słuchacza"),
 "dyplom": ("skok: kartka, która wyfrunęła na kursie, przelatuje przez cięcie i wpada w ramkę na ścianie biura (przedmiot)", "ściana małego biura, dyplom w locie",
  "dyplom kursu na ścianie, szuflada dopchnięta kolanem"),
 "spolka": ("skok: data „1956”; Warren wchodzi do salonu drzwiami z lewej", "salon, przy stole siedmioro wspólników",
  "stos kopert na stole, Warren przy stole"),
 "sto_dolarow": ("ciąg", "stos kopert, Warren przy stole",
  "banknot „$100” przyklepany na szczycie stosu"),
 "dom_b": ("skok: data „1958”; auto z kartonami wjeżdża z lewej", "auto z kartonami podjeżdża pod dom",
  "dzieci przy huśtawce, żona z lampą na ścieżce, Warren za autem z serwetką na dachu"),
 "cena_znasz": ("ciąg", "Warren za autem z serwetką na dachu, żona z lampą na ścieżce, dzieci przy huśtawce",
  "tabliczka „$31,500” w trawniku, Warren z kluczami"),
 "berkshire": ("skok: data „New Bedford, 1962”; Warren wychodzi z domu w prawo, tu wchodzi w kadr z lewej", "Warren z teczką przed bramą fabryki",
  "szyld przekrzywiony, Warren pociera kapelusz"),
 "niedopalek": ("ciąg", "Warren przed bramą",
  "komin bucha czarnym kłębem, Warren kaszle"),
 "stanton": ("skok: dym z komina przechodzi w dym cygara prezesa (przedmiot); data „1964”", "prezes za biurkiem w kłębach cygara, Warren przed biurkiem",
  "prezes wskazuje cygarem, Warren z teczką"),
 "umowa": ("ciąg", "prezes za biurkiem, Warren przed nim",
  "uścisk zakończony, Warren z palcami jak wachlarz"),
 "list": ("skok: kierunek — koperta wylatuje z gabinetu prezesa w prawo i wpada przez szparę w drzwiach w Omaha z lewej", "koperta w locie przez szparę",
  "Warren z listem „$11 3/8” w rękach"),
 "dluto": ("skok: równolegle w gabinecie w New Bedford (kwestia „He had chiseled…”) — ten sam prezes przy biurku", "prezes z dłutem nad wielką monetą",
  "klinik w kieszeni prezesa, moneta z wycięciem w kopercie"),
 "wscieklosc": ("skok: z powrotem w biurze w Omaha — moneta z wycięciem z koperty prezesa (przedmiot)", "Warren z monetą przy oku",
  "Warren z parą z uszu, czajnik gwiżdże"),
 "przejecie": ("skok: Warren wchodzi drzwiami gabinetu w New Bedford z lewej, z workiem akcji (kierunek koperty)", "prezes za biurkiem, Warren wchodzi z workiem",
  "Warren w fotelu prezesa, klinik u jego stóp, prezesa nie ma"),
 "m200": ("ciąg", "Warren w fotelu prezesa",
  "Warren z głową spod tabliczki"),
 "tonie": ("ciąg", "Warren w fotelu, tabliczka odjechała w górę",
  "fotel zjechał o piętro, hala za szybą przechylona"),
 "mlyn_traci": ("skok: data „1967”; przemiana młody → dojrzały za bramą fabryki", "jesień przed bramą fabryki",
  "Warren z cieknącym workiem idzie w prawo, gołębie dziobią monety"),
 "float": ("skok: worek monet przechodzi przez cięcie — Warren wchodzi drzwiami z lewej z workiem", "Warren z workiem w drzwiach biura z beczką",
  "beczka dryfuje, Warren trzyma ją za obręcz"),
 "beczka": ("ciąg", "beczka osiadła, Warren przy niej",
  "beczka pełna, Warren wraca z pustym wiadrem"),
 "munger": ("skok: wiadro z beczki przechodzi w kubełek z lodem przy stoliku (przedmiot); wejście przez drzwi restauracji", "Warren przy stoliku, Munger podchodzi",
  "niedopałek zgaszony w popielniczce"),
 "wspaniale": ("ciąg", "Warren i Munger przy stoliku",
  "Munger z tabliczką „NO.”, pudełko czekoladek na stole"),
 "sees": ("skok: pudełko czekoladek z restauracji przechodzi przez cięcie (przedmiot); data „1972”", "fabryka czekoladek, taśma rusza",
  "polewarka nad rzędami pralinek, Warren przy taśmie"),
 "czekoladki": ("ciąg", "Warren przy taśmie",
  "Warren z pudełkami w ramionach, usta pełne czekoladek"),
 "post": ("skok: data „Washington, 1973”; gazeta z prasy wpada w kadr z lewej", "prasa w ruchu, stos gazet",
  "chłopiec i siwy pies znikają za prawą kulisą, Warren z gazetą"),
 "pani_b": ("skok: data „Omaha, 1983”; wózek pani B wjeżdża z lewej", "hala z kanapami, klienci",
  "Warren rozprostowuje palce, pani B na wózku"),
 "grizzly": ("skok: do wyobrażenia z listu (kwestia „He wrote…”) — ring; pani B wjedzie z lewej, tak jak jechała w sklepie", "Warren w trykocie na ringu, gong",
  "sędzia unosi rękę pani B, niedźwiedź za linami"),
 "koniec_mlyna": ("skok: data „1985” zjeżdża na nitce", "hala, ostatni rząd krosien stuka",
  "ciemna hala, krosno z nitką w zębach"),
 "cola88": ("skok: data „1988”", "gabinet, skrzynka butelek wjeżdża na biurko",
  "Warren i chłopiec stukają się butelkami"),
 "cwierc": ("ciąg", "Warren z butelką przy biurku (zbliżenie, chłopiec poza kadrem)",
  "bąbelek pęka nad uchem Warrena"),
 "naprzeciwko": ("skok: data „1989”; wózek pani B wjeżdża z lewej przed jej sklep", "pani B na wózku przed sklepem, wnukowie w drzwiach",
  "szyld „MRS. B'S” po drugiej stronie ulicy"),
 "kupil_tez": ("ciąg", "ta sama ulica, pani B przy swoim nowym sklepie",
  "Warren skacze na jednej nodze, pani B z czekiem"),
 "geico96": ("skok: data „1996”; przemiana dojrzały → starszy pan za drzwiami", "te same drzwi, otwarte, w słońcu",
  "woźny salutuje miotłą na czerwonym dywanie"),
 "oracle": ("skok: czerwony dywan z GEICO przechodzi w czerwony chodnik na scenę (przedmiot)", "Warren na czerwonym chodniku w hali",
  "Warren przy stole na scenie obok Mungera, tabliczka nad sceną"),
 "tysiace": ("ciąg", "Warren i Munger przy stole na scenie",
  "kapsel trafił Mungera w okulary"),
 "rozdaje_b": ("skok: data „2006”", "gabinet zimą, Warren siada przy biurku",
  "stosy odjechały, na biurku jeden malutki stosik"),
 "jeden_procent": ("ciąg", "Warren przy biurku, jeden stosik",
  "butelka coli schowana do szuflady"),
 "najbogatszy_b": ("skok: data „2008”; noc, ten sam dom co w haku", "mały dom nocą wśród rezydencji",
  "rezydencje wyrosły, drzwi uchylone, magazyn na wycieraczce"),
 "zostal": ("ciąg", "drzwi uchylone, magazyn na wycieraczce",
  "okno ciemne, fajerwerki u sąsiadów"),
 "krzeslo": ("skok: data „2023”", "pusta sala, puste krzesło przy stole na scenie",
  "tabliczka „NO.” odwrócona na krześle w reflektorze"),
 "architekt": ("ciąg", "puste krzesło w reflektorze",
  "Warren z dłonią na oparciu krzesła"),
 "przekazanie": ("skok: data „1.01.2026”", "gabinet, konfetti za oknem, Warren przy biurku",
  "Greg Abel z kluczami, Warren z colą i czekoladką"),
 "smierc": ("skok: bez daty — pusta scena teatru, na krześle sweter i butelka coli", "pusta scena, reflektor nad krzesłem",
  "śnieg sypie się z rusztu, reflektor przygaszony"),
 "kula": ("skok: śnieg z rusztu sceny przechodzi w śnieg na zboczu (przedmiot)", "szczyt zbocza zimą, chłopiec lepi śnieżkę",
  "chłopiec z dużą śnieżką na szczycie"),
 "zbocze": ("ciąg", "chłopiec ze śnieżką na szczycie",
  "śnieżka toczy się w prawo w dół zbocza"),
 "b_koniec": ("skok: śnieżka ze zbocza toczy się pod dom (przedmiot, kierunek)", "dom zimą o zmierzchu, śnieżka wtacza się z lewej",
  "Warren przy parapecie, tabliczka „#3” w śniegu"),
 "obraczki": ("ciąg", "Warren przy parapecie",
  "dwie obrączki błyskają na parapecie; kurtyna"),
}
# Zamiana lalki albo arkusza na oczach widza (obłok, błysk) — pary nazw; przemiany wieku Buffetta są tylko na skoku daty.
PRZEMIANY = {
 # »years later« — cięcie w ujęciu przeskakuje o lata: ci sami klienci wracają z urazami po odszkodowanie (nie na oczach widza)
 "beczka": [("wb_klientka67", "wb_klientka67_gips"), ("wb_robotnik67", "wb_robotnik67_gips"), ("wb_emeryt67", "wb_emeryt67_gips")],
}
WEJSCIA_NA_CIECIU = {}  # klucz → lalki, które na cięciu „ciąg” mogą wejść (opisane w wejściu)
# Lalki, które w ujęciu wchodzą zza przeszkody albo za nią znikają, a kontrola tego nie widzi (drzwi, okno): dokładne nazwy
# lalek z ujęć (kontrola_ciaglosci.py porównuje nazwy), powód w komentarzu. Akty II–IV dostaną nazwy przy rysunku.
WEJSCIA_W_UJECIU = {
 "b_pytanie": ["Warren"],  # wchodzi do domu i zamyka za sobą drzwi
 "b_why": ["Warren"],  # staje w oknie od środka domu
 "cola": ["Warren"],  # wybiega z drzwi sklepu dziadka
 "cola_butelki": ["dziadek"],  # podaje sześciopak w drzwiach sklepu i wraca do środka
 "flipper": ["Warren", "kolega"],  # wtaczają flipper drzwiami zakładu
 "wozny": ["woźny", "Warren"],  # woźny staje w uchylonych drzwiach i odchodzi za ścianę holu; student wchodzi do środka
 "szoste_pietro": ["Warren", "woźny"],  # student staje w progu za otwierającym się skrzydłem, woźny wchodzi w otwór drzwi zza ściany korytarza
 "za_darmo": ["Warren"],  # student staje w progu gabinetu za otwierającym się skrzydłem drzwi
 "spolka": ["Warren"],  # staje w progu salonu za otwierającym się skrzydłem drzwi i idzie za krzesłami do stołu
 "dom_b": ["Warren", "żona", "córka", "syn"],  # wysiadają z auta drugą stroną (wynurzają się zza karoserii)
 "mlyn_traci": ["Warren"],  # wchodzi z workiem w otwarte drzwi ubezpieczalni i znika w sieni
 "float": ["Warren"],  # staje w progu za otwierającym się skrzydłem drzwi biura i wchodzi
 "beczka": ["Warren"],  # wybiega z wiadrem drzwiami do sieni i wraca tą samą drogą
 "munger": ["Munger"],  # staje w progu restauracji za otwierającym się skrzydłem drzwi i idzie do stolika
 "post": ["chłopiec W1 na rowerze (wywołanie z aktu I, wjeżdża zza kulisy)", "pies (za rowerem)"],
 "cola88": ["chłopiec W1 (staje w drzwiach, wywołanie z aktu I)"],
 "naprzeciwko": ["wnuk 1", "wnuk 2"],  # wychodzą w próg salonu za otwierającym się skrzydłem drzwi; po trzaśnięciu zostają za szybą
 "rozdaje_b": ["tragarz"],  # »charity«: w progu gabinetu ciągnie na linie wózki ze stosami akcji i wychodzi za lewą framugę (Wytyczne 1.6)
 "zostal": ["Warren"],  # wychyla się zza uchylonych drzwi po magazyn i znika za nimi, zanim się zamkną
 "b_koniec": ["Warren"],  # wchodzi do okna z głębi pokoju (zza ściany domu) i siada przy parapecie
 "przekazanie": ["Greg Abel"],  # »handed«: wchodzi z korytarza w otwór drzwi, potem krok w pokój po klucze
}

# Ujęcia akcji (konflikt na scenie) — mapa tempa: pierwsza najpóźniej 0:30 (tu ok. 0:09), trzy przed 3:00
AKCJA = ["b_panika", "b_banki", "b_zakupy", "b_miliardy", "akcje2", "gazeciarz", "flipper", "odrzucony", "wozny", "dluto", "przejecie", "post", "grizzly", "naprzeciwko"]
HAK = ["b_panika", "b_banki", "b_zakupy", "b_miliardy", "b_dom", "b_sniadanie", "b_pytanie", "b_why"]  # w haku oddech 0,4 s i pauza 1,0 s
JEZYK = "en"
TEMPO_EN = 2.64  # klon z przepisem teatru (jak Joulupukki) — do pierwszego nagrania
SLOWNIE = {"1943": "nineteen forty-three", "1951": "nineteen fifty-one", "1956": "nineteen fifty-six", "1958": "nineteen fifty-eight", "1962": "nineteen sixty-two", "1964": "nineteen sixty-four", "1967": "nineteen sixty-seven", "1972": "nineteen seventy-two", "1973": "nineteen seventy-three", "1983": "nineteen eighty-three", "1985": "nineteen eighty-five", "1988": "nineteen eighty-eight", "1996": "nineteen ninety-six", "2006": "two thousand six", "2008": "two thousand eight", "2023": "twenty twenty-three", "2026": "twenty twenty-six"}
# czas po kwestii na gag, na tabliczkę do przeczytania (0,25 s na słowo + 0,8 s, najmniej 1,5 s) albo na rytm (samotne krótkie
# ujęcie, trzy równe z rzędu) — wyliczone przy rozpisaniu (8.12.2026)
WYDLUZ = {"b_banki": 0.3, "b_dom": 0.4, "b_why": 1.0, "cola_butelki": 0.3, "akcje_spadek": 0.2, "akcje2": 0.4, "gazeciarz": 0.5, "podatki": 0.2, "flipper": 0.4, "odrzucony": 0.3, "przyjety": 0.5, "graham": 0.2, "szoste_pietro": 0.2, "odmowa": 0.2, "carnegie": 0.4, "dyplom": 0.2, "sto_dolarow": 0.2, "cena_znasz": 0.2, "berkshire": 0.2, "niedopalek": 0.2, "umowa": 0.3, "wscieklosc": 0.2, "przejecie": 0.3, "m200": 0.2, "mlyn_traci": 0.2, "float": 0.4, "beczka": 0.2, "czekoladki": 0.2, "post": 0.2, "pani_b": 0.2, "grizzly": 0.2, "koniec_mlyna": 0.2, "cola88": 0.2, "cwierc": 0.1, "kupil_tez": 0.3, "geico96": 0.2, "tysiace": 0.2, "jeden_procent": 1.0, "zostal": 0.5, "przekazanie": 0.2, "zbocze": 0.3, "cierpliwosc": 0.4, "gazety": 0.3, "zamkniete": 0.8, "wozny": 0.3, "wspaniale": 0.8, "najbogatszy_b": 0.4}
PAUZA_PO = {"ujecie": 1.0, "beat": 1.0, "scena": 1.0, "akt": 1.0}  # film krótszy niż 8 min: bez kurtyn aktów, po kwestii 1,0 s
PAUZA_PO_AKT = {}
PAUZA_UJ = {"b_why": 1.3, "tonie": 1.3, "krzeslo": 1.3, "architekt": 1.3, "smierc": 1.3, "obraczki": 0.6}  # pytanie haka i pętli, powaga: 1,3 s; puenta: twarde cięcie zaraz po błysku
HAK_PAUZA = 1.0
# oddech przed kwestią: 0,4 s w haku i w puencie, 0,5 s w ujęciu-ciągu (lektor kończy myśl), 0,6 s po skoku
ODDECH = {"zap_dom": 0.2, "tytul": 0.2, "cola_butelki": 0.5, "akcje_spadek": 0.5, "akcje2": 0.5, "cierpliwosc": 0.5, "gazeciarz": 0.5, "odrzucony": 0.5, "przyjety": 0.5, "graham": 0.5, "zamkniete": 0.5, "wozny": 0.5, "odmowa": 0.5, "sto_dolarow": 0.5, "cena_znasz": 0.5, "niedopalek": 0.5, "umowa": 0.5, "m200": 0.5, "tonie": 0.5, "beczka": 0.5, "wspaniale": 0.5, "czekoladki": 0.5, "cwierc": 0.5, "kupil_tez": 0.5, "tysiace": 0.5, "jeden_procent": 0.5, "zostal": 0.5, "architekt": 0.5, "zbocze": 0.5, "b_koniec": 0.4, "obraczki": 0.5}
# ---- Cięcia tekstu (reżyser 8.12.2026: „co najmniej 80 ujęć” przy ok. 7:30 → krótszy tekst, lista cięć w rozpisce):
# (klucz w szkicu B, było, jest, nowe ujęcia, wycięte, dopisane, słów mniej)
ZMIANY_TEKSTU = [
 ("b_panika", "Fall 2008. Banks are collapsing, and on Wall Street, everyone is selling everything they own.",
  "Fall 2008. Banks are collapsing, and everyone on Wall Street is selling.",
  ["b_panika", "b_banki"], ["everything they own"], [], 3),
 ("b_zakupy", "One old man from Omaha did the opposite. He went shopping: five billion here, three billion there.",
  "One old man from Omaha did the opposite. He went shopping: five billion here, three billion there.",
  ["b_zakupy", "b_miliardy"], [], [], 0),
 ("b_dom", "Then he drove home, to the same house he'd bought in 1958 for thirty-one thousand five hundred dollars.",
  "Then he drove home, to the house he'd bought in 1958 for thirty-one thousand five hundred dollars.",
  ["b_dom"], ["same"], [], 1),
 ("b_sniadanie", "Every morning, the stock market picked his breakfast: two sixty-one on a bad day, three seventeen on a good one.",
  "Every morning, the market picked his breakfast: two sixty-one on a bad day, three seventeen on a good one.",
  ["b_sniadanie"], ["stock"], [], 1),
 ("b_pytanie", "He could have bought anything, and he promised to give away more than ninety-nine percent of it. Why?",
  "He could have bought anything, but he promised to give away over ninety-nine percent of it. Why?",
  ["b_pytanie", "b_why"], ["and", "more than"], ["but", "over"], 1),
 ("cola", "At six, Warren Buffett was already in business: he bought Coca-Cola by the six-pack and sold it one bottle at a time.",
  "At six, Warren Buffett was already in business. He bought Coca-Cola by the six-pack and sold it one bottle at a time.",
  ["cola", "cola_butelki"], [], [], 0),
 ("akcje", "At eleven, he bought his first stock: three shares. Almost at once, the price fell.",
  "At eleven, he bought his first stock: three shares. Almost at once, the price fell.",
  ["akcje", "akcje_spadek"], [], [], 0),
 ("akcje2", "He sold the moment he was slightly ahead, and the stock shot up without him. Lesson learned: patience.",
  "He sold at a tiny profit, and the stock shot up without him. Lesson learned: patience.",
  ["akcje2", "cierpliwosc"], ["the moment he was slightly ahead"], ["at a tiny profit"], 2),
 ("gazety", "When his father was elected to Congress, the family moved to Washington, and he started delivering newspapers before dawn.",
  "When his father was elected to Congress, the family moved to Washington. He delivered newspapers there before dawn.",
  ["gazety", "gazeciarz"], ["and", "started delivering"], ["delivered", "there"], 1),
 ("podatki", "At fourteen, he filed his first tax return, and wrote off his bicycle as a business expense.",
  "At fourteen, he wrote off his bicycle on his first tax return.",
  ["podatki"], ["filed", "and", "as a business expense"], ["on"], 5),
 ("flipper", "As a teenager, he and a friend bought a twenty-five-dollar pinball machine and put it in a barbershop.",
  "With a friend, he put a twenty-five-dollar pinball machine in a barbershop.",
  ["flipper"], ["As a teenager", "and", "bought", "and", "it"], ["With"], 6),
 ("harvard", "At nineteen, he applied to Harvard Business School. The interview in Chicago took ten minutes. Rejected.",
  "At nineteen, he applied to Harvard Business School. The interview in Chicago took ten minutes. Rejected.",
  ["harvard", "odrzucony"], [], [], 0),
 ("columbia", "Then he learned that the author of his favorite book, Benjamin Graham, was teaching at Columbia. He got in.",
  "Then he learned that his favorite author, Benjamin Graham, taught at Columbia. He got in.",
  ["columbia", "przyjety"], ["the", "of", "book", "was teaching"], ["taught"], 4),
 ("graham", "Graham's idea was simple: buy a dollar for forty cents, and leave yourself a margin of safety.",
  "Graham's idea was simple: buy a dollar for forty cents, and leave yourself a margin of safety.",
  ["graham"], [], [], 0),
 ("geico_drzwi", "One Saturday in 1951, he took a train to Washington to visit an insurance company Graham chaired. The door was locked.",
  "One Saturday in 1951, he took a train to visit an insurance company Graham chaired. The door was locked.",
  ["geico_drzwi", "zamkniete"], ["to Washington"], [], 2),
 ("wozny", "He pounded until a janitor let him in, and the one executive working that day talked with him for four hours.",
  "He pounded until a janitor let him in. The one executive working that day talked with him for four hours.",
  ["wozny", "szoste_pietro"], ["and"], [], 1),
 ("za_darmo", "After graduating, he offered to work for Graham for free. Graham said no. Buffett joked that he'd been overvalued.",
  "After graduating, he offered to work for Graham for free. Graham said no. Buffett joked that he'd been overvalued.",
  ["za_darmo", "odmowa"], [], [], 0),
 ("carnegie", "Back home in Omaha, he was so terrified of public speaking that he paid a hundred dollars for a course.",
  "Back in Omaha, terrified of public speaking, he paid a hundred dollars for a course.",
  ["carnegie"], ["home", "he was so", "that"], [], 5),
 ("dyplom", "It became the only diploma on his office wall.",
  "It became the only diploma on his office wall.",
  ["dyplom"], [], [], 0),
 ("spolka", "In 1956, he opened an investment partnership with family and friends. He put in a hundred dollars himself.",
  "In 1956, he opened an investment partnership with family and friends. He put in a hundred dollars himself.",
  ["spolka", "sto_dolarow"], [], [], 0),
 ("dom_b", "In 1958, he bought that five-bedroom house in Omaha. You already know the price.",
  "In 1958, he bought that five-bedroom house in Omaha. You already know the price.",
  ["dom_b", "cena_znasz"], [], [], 0),
 ("berkshire", "In 1962, he started buying a cheap stock: a struggling textile mill in Massachusetts called Berkshire Hathaway.",
  "In 1962, he started buying cheap shares of a struggling textile mill, Berkshire Hathaway.",
  ["berkshire"], ["a", "stock", "in Massachusetts called"], ["shares of"], 3),
 ("niedopalek", "He called stocks like that cigar butts: one last free puff, and then you throw them away.",
  "He called stocks like that cigar butts: one last free puff, then you throw them away.",
  ["niedopalek"], ["and"], [], 1),
 ("stanton", "In 1964, the mill's boss asked what he'd sell his shares for. Eleven and a half, Buffett said. Fine, we have a deal.",
  "In 1964, the mill's boss asked what he'd sell his shares for. Eleven and a half, Buffett said. Fine, we have a deal.",
  ["stanton", "umowa"], [], [], 0),
 ("list", "Then the written offer arrived: eleven and three-eighths. He had chiseled Buffett for an eighth of a dollar.",
  "Then the written offer arrived: eleven and three-eighths. He had chiseled Buffett for an eighth of a dollar.",
  ["list", "dluto"], [], [], 0),
 ("przejecie", "It made Buffett mad. He bought more shares, took control of the company, and fired the boss.",
  "It made Buffett mad. He bought more shares, took control of the company, and fired the boss.",
  ["wscieklosc", "przejecie"], [], [], 0),
 ("m200", "Decades later, he called it his two-hundred-billion-dollar mistake. What kept the sinking mill from dragging him under?",
  "Decades later, he called it his two-hundred-billion-dollar mistake. What kept the sinking mill from dragging him under?",
  ["m200", "tonie"], [], [], 0),
 ("mlyn_traci", "Because in 1967, he took cash out of the losing mill and bought an insurance company in Omaha.",
  "Because in 1967, he took cash from the losing mill and bought an insurance company.",
  ["mlyn_traci"], ["out of", "in Omaha"], ["from"], 3),
 ("float", "Insurance came with float: customers pay today, claims come years later, and the money in between can be invested.",
  "Insurance came with float. Customers pay today, claims come years later, and the money in between can be invested.",
  ["float", "beczka"], [], [], 0),
 ("munger", "His friend Charlie Munger pushed him to stop hunting for cigar butts, and buy wonderful businesses at fair prices.",
  "His friend Charlie Munger pushed him to stop hunting for cigar butts. Instead, buy wonderful businesses at fair prices.",
  ["munger", "wspaniale"], ["and"], ["Instead"], 0),
 ("sees", "In 1972, he paid twenty-five million dollars for a candy company, See's, and the chocolate kept paying him back for decades.",
  "In 1972, he paid twenty-five million for See's Candies. The chocolate kept paying him back for decades.",
  ["sees", "czekoladki"], ["dollars", "a candy company", "and"], ["Candies"], 4),
 ("post", "In 1973, he bought a big stake in the Washington Post, the very paper he'd once delivered on his bike.",
  "In 1973, he bought into the Washington Post, the paper he'd delivered as a boy.",
  ["post"], ["big stake in", "very", "once", "on his bike"], ["into", "as", "boy"], 5),
 ("pani_b", "In 1983, he bought most of a huge furniture store from Rose Blumkin, an eighty-nine-year-old immigrant, on a handshake.",
  "In 1983, he bought most of Rose Blumkin's furniture store on a handshake.",
  ["pani_b"], ["a huge", "from", "Blumkin an eighty-nine-year-old immigrant"], ["Blumkin's"], 9),
 ("grizzly", "He wrote that he'd rather wrestle grizzlies than compete with Mrs. B.",
  "He wrote that he'd rather wrestle grizzlies than compete with Mrs. B.",
  ["grizzly"], [], [], 0),
 ("koniec_mlyna", "In 1985, twenty years after the takeover, he finally shut down the mills.",
  "In 1985, twenty years after the takeover, he finally shut down the mills.",
  ["koniec_mlyna"], [], [], 0),
 ("cola88", "In 1988, he started buying Coca-Cola stock, the same drink he'd sold as a boy of six.",
  "In 1988, he started buying Coca-Cola stock, the drink he'd sold at six.",
  ["cola88"], ["same", "as a boy of"], ["at"], 4),
 ("cwierc", "He drank about five Cokes a day, and liked to say he was one-quarter Coca-Cola.",
  "He drank five Cokes a day and called himself one-quarter Coca-Cola.",
  ["cwierc"], ["about", "liked to say he was"], ["called himself"], 4),
 ("naprzeciwko", "At ninety-five, Mrs. B fell out with her family, quit, and opened a rival store across the street. He bought that one too.",
  "At ninety-five, Mrs. B fell out with her family, quit, and opened a rival store across the street. He bought that one too.",
  ["naprzeciwko", "kupil_tez"], [], [], 0),
 ("geico96", "In 1996, Berkshire took over all of GEICO, forty-five years after a janitor let a student in on a Saturday.",
  "In 1996, Berkshire took over all of GEICO, forty-five years after that Saturday.",
  ["geico96"], ["a janitor let a student in on a"], ["that"], 7),
 ("oracle", "By then they called him the Oracle of Omaha, and every spring thousands flew in to hear him answer questions for hours.",
  "By then they called him the Oracle of Omaha. Every spring, thousands flew in to hear him answer questions for hours.",
  ["oracle", "tysiace"], ["and"], [], 1),
 ("rozdaje_b", "In 2006, he pledged most of his fortune to charity. His reason: more than one percent wouldn't make his family any happier.",
  "In 2006, he pledged most of his fortune to charity. His reason: more than one percent wouldn't make his family any happier.",
  ["rozdaje_b", "jeden_procent"], [], [], 0),
 ("najbogatszy_b", "In 2008, the year he went shopping in the crash, Forbes ranked him the richest man in the world. He stayed put.",
  "In 2008, Forbes ranked him the richest man in the world. He stayed put.",
  ["najbogatszy_b", "zostal"], ["the year he went shopping in the crash"], [], 8),
 ("krzeslo", "In 2023, Charlie Munger died, weeks before turning one hundred. Buffett called him the architect of Berkshire.",
  "In 2023, Charlie Munger died, weeks before turning one hundred. Buffett called him the architect of Berkshire.",
  ["krzeslo", "architekt"], [], [], 0),
 ("przekazanie", "On New Year's Day 2026, at ninety-five, he stepped down as CEO and handed the keys to Greg Abel.",
  "On New Year's Day 2026, at ninety-five, he handed the CEO job to Greg Abel.",
  ["przekazanie"], ["stepped down as", "and", "keys"], ["job"], 4),
 ("smierc", "Warren Buffett died on December first, 2026, at ninety-six.",
  "Warren Buffett died on December first, 2026, at ninety-six.",
  ["smierc"], [], [], 0),
 ("kula", "He once said: life is like a snowball. The important thing is finding wet snow and a really long hill.",
  "He once said: life is like a snowball. The important thing is finding wet snow and a really long hill.",
  ["kula", "zbocze"], [], [], 0),
 ("b_koniec", "He called that house the third best investment he ever made. His top two? Wedding rings.",
  "He called that house the third best investment he ever made. His top two? Wedding rings.",
  ["b_koniec", "obraczki"], [], [], 0),
]



def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = txt.replace(k, v)
    return txt


def slowa_kwestii(txt):
    """Słowa kwestii tak, jak mówi je lektor: liczby słownie, łącznik dzieli słowo („thirty-one” → thirty, one)."""
    return re.findall(r"[A-Za-zÀ-ž0-9']+", slownie(txt))


LEKTOR = Path(__file__).resolve().parents[4] / "output/warren-buffett/lektor_en"  # klon głosu autora, poza repo
BEZ_NAGRAN = [False]  # True: długości z tempa lektora (TEMPO_EN), w którym ułożono akcję ujęć


def nagranie(dzwiek):
    """Długość nagranej kwestii (lektor_en/<klucz>.json) albo None, gdy jeszcze jej nie ma albo tekst się zmienił."""
    txt = kwestia(dzwiek)
    for f in LEKTOR.glob("*.json") if txt and LEKTOR.exists() and not BEZ_NAGRAN[0] else ():
        if f.name.endswith(".slowa.json"):
            continue
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") == txt and "duration" in meta:
            return meta["duration"]
    return None


KLUCZ_KWESTII = {}


def okno_tempa(dzwiek, hak=False):
    """(start, długość) kwestii według tempa lektora — rytm, w którym ułożono akcję."""
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    if not KLUCZ_KWESTII:
        KLUCZ_KWESTII.update({kwestia(x[5]): x[0] for _n, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh})
    return (ODDECH.get(KLUCZ_KWESTII.get(txt), 0.4 if hak else 0.6), len(slowa_kwestii(txt)) / TEMPO_EN)


def okno_kwestii(dzwiek, hak=False):
    """(start, długość) kwestii w ujęciu: oddech, potem nagranie lektora — a zanim powstanie, tempo lektora."""
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def _norm(s):
    return re.sub(r"[^a-z0-9']", "", s.lower())


def slowa_nagrania(dzwiek):
    """Początki słów nagranej kwestii (s od początku nagrania), po jednym na słowo `slowa_kwestii(kwestia)` — z Whispera
    (lektor_en/<klucz>.slowa.json). None, gdy nagrania albo czasów słów nie ma (Joulupukki, reżyser 4.12.2026: zdarzenie
    na słowie stoi w chwili, w której lektor naprawdę to słowo mówi)."""
    import difflib
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    for f in LEKTOR.glob("*.slowa.json"):
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") != txt:
            continue
        ws = [_norm(s) for s in slowa_kwestii(txt)]
        rt = [(_norm(p), w["a"]) for w in meta["slowa"] for p in slowa_kwestii(w["w"])]
        sm = difflib.SequenceMatcher(a=ws, b=[x[0] for x in rt], autojunk=False)
        m = {}
        for a, b, n in sm.get_matching_blocks():
            for j in range(n):
                m[a + j] = rt[b + j][1]
        if not m:
            return None
        dl = nagranie(dzwiek) or max(m.values()) + 0.4
        out, znane = [], sorted(m.items())
        for i in range(len(ws)):  # słowo bez dopasowania: między sąsiadami z dopasowaniem
            if i in m:
                out.append(m[i])
                continue
            lo = max(((k, v) for k, v in znane if k < i), default=(-1, 0.0))
            hi = min(((k, v) for k, v in znane if k > i), default=(len(ws), dl))
            out.append(lo[1] + (hi[1] - lo[1]) * (i - lo[0]) / (hi[0] - lo[0]))
        return out
    return None


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk). Sąsiednie ujęcia różnią się co
    najmniej o ¼ s (Podręcznik, „Rytm” 2)."""
    out, prev = [], None
    for n, _, _, sceny in AKTY:
        k = 0
        for si, (_, _, beaty) in enumerate(sceny):
            for bi, (_, shots) in enumerate(beaty):
                for ui, (klucz, kadr, ruch, sec, opis, dzwiek) in enumerate(shots):
                    k += 1
                    if sec is None:
                        hak = klucz in HAK
                        granica = ("ujecie" if ui < len(shots) - 1 else "beat" if bi < len(beaty) - 1
                                   else "scena" if si < len(sceny) - 1 else "akt")
                        start, mowa = okno_kwestii(dzwiek, hak)
                        pauza = PAUZA_UJ.get(klucz, HAK_PAUZA if hak else PAUZA_PO_AKT.get(n, PAUZA_PO)[granica])
                        sec = round(start + mowa + pauza + WYDLUZ.get(klucz, 0.0), 1)
                        if prev is not None and abs(sec - prev) < 0.25:
                            sec = round(prev + 0.3, 1)
                    prev = sec
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def kontrola_rytmu(rows=None):
    """Uwagi o rytmie (Wytyczne 1.9): (1) samotne krótkie ujęcie (< 3 s) między dwoma długimi (> 6 s) poza zapowiedzią;
    (2) trzy ujęcia z rzędu o długościach w przedziale 0,6 s; (3) ujęcie z kwestią bez co najmniej dwóch chwil wydarzeń
    w sekundach; (4) odcinek bez zmiany w kadrze (cięcie, wydarzenie, gag) dłuższy niż 4,5 s w akcie I, 3,5 s dalej."""
    rows = rows or ujecia()
    uw = []
    for i, r in enumerate(rows):
        if r[2].startswith("zap_"):
            continue
        if 0 < i < len(rows) - 1 and r[5] < 3.0 and rows[i - 1][5] > 6.0 and rows[i + 1][5] > 6.0:
            uw.append(f"{r[2]}: samotne krótkie ujęcie {r[5]} s między {rows[i - 1][5]} a {rows[i + 1][5]} s")
        if i >= 2 and not rows[i - 2][2].startswith("zap_") and max(x[5] for x in rows[i - 2:i + 1]) - min(x[5] for x in rows[i - 2:i + 1]) < 0.6:
            uw.append(f"{r[2]}: trzy ujęcia z rzędu tej samej długości ({', '.join(str(x[5]) for x in rows[i - 2:i + 1])})")
        chwile = sorted(float(x.replace(",", ".")) for x in re.findall(r"(\d+(?:,\d+)?) s\b", r[6]))
        if kwestia(r[7]) and len(chwile) < 2:
            uw.append(f"{r[2]}: kwestia bez co najmniej dwóch wydarzeń w opisie")
        if kwestia(r[7]) and r[2] != "tytul":
            pkt = [0.0] + [c for c in chwile if c < r[5]] + [r[5]]
            najd = max(b - a for a, b in zip(pkt, pkt[1:]))
            limit = 3.5 if r[0] >= 2 else 4.5
            if najd > limit:
                uw.append(f"{r[2]}: {najd:.1f} s bez zmiany w kadrze (najwyżej {limit} s)")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    mowa = sum(okno_kwestii(r[7])[1] for r in rows)
    for n, t, *_ in AKTY:
        a = [r for r in rows if r[0] == n]
        print(f"akt {n} {t:28s} {len(a):3d} ujęć {sum(r[5] for r in a):6.1f} s")
    print(f"razem {len(rows)} ujęć, {int(total // 60)}:{total % 60:04.1f}, lektor {mowa:.0f} s ({mowa / total:.0%}), "
          f"bez słów {sum(1 for r in rows if not kwestia(r[7]))} ujęć, słów {sum(len(slowa_kwestii(kwestia(r[7]))) for r in rows)}")
    uw = kontrola_rytmu(rows)
    print(f"kontrola rytmu: {len(uw)} uwag")
    for u in uw:
        print("  -", u)

