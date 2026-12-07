"""Rozpiska filmu o Joulupukki — „Before Santa, a Goat Knocked on Your Door” (teatr papierowy, EN): akt → scena → beat → ujęcie.

Źródło: szkic B „Puk, puk”, wybór reżysera 2.12.2026: „Ja bym wziął B a te piwo zamienił na grzane wino” (po ocenie Gemini:
„Najlepiej wypada B”). Wygenerowana raz z `szkice/b/szkic.json`; od teraz to jest jedyne źródło (szkic się z niej nie odbudowuje).
- **Grzane wino zamiast piwa**: w dzisiejszym domu (hak, gagi) kozioł chce grzanego wina; w XIX w. lektor mówi „something to
  drink” — glögi przyszło do Finlandii ok. 1900, a w każdym domu pije się je od lat 60.–70. (księga D2), a źródła mówią
  o osadzie piwa z beczki (Public Domain Review). Na obrazie z XIX w. dzban i beczka, bez kufli.
- **Gemini (wiążące)**: ok. 5:30, cięcie co 3–5 s (ujęcie dłuższe niż 5 s ma w opisie „CIĘCIE na inny plan” na słowie),
  żaden kadr bez zmiany dłużej niż ok. 4,5 s, pętla z pytaniem co ok. minutę; zdjęcie z 1928 jako ostry akcent 1–2 s
  (ujęcie „foto”, czeka na zgodę reżysera na pobranie — do tego czasu karta zastępcza).
- **Ujęcie = kwestia + 2–4 wydarzenia na słowach** (sekundy w opisie, Wytyczne 1.9), gag w pauzie po kwestii; zapowiedź
  i kurtyna bez wydarzeń w sekundach.
- Pierwszy konflikt ok. 0:18 (kozioł w progu), akcje w `AKCJA`, pętle: 0:36, 1:41, 2:53, 4:13.

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — nazwa funkcji ujęcia w output/joulupukki (`s_<klucz>`);
- kadr: TYT karta, PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal;
  ruch: stat, naj (najazd), odj (odjazd), pan (panorama), jaz (jazda za postacią), szarp (szarpnięcie);
- sekundy — None: długość z kwestii (oddech + słowa / TEMPO_EN + pauza po kwestii według granicy + WYDLUZ); liczba:
  ujęcie bez słów albo długość ustawiona ręką;
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku;
- sekundy wydarzeń w opisie to czas akcji (tempo lektora, tak liczy kod ujęć: `sl`, `po_kw`); w Studio opis ujęcia pokazuje
  je przeliczone na oś ujęcia z prawdziwym nagraniem (`render.opis_na_osi`), czyli w tych samych sekundach co markery
  reżysera (3.12.2026).
"""
import json
from pathlib import Path


N = None
AKTY = [
 (0, "Prologue",
  "Zapowiedź 6 s z lektorem od pierwszej sekundy (skróty najmocniejszych akcji) i krótka kurtyna startu z pytaniem; zaraz po niej akt I zaczyna się w akcji w dzisiejszym domu (bez kurtyny przed aktem I).",
  [
   ("Zapowiedź", "Skróty najmocniejszych ujęć filmu", [
     ("Zapowiedź — skróty", [
      ("zap_stroj", "PP", "szarp", 0.7,
       "skrót ujęcia „stroj”: maska z kory spada chłopakowi na twarz; uderzenie na cięciu · lektor od 0,2 s, kwestia biegnie przez całą zapowiedź",
       "L: Finland's Santa knocks on the front door. The first one who knocked was a goat."),
      ("zap_stol", "PP", "szarp", 0.4,
       "skrót ujęcia „stol”: kozioł porywa dzban ze stołu i pije; uderzenie na cięciu",
       "uderzenie"),
      ("zap_zloto", "PP", "szarp", 0.7,
       "skrót ujęcia „zloto”: sakiewka złota leci przez okno; uderzenie na cięciu",
       "uderzenie"),
      ("zap_dzieci", "PP", "szarp", 0.4,
       "skrót ujęcia „psoty”: sanie z gospodarzem zjeżdżają z górki, kozły patrzą; uderzenie na cięciu",
       "uderzenie"),
      ("zap_bari", "PP", "szarp", 0.7,
       "skrót ujęcia „bari”: mnich ciska sandałem za łodzią marynarzy z relikwiami; uderzenie na cięciu",
       "uderzenie"),
      ("zap_komin", "PP", "szarp", 0.4,
       "skrót ujęcia „ameryka”: Mikołaj nurkuje głową w komin, renifery patrzą; uderzenie na cięciu",
       "uderzenie"),
      ("zap_policzek", "PP", "szarp", 0.7,
       "skrót ujęcia „policzek”: PLASK! na soborze; uderzenie na cięciu",
       "uderzenie"),
      ("zap_korva", "PP", "szarp", 0.4,
       "skrót ujęcia „korva”: góra-ucho porusza się; uderzenie na cięciu",
       "uderzenie"),
      ("zap_gavle", "PP", "szarp", 0.7,
       "skrót ujęcia „gavle”: słomiany kozioł staje w płomieniach; uderzenie na cięciu",
       "uderzenie"),
      ("zap_futro", "PP", "szarp", 1.0,
       "skrót ujęcia „futro”: kosmaty Mikołaj ryczy na dzieci; uderzenie na cięciu; ściemnienie",
       "uderzenie"),
     ]),
   ]),
   ("Kurtyna", "Kurtyna startu rozsuwa się na dzisiejszy pokój z drzwiami w Wigilię", [
     ("Kurtyna startu", [
      ("tytul", "TYT", "naj", 2.8,
       "dzisiejszy pokój w Wigilię: choinka, piec kaflowy, okno ze świecznikiem, garnek grzanego wina na stole (para) · 0,1 s kurtyna rozsuwa się na gotowy pokój z całą rodziną (reżyser 4.12: w „b_wigilia” nikt nie może pojawić się znikąd): mama wyciera stół ręcznikiem, tata przy oknie, chłopiec podskakuje, dziewczynka przy drzwiach (bohaterka haka), rudy kot śpi pod piecem, miotła oparta o ścianę · 1,1 s »presents«: mama trze stół, chłopiec skacze wokół choinki, dziewczynka podskakuje z ręką w górze · 2,0 s dziewczynka odwraca się w stronę drzwi (pukanie pada dopiero w „b_wigilia”); ujęcie 2,8 s zamiast 4,1 s (Gemini 4.12: „mało ruchu, wytnij 2–3 s statycznego stania w pokoju”)",
       "L: And it didn't come with presents."),
     ]),
   ]),
  ]),
 (1, "The Goat at the Door",
  "Hak w akcji: w Wigilię fiński Mikołaj puka do drzwi, a w progu staje kozioł sprzed 150 lat i bierze się za grzane wino (dzisiejszy dom); nazwa Joulupukki = Christmas goat; jedno pytanie (jak chciwy kozioł stał się najmilszym gościem roku) i zawieszka „Finland, 1800s”. Potem nuuttipukki: przebieranie 13 stycznia, od domu do domu, napitek z dna beczki, psoty, anonimowość, zdjęcie z 1928; pętla: biskup z ciepłego południa.",
  [
   ("Wigilia dziś", "Dzisiejszy pokój z choinką i drzwiami wejściowymi; dom z zewnątrz w zamieci", [
     ("Puk, puk", [
      ("b_wigilia", "PO", "naj", N,
       "ciąg „tytul”: ten sam pokój, ta sama rodzina na tych samych miejscach; na stole garnek grzanego wina z dużą etykietą ALCOHOL-FREE (marker 1,07 s) · od pierwszej klatki mama wyciera stół ręcznikiem, tata sięga do świecznika w oknie · 0,6 s »Christmas Eve«: świeczki od jego ręki zapalają się mocniej · 2,2 s »Santa«: dzieci odwracają się do pieca, dziewczynka pokazuje rurę · 3,3 s »chimney«: CIĘCIE na piec: z paleniska sypie się sadza na pusty dywan — nikt nie przychodzi kominem (marker „kurz stąd”) · 4,6 s »knocks«: CIĘCIE na drzwi: PUK, PUK, PUK — drzwi puchną w rytm, tabliczka KNOCK KNOCK KNOCK! (odjeżdża przed cięciem); dzieci biegną do drzwi, rodzice odwracają głowy, dziewczynka kładzie dłoń na klamce (tak zaczyna się „b_prog”)",
       "L: On Christmas Eve in Finland, Santa doesn't come down the chimney. He knocks on the front door."),
      ("b_prog", "PP", "szarp", N,
       "ciąg „b_wigilia”: dziewczynka z dłonią na klamce, chłopiec za nią, rodzice przy stole, miotła oparta o ścianę; kozioł z XIX w. wchodzi w dzisiejszy dom · 0,6 s »open«: dziewczynka otwiera drzwi, wpada zamieć, odskakuje · 1,8 s »hundred and fifty years«: CIĘCIE: światło z ciepłego robi się sine, za progiem sina noc i zamieć; z głębi zamieci zbliża się ciemna sylwetka z rogami i kubkiem (próg nie stoi pusty) · 4,3 s: sylwetka wchodzi w światło — w progu kozioł w kożuchu i masce z kory, z pustym kubkiem; 4,5 s »horns«: tata chwyta miotłę spod ściany, rudy kot spod pieca daje nogę · 5,8 s »take«: CIĘCIE: kozioł idzie prosto do parującego garnka grzanego wina (etykieta ALCOHOL-FREE); dzieci chowają się pod stół, mama cofa się z ręcznikiem, tata zastawia drogę miotłą · 7,3 s po kwestii: GAG w 1,2 s (Gemini 4.12: „skróć powolne gesty kozłów przy stole”, ujęcie krótsze o 1,2 s): kozioł grzecznie odbiera tacie miotłę i wiesza ją na wieszaku, wraca do garnka i bierze chochlę (tak zaczyna się „b_nazwa”)",
       "L: But open that door a hundred and fifty years ago, and the visitor had horns, and came to take, not to give."),
     ]),
     ("Kozioł w domu", [
      ("b_nazwa", "PŚ", "naj", N,
       "ciąg „b_prog”, sine światło: kozioł z kubkiem i chochlą przy garnku, tata za stołem (już bez miotły), dzieci pod stołem, mama z ręcznikiem z prawej, miotła na wieszaku · od pierwszej klatki kozioł chlipie grzane wino prosto z chochli i odchyla się przy dużym łyku, dzieci wyglądają spod obrusa; 1,6 s tata sięga po chochlę, kozioł się uchyla (Gemini 4.12: „powolne gesty przy stole”) · 3,9 s »Joulupukki«: CIĘCIE: na nitce zjeżdża tabliczka JOULUPUKKI · 6,3 s »Christmas goat«: obok niej druga tabliczka „= CHRISTMAS GOAT” (razem czytają się jak równanie); z drzwiczek pieca w kłębie sadzy wypada drugi kozioł (reżyser 3.12, marker 6,77 s: „ma wypaść z dziury w kominku na dole”), tata podnosi ręce, mama okłada go ręcznikiem · 7,7 s po kwestii: GAG: kozioł z garnkiem grzanego wina pod pachą idzie do drzwi i kłania się jak gość — garnek z etykietą cały w kadrze (tak zaczyna się „b_pytanie”)",
       "L: Finland never forgot that goat. Its Santa is still called Joulupukki, which means Christmas goat."),
      ("b_pytanie", "PO", "naj", N,
       "skok przed ten sam dom, z zewnątrz, w zamieci — bez kurtyny · od pierwszej klatki z otwartych drzwi wychodzi kozioł z garnkiem (w „b_nazwa” poszedł do drzwi) i wskakuje na sanie, za nim wybiega drugi kozioł; plan bliski na kozły przy saniach (reżyser 3.12) · 1,0 s »greedy goat«: kozły odjeżdżają saniami — kozioł z garnkiem powozi, drugi pcha; tabliczka „HE'S DRIVING THE SLEIGH!” (grzane wino bezalkoholowe — reżyser 3.12); kamera jedzie za saniami · 2,6 s »kindest visitor«: CIĘCIE: drzwi się zamykają, światło w progu gaśnie, świeczka w oknie migocze; kamera jedzie powoli do okna, zamieć gęstnieje w wir (reżyser 4.12: do końca ujęcia coś się dzieje) · 3,8 s »year«: na nitce zjeżdża zawieszka „Finland, 1800s”, obraz gaśnie w śnieżnym wirze",
       "L: How did a greedy goat turn into the kindest visitor of the year?"),
     ]),
   ]),
   ("Wieś, XIX w.", "Droga przez wieś o zmierzchu; obora przy latarni", [
     ("Przebieranie", [
      ("wies", "PO", "jaz", N,
       "skok o 150 lat (po „Finland, 1800s”): droga przez wieś o zmierzchu, domy w trzech planach, spichlerz na palach, studnia z żurawiem, dym z kominów · od pierwszej klatki piątka chłopaków dokazuje na drodze (ci sami, którzy w „stroj” przebierają się w oborze) · 1,1 s »Christmas ended«: z drzwi chaty wylatuje choinka i ląduje w zaspie (13 stycznia wynosi się święta z domu), zawieszka „JANUARY 13” · 3,7 s »young men«: CIĘCIE bliżej: chłopcy zrywają się do biegu, pies na nich szczeka „WOOF!” · 4,4 s »across Finland«: szerzej: biegną w prawo do obory i znikają za prawą kulisą, pies za nimi · 5,0 s »turned into goats«: CIĘCIE na oborę: wrota trzaskają (BANG!), obora drży, z dachu sypie się śnieg · 5,7 s: GAG: pies podkula ogon i ucieka „YIP!” (reżyser 4.12: wcześniej chłopcy wyskakiwali zza zaspy już jako kozły, a w „stroj” przebierali się od nowa — teraz przebranie widać raz, w oborze)",
       "L: When Christmas ended, on the thirteenth of January, young men across Finland turned into goats."),
      ("stroj", "PŚ", "naj", N,
       "wnętrze obory, do której we „wies” wbiegli chłopcy, latarnia · od pierwszej klatki ta sama piątka wpada z lewej (kierunek biegu jak we „wies”) i staje w kręgu latarni; chłopak z przodu przebiera się na oczach widza, a pozostali przy każdej części stroju podskakują z rękami w górze (Gemini 4.12: „zbyt długie stanie i machanie ręką w jednej linii”) · 1,6 s »inside out«: CIĘCIE bliżej: kożuch obraca się futrem na wierzch · 3,3 s »birch bark«: CIĘCIE na twarz: maska z kory opada na twarz · 4,4 s »horns«: CIĘCIE: rogi zjeżdżają na nitce i wskakują na głowę, z belki sypie się siano — z kłębu siana dwaj chłopcy z lewej wychodzą już w strojach kozłów · 5,5 s: CIĘCIE szerzej: chłopak podskakuje i chwali się strojem (Gemini 3.12: „strój statyczny, wolny”); 5,9 s w drugim kłębie siana przebierają się sąsiad i chłopak z prawej · 6,9 s »sauna whisk«: CIĘCIE nisko: pęk brzozowych witek przypina się jako ogon · 8,6 s po kwestii: GAG: CIĘCIE szeroko: ogon-witka merda i chlasta sąsiada po nosie, „OUCH!” — na końcu cała piątka w strojach kozłów (w nich maszeruje w „drzwi”)",
       "L: They wore fur coats inside out, masks of birch bark, horns on their heads, and sometimes a sauna whisk for a tail."),
     ]),
   ]),
   ("Chata", "Chata nocą z zewnątrz, izba przy stole z resztkami, podwórze z drwami i saniami", [
     ("Od drzwi do drzwi", [
      ("drzwi", "PP", "naj", N,
       "skok: noc, pierwszy dom, chata z latarnią nad drzwiami · od pierwszej klatki ta sama piątka kozłów co w oborze, w tych samych strojach, brnie przez zaspy pod chatę (prowadzi kozioł z kijem) · 0,9 s »marched«: ok. 2,0 s dochodzą pod drzwi · 2,8 s »pounding«: kozioł trzy razy wali końcem kija w drzwi w rytm PUK-PUK-PUK, drzwi drżą (reżyser 3.12, marker: „tu masz uderzać tym końcem patyka”) · 3,9 s »demanding«: CIĘCIE: drzwi otwierają się do końca, z ciepłej sieni wychodzi gospodarz i podsuwa kozłom talerz z ośćmi (marker: „otwórz drzwi do końca, po czym ma z nich wyjść ten gość”) · 6,2 s po kwestii: GAG: czapa śniegu zsuwa się z dachu i spada kupą prosto na kozły, „FLUMP!”",
       "L: Then they marched from house to house, pounding on doors and demanding whatever was left of the feast."),
      ("stol", "PŚ", "szarp", N,
       "skok do izby tej samej chaty: stół z resztkami uczty (szynka, zapiekanki, śledź), beczka, gospodyni (ocena Gemini 3.12: częstsze cięcia, drobne rekwizyty) · od pierwszej klatki dwa kozły z bandy otrzepują się ze śniegu, który spadł na nich z dachu w „drzwi”, i dopadają stołu · 1,1 s »most«: CIĘCIE: drugi kozioł porywa kość szynki · 1,9 s »something«: gospodyni trzepie go drewnianą łyżką, „THWACK!” · 2,3 s »drink«: CIĘCIE: kozioł chwyta dzban ze stołu i pije · 3,0 s odrzuca pusty dzban za stół, obraca się i przechodzi za stołem do beczki, kamera jedzie za nim (reżyser 3.12, marker: „ma przejść z jednego miejsca na drugie, a nie przeteleportować się”) · 3,7 s »dregs«: przechyla beczkę · 4,4 s »bottom«: CIĘCIE na czop: mętny osad leci prosto do maski · 5,6 s zaraz po kwestii: GAG: CIĘCIE na świecę: beknięcie ją gasi, „BURP!”; ujęcie krótsze o 1,1 s (Gemini 4.12: „przytnij końcówkę przy beczce, nie ciągnij BURP”)",
       "L: What they wanted most was something to drink, down to the cloudy dregs at the bottom of the barrel."),
     ]),
     ("Psoty i maska", [
      ("psoty", "PO", "pan", N,
       "podwórze tej samej chaty nocą: stodoła, spichlerz, pies, sanie z płozami nad rampą (reżyser 3.12, marker: „podnieś sanki, żeby było widać te szyny”; ocena Gemini 3.12: częstsze cięcia) · od pierwszej klatki dwa kozły wylatują z prawej (wyrzuceni z izby po beknięciu) i lądują w śniegu; za nimi wybiega ten sam gospodarz co w „drzwi” · 2,4 s »troublemakers«: CIĘCIE na stos drew: kozioł wpada na stos, polana lecą; pies szczeka „WOOF! WOOF!” · 3,5 s »mischief«: CIĘCIE: sanie same suną z górki · 4,6 s »turned«: CIĘCIE szeroko: gospodarz z miotłą i pies gonią kozły w zaspę · 5,6 s po kwestii: GAG: CIĘCIE: sanie zabierają po drodze gospodarza",
       "L: Folklore remembers these goats as troublemakers who made mischief wherever they were turned away."),
      ("maska", "Z", "naj", N,
       "czwarty dom nocą (szary, z gankiem) z bliska, drzwi i latarnia · 0,6 s »Nobody«: kozioł łapie się za maskę z kory, po chwili zrywa ją i wyrzuca łukiem za siebie w lewo — pod maską twarz sąsiada (reżyser 3.12, marker 0,87 s: „złapał się za maskę i po chwili wyrzucił za siebie w lewo”; ten sam kożuch przez całe ujęcie) · 2,0 s »neighbour«: CIĘCIE na inny plan: gospodarz mruży oczy — tabliczka MATTI?! · 3,4 s »mask«: kozioł zasłania twarz dłonią i ucieka · 4,2 s po kwestii: GAG: MATTI?! (inscenizacja; źródła: przebrani zostawali anonimowi)",
       "L: Nobody was supposed to know which neighbour was hiding under the mask."),
      ("foto", "PŚ", "naj", N,
       "podwórze w wiosce w 1928, w dzień: spichlerz na palach, studnia z żurawiem; trzy inne kozły pozują przed aparatem na statywie, obok ludoznawca w meloniku; fakt: zdjęcia Toivo Kaukoranta, 1928, Lunkaa (Tammela) — Public Domain Review · 0,7 s »nineteen«: nad sceną zjeżdża na nitkach pusta rama fotografii · 3,1 s »camera«: MEGA FLESZ magnezji — cały kadr biały, z bieli wyłania się na cały kadr ok. 2,6 s (do 5,9 s) papierowa „fotografia” w sepii (reżyser 3.12: „ujęcie ze zdjęciem trochę dłużej i mega flesz na ekranie”) — trzy pozujące kozły, podpis „Tammela, 1928” (inscenizacja teatru; Gemini 3.12: zamiast planszy zastępczej; prawdziwe zdjęcie archiwalne tylko po zgodzie reżysera na pobranie) · 4,8 s (po »anyway«): CIĘCIE: z powrotem w teatrze, kozioł zasłania twarz dłonią · 5,1 s po kwestii: GAG: drugi kozioł pozuje z ręką na biodrze, tabliczka „CHEESE!”",
       "L: In 1928, though, a folklorist's camera caught a few of them anyway."),
     ]),
   ]),
   ("Jezioro", "Zamarznięte jezioro nocą z zorzą na nitkach", [
     ("Pętla 1", [
      ("koniec1", "PO", "odj", N,
       "zamarznięte jezioro nocą · od pierwszej klatki pięć kozłów wbiega na lód, każdy swoim tempem, i staje (Gemini 4.12: „za długi, zbyt równy marsz”); z różnymi dzbanami, każdy swoim krokiem: jeden pije w marszu, drugi wymachuje dzbanem, najmniejszy ślizga się na lodzie, czwarty wznosi toast (Gemini 3.12: „płot kozłów, jednostajne tempo”); na brzegu sauna · 1,8 s »destined«: CIĘCIE na inny plan (Gemini 4.12: „wejdź szybciej na zorzę i mitrę”): zorza rozwija się na nitkach i mieni się — wstęgi pulsują barwą, po nich płyną smugi światła (reżyser 3.12, marker: „te zorze niech się mienią”) · 4,2 s »Christmas«: na horyzoncie zaczyna wschodzić mitra · 5,6 s »bishop«: CIĘCIE na inny plan: zamiast księżyca stoi cała wyraźna mitra, kozły podskakują i zadzierają głowy; mitra — biała, ze złotymi lamówkami, czerwonym krzyżem i infułami, przed zorzą (reżyser 3.12: „zrób mitrę bardziej wyraźną”) · 7,3 s po kwestii: twarde cięcie na akt II (bez kurtyny i planszy, Gemini 3.12)",
       "L: Yet this pushy goat was destined to become the kindest gift-giver of Christmas, thanks to a bishop from the warm south."),
     ]),
   ]),
  ]),
 (2, "The Real Saint Nicholas",
  "Biskup Mikołaj z Miry (IV w.): legenda o złocie przez okno i pończochach, późna legenda o policzku na soborze, marynarze z Bari kradną kości (1087); scena przedzielona: święty przez okno, kozioł przez drzwi; pętla: podróż do Ameryki.",
  [
   ("Myra", "Port w słońcu: białe domy, morze, łodzie", [
     ("Biskup", [
      ("myra", "PO", "naj", N,
       "port w słońcu · od pierwszej klatki nad portem krąży mewa (zasiew gagu), rybak wyciąga sieć · 1,1 s »300s«: słońce zjeżdża nad morze, łodzie się kołyszą · 2,6 s »Nicholas«: CIĘCIE na inny plan: biskup z pastorałem wchodzi z lewej; podpis „Nicholas of Myra” · 4,0 s »port«: CIĘCIE na inny plan: przejazd po nabrzeżu — rybacy zdejmują czapki przed biskupem · 5,8 s »Turkey«: tabliczka „Myra · today's Turkey” · 6,7 s po kwestii: GAG: mewa siada mu na mitrze — łapami na samym czubku (reżyser 3.12, marker 7,20 s: „tu masz być dół tego ptaka”)",
       "L: In the 300s, a bishop named Nicholas lived in the port of Myra, in what is now Turkey."),
     ]),
   ]),
   ("Trzy córki", "Nocna uliczka z oknem; wnętrze domu ojca z paleniskiem", [
     ("Złoto przez okno", [
      ("ojciec", "PP", "naj", N,
       "nocna uliczka, dom z oknem · od pierwszej klatki ojciec wbiega z prawej przed dom · 1,4 s »poor man«: liczy na palcach · 2,5 s »three daughters«: CIĘCIE na inny plan: trzy głowy wyskakują w oknie jedna nad drugą · 3,5 s »no money«: ojciec odwraca pustą sakiewkę · 5,2 s po kwestii: GAG: z sakiewki w obłoczku kurzu wylatują mole — duże, trzepoczące ćmy z plamkami i czułkami (reżyser 3.12: „zaznacz te mole, żeby było widać, że to mole”)",
       "L: Legend says a poor man in town had three daughters and no money for their dowries."),
      ("zloto", "PŚ", "jaz", N,
       "ciąg „ojciec”: ta sama uliczka, ojciec przed domem, córki w oknie · od pierwszej klatki córki chowają się w oknie, a ojciec z pustą sakiewką odwraca się i wychodzi w prawo z kadru; z lewej wbiega biskup · 1,0 s »crept«: biskup skrada się na palcach, pastorał zahacza o sznur z praniem · 3,1 s »gold«: CIĘCIE na okno: sakiewka leci łukiem przez okno — brzdęk · 4,1 s po brzdęku córki wyskakują w oknie, środkowa unosi sakiewkę · 4,5 s »slipped away«: CIĘCIE szeroko (Gemini 4.12: „pusta ulica pod koniec”): w oknie córki z sakiewką, biskup ucieka za róg · 5,6 s po kwestii: GAG: pranie ciągnie się za pastorałem",
       "L: So Nicholas crept up at night, tossed a bag of gold through their window, and slipped away."),
      ("ponczochy", "Z", "naj", N,
       "wnętrze domu ojca, palenisko · ciąg „zloto”: od pierwszej klatki sakiewka rzucona przez okno spada na podłogę, turla się, monety się sypią · 0,8 s »later retellings«: CIĘCIE szerzej (okno, podłoga i pończochy w jednym planie): druga sakiewka od razu wpada przez okno (Gemini 4.12: „moneta stoi w ramce, przyspiesz lot”) · 2,0 s odbija się od sakiewki na podłodze i wysokim łukiem leci · 3,1 s »stockings«: CIĘCIE na inny plan: ląduje w pończosze nad paleniskiem, pończocha napina się · 5,2 s po kwestii: GAG: trzecia sakiewka trafia śpiącego ojca w głowę — BONK, sakiewka odbija się pod nogi, nad głową krążą gwiazdki, ojciec chwieje się; bez cięcia przy trafieniu, ujęcie o 1 s dłuższe (reżyser 3.12, marker 5,13 s: „dostaje tym w łeb i ma gwiazdki nad głową”; „bardzo dziwnie i szybko obciąłeś ujęcie po 5:00”)",
       "L: In later retellings, the gold landed in stockings drying by the fire."),
     ]),
   ]),
   ("Legendy", "Sala soboru; kościół w Myrze nocą z portem", [
     ("Policzek", [
      ("policzek", "PŚ", "szarp", N,
       "sala soboru (legenda, nie fakt — kwestia to mówi) · 1,5 s »much later legend«: biskupi w ławach kiwają się nad zwojami · 3,3 s »slapped«: CIĘCIE na inny plan: Mikołaj robi zamach — PLASK!, tabliczka SLAP! · 5,1 s »church council«: biskupi łapią się za mitry · 6,3 s po kwestii: GAG: heretyk kręci się jak bąk",
       "L: Another, much later legend claims he slapped a heretic in the middle of a church council."),
     ]),
     ("Kości", [
      ("bari", "PO", "pan", N,
       "kościół w Mirze nocą, przez łuk port i czekająca łódź; trzej marynarze z Bari wbiegają na palcach z prawej i stają za sarkofagiem · 1,0 s »bones«: CIĘCIE bliżej, bez łodzi w łuku (Gemini 4.12: „ciasno, żagiel zahacza o elementy”): unoszą wieko — jedna prosta płyta po skosie, obrót na lewym końcu, prawy koniec w ich dłoniach (reżyser 3.12, marker 2,07 s: „wieko ma być tak”) · 2,6 s drugi marynarz wyjmuje z wnętrza relikwiarz, złoty błysk · 3,6 s puszczają wieko — łoskot i kurz; na huk z lewej kulisy wbiega mnich z miotłą · 4,2 s »sailors«: CIĘCIE szerzej: marynarze uciekają z relikwiarzem w prawo, do portu, mnich goni ich z miotłą (Gemini 3.12: „powolne przesunięcia” — teraz biegną) · 6,0 s »Italy«: CIĘCIE na łuk: w łodzi trzej marynarze z relikwiarzem odpływają w dal, łódź maleje ku horyzontowi, żagiel łopocze · 6,8 s po kwestii: GAG: mnich ciska za łodzią sandałem — sandał wpada do morza tuż za rufą, plusk",
       "L: Even his bones had adventures: in 1087, sailors from Bari carried them off to Italy."),
     ]),
   ]),
   ("Dwaj goście", "Scena przedzielona w pół: Myra i śnieg", [
     ("Okno i drzwi", [
      ("zderzenie", "PO", "naj", N,
       "podział ekranu teatrzyku na pół (Gemini 1:15), ujęcie zrobione od nowa (reżyser 3.12: „nie wiadomo, skąd co leci; kozioł ma żonglować kijem” — każda rzecz w locie ma widoczny początek w dłoni i koniec) · od pierwszej chwili pośrodku zjeżdża pas kurtyny i dzieli scenę: z lewej Myra w słońcu (dom z trzema oknami), z prawej śnieg i chata · 1,8 s »two visitors«: zza kurtyny wychodzą dwaj goście — w lewo, na palcach, biskup (staje z boku domu, przodem do okien), w prawo, tupiąc, kozioł z kijem (staje z boku drzwi chaty; Gemini 3.12: „biskup przesuwa się i zasłania elementy”) · 3,3 s »saint«: biskup wyjmuje zza pazuchy sakiewkę · 4,7 s »window«: CIĘCIE na lewą połowę: zamach i sakiewka leci łukiem w środkowe okno — CLINK! · 6,1 s »goat«: CIĘCIE na prawą połowę: kozioł podrzuca kij i łapie · 7,1 s »door«: CIĘCIE bliżej: trzy razy wali końcem kija w drzwi chaty · 7,8 s po kwestii: GAG: CIĘCIE szeroko: kozioł żongluje kijem — dwa podrzuty z obrotami, łapie i kłania się, „TA-DA!”",
       "L: So now winter had two visitors: a saint who came quietly through the window, and a goat who pounded on the door."),
      ("koniec2", "PO", "pan", N,
       "ciąg „zderzenie”: ta sama przedzielona scena, biskup przy domu Miry, kozioł z kijem przy chacie (kłania się po TA-DA!) · od pierwszej klatki kurtyna środkowa odjeżdża w górę, spod rampy wyjeżdża pas morza; z lewej kulisy wpływa statek i staje przy brzegu Miry · 2,5 s »long trip«: biskup wskakuje na pokład, statek stoi przy brzegu i kołysze się (Gemini 4.12: „łódka za długo przesuwa się na dole”), kozioł zostaje i macha mu kijem na pożegnanie, tabliczka BYE! · 3,4 s »America«: na burcie tabliczka NICHOLAS · 5,1 s »new name«: tabliczka obraca się na SANTA CLAUS · 6,3 s »new body«: na prawym żaglu rośnie cień krępego, brzuchatego Mikołaja · 7,2 s »new coat«: żagle robią się czerwone, statek rusza i szybko odpływa za lewą kulisę — żagiel mija drzewko w ułamku sekundy (Gemini 4.12: „żagiel zachodzi na drzewko”) (w „ameryka” wpływa z prawej — ten sam kierunek ruchu) · reżyser 4.12: kozioł nie znika na cięciu z „zderzenie” (był 2:37.96, a 2:38.16 już go nie było); przemiana biskupa jest jedna — na dachu w „ameryka”",
       "L: Then the bishop went on a very long trip, to America, and came back with a new name, a new body and a new coat."),
     ]),
   ]),
  ]),
 (3, "The Red Coat",
  "Trzy skoki (Gemini 3.12: „ogranicz akt 3 do 2–3 mocnych skoków”): Ameryka — wiersz z 1823 (sanie, renifery, komin) i Thomas Nast (prezenty dla żołnierzy, coraz pękatszy i weselszy); Finlandia — kozioł zamienia branie na dawanie, ale sto lat temu w kożuchu jeszcze straszy dzieci; Laponia — 1927 wujek Markus w radiu: Korvatunturi; pętla: czemu wciąż kozioł?",
  [
   ("Ameryka", "Dachy Nowego Jorku nocą; obóz w śniegu", [
     ("Sanie i komin", [
      ("ameryka", "PO", "pan", N,
       "dachy Nowego Jorku nocą, od pierwszej klatki — twarde cięcie z aktu II, bez kurtyny i bez budowy dekoracji (Gemini 3.12): od pierwszej klatki z prawej wlatuje nad dachy statek z „koniec2” (czerwone żagle, SANTA CLAUS na burcie), 1,0 s biskup zeskakuje z pokładu na dach przy kominie, statek odlatuje w lewo · 2,8 s »Santa Claus«: biskup obraca się trzy i pół raza w 1,7 s (Gemini 4.12: „skoki między stanami skokowe” — w 1 s pół obrotu trwało niecałe 2 klatki) — co pół obrotu, na krawędzi kartki, miga Mikołaj w czerwieni, spirala złotych gwiazdek, czerwona poświata, na koniec obłok i błysk; zostaje Mikołaj (reżyser 3.12, marker 2,60 s: „3x go obróć i lepiej przekształć, lepsze efekty”) · 5,7 s »poem«: CIĘCIE na inny plan: przejazd w bok po dachach · 6,5 s »sleigh«: sanie zjeżdżają na nitkach przodem do Mikołaja · 7,5 s »reindeer«: renifery wskakują po kolei tuż obok Mikołaja, wyżej i więksi, spięte złotymi lejcami (marker 8,67 s: „niech będą bliżej Mikołaja i wyżej i większe mają być troszkę”) · 8,6 s »chimney«: CIĘCIE na inny plan: Mikołaj skacze saltem do góry nogami, głową w komin (szeroki komin), i utyka — wystają nogi (marker 9,10 s: „jak skacze obróć go do góry nogami, głową do komina”) · 9,4 s po kwestii: GAG: renifery zawracają głowami naprzód, wolny lejc zaczepiają mu o pas i ciągną za tułów (marker 9,10 s: „niech go ciągną głowami za tułów”) — trzy szarpnięcia, POP! obłok sadzy, Mikołaj wylatuje saltem i ląduje na nogach, renifery lecą na nosy",
       "L: In America, Saint Nicholas became Santa Claus, and in 1823 a poem gave him a sleigh, eight reindeer and a chimney."),
     ]),
     ("Nast", [
      ("oboz", "PŚ", "szarp", N,
       "obóz Unii w śniegu, rząd żołnierzy rozbity na szybkie cięcia (Gemini 3.12) · 0,0 s zbliżenie: Nast przy desce zamaszyście szkicuje Mikołaja; podpis „Thomas Nast” · 3,2 s »Nast«: ołówek kreśli — na kartce wyrasta Mikołaj z workiem · 4,4 s »presents«: CIĘCIE na inny plan: sanie z parą reniferów w zaprzęgu — renifery przed saniami (reżyser 3.12, marker 4,10 s) — zlatują długim łukiem zza prawego górnego rogu kadru („wydłuż to, jak on leci zza kadru”) i lądują w obozie · 5,2 s »soldiers«: CIĘCIE bliżej, wyżej (same ręce, skarpety i głowy — bez deski Nasta i sanek przy krawędziach, Gemini 4.12: „zbyt dużo obiektów na jednym kadrze”): żołnierze łapią w locie skarpety z dzwoneczkami · 7,4 s »rounder«: CIĘCIE na inny plan: Mikołaj w saniach nadyma się · 8,0 s »jollier«: podskakuje i promienieje · 8,8 s po kwestii: GAG (Gemini 3.12: „sklejka bez celu” — teraz widać przyczynę i skutek): CIĘCIE na brzuch Mikołaja — guzik odskakuje z błyskiem · CIĘCIE na Nasta i żołnierzy przesuniętych w lewo, żeby byli w kadrze (marker 9,33 s) — guzik wlatuje z prawej i trafia Nasta w czoło, dopiero wtedy gwiazdki (marker 9,33 s: „tu dostaje w głowę i dopiero pokaż gwiazdki”); żołnierze machają skarpetami, dzwoneczki dzwonią („wyeksponuj te skarpetki, niech nimi machają i dzwięczą”)",
       "L: In 1863, the cartoonist Thomas Nast drew him bringing presents to Union soldiers, and over the years made him rounder and jollier."),
     ]),
   ]),
   ("Finlandia ok. 1920", "Szkolna zabawa gwiazdkowa", [
     ("Kozioł zmienia pracę", [
      ("futro", "PP", "szarp", N,
       "szkolna zabawa gwiazdkowa ok. 1920, drzwi sali otwarte · kosmaty Mikołaj w kożuchu od pierwszej klatki wychodzi z ciemnego otworu drzwi ciężkimi susami (1,2 s; Gemini 4.12: „powolne podejście”), staje i tupie, z workiem na plecach — sznur przez przednie ramię, dłoń trzyma go na piersi (reżyser 3.12: „już od początku Mikołaj ma mieć worek na plecach”, marker 0,40 s: „tak ma trzymać ten worek Mikołaj”), w drugiej ręce dzban · 2,1 s »swapped«: w drzwiach sali dzban wypada mu z ręki i turla się · 2,9 s »giving«: CIĘCIE bliżej: sięga przez ramię do worka i wyjmuje paczkę · 4,0 s CIĘCIE na dzieci (Gemini 3.12: „zbyt długie stanie i czekanie na ruch”): wychylają się i wyciągają ręce po paczkę · 5,2 s »shaggy fur«: CIĘCIE na inny plan: zbliżenie, kożuch się jeży · 6,3 s »scared«: CIĘCIE na inny plan: ryczy z łapami w górze — dzieci uciekają na ławki · 7,8 s po kwestii: GAG: najmniejsza dziewczynka wskakuje na środek ławki i ryczy na niego głośniej (ROAAAR!!), kozioł podskakuje",
       "L: Back in Finland, the goat swapped taking for giving, but a century ago he still came in shaggy fur and scared the kids first."),
     ]),
   ]),
   ("Radio i ucho", "Fjeldy Laponii w dzień i o zmierzchu", [
     ("Korvatunturi", [
      ("korva", "PO", "naj", N,
       "fjeldy Laponii w dzień · od pierwszej klatki z góry na nitce zjeżdża radio z lampką ON AIR (reżyser 4.12: bez pustego początku) · 1,2 s »1927«: fale płyną nad fjeldami · radio podskakuje przy każdej fali · 2,4 s »radio«: obok radia zjeżdża na nitce wujek Markus · 3,0 s »host«: mówi; podpis „Uncle Markus” · 3,7 s »Uncle Markus«: CIĘCIE na inny plan: zbliżenie na radio i Markusa, z głośnika wylatują fale · 4,4 s »told«: CIĘCIE na inny plan (Gemini 3.12: „przez kilka sekund nic się nie dzieje”): zza zaspy wyskakują fińskie dzieci, fale do nich dolatują, przykładają dłonie do uszu, przed cięciem nurkują za zaspę · 6,1 s »Santa«: CIĘCIE szeroko na horyzont, już bez radia (Gemini 4.12: „w 00:38 znów sam odbiornik — wejdź szybciej na ucho”): fale wpływają z lewej i płyną ku fjeldowi, który od razu wyrasta zza horyzontu · 7,5 s »Korvatunturi«: najazd — zbocze składa się w ucho z profilu: obręcz w kształcie C, muszla, płatek (Gemini 3.12: „wielkie oko/okrąg”) · 9,4 s »Ear Fell«: ucho drga · 10,3 s CIĘCIE bliżej: głosiki „PONY!”, „SLED!”, „DOLL!” wlatują do kanału ucha, ucho drga za każdym razem · 12,1 s po kwestii: GAG: w rogu sceny wyskakuje kozioł (wcześniej go nie ma — Gemini 3.12: postacie pół-kadrem przy brzegu) i woła z łapą przy pysku — tabliczka „MULLED WINE!” rodzi się cała w kadrze nad nim (Gemini 4.12: „napis przycięty po prawej”) i leci do kanału ucha, ucho się wzdryga",
       "L: In 1927, a radio host called Uncle Markus told Finnish kids that Santa lived on Korvatunturi, the Ear Fell, where he hears every wish."),
      ("koniec3", "PO", "odj", N,
       "ciąg „korva”: to samo zbocze pod uchem, w ujęciu zapada zmierzch — słońce zachodzi za dalekie fjeldy, niebo różowieje · od pierwszych chwil kozioł z „korva” nurkuje w zaspę (0,9 s), a Mikołaj w czerwieni wjeżdża saniami z reniferami pod ucho, sanie i renifery wyżej, na śniegu, całe widoczne, spięte lejcami (reżyser 3.12: „wyżej te sanie … i wyżej te renifery”); Gemini 3.12: „droga do rogów zbyt powolna” — sanie jadą od pierwszej klatki · 1,3 s »red coat«: sanie stają · 2,2 s »reindeer«: CIĘCIE na renifery: parskają parą · 3,1 s »address«: pod uchem ze śniegu wyskakuje skrzynka pocztowa, wlatują do niej listy z obu stron · 4,5 s »why«: CIĘCIE na Mikołaja: rozkłada ręce, nad nim „?”; za saniami na śniegu kładzie się jego długi cień w zachodzącym słońcu · 5,1 s »still«: drapie się po głowie i patrzy w dół, na cień · 6,0 s »goat«: CIĘCIE na cień: z głowy cienia wyrastają rogi · 6,7 s po kwestii: GAG: Mikołaj podskakuje z wrażenia — cień z rogami podskakuje razem z nim · twarde cięcie na akt IV (bez kurtyny)",
       "L: Santa now had a red coat, reindeer and an address. Then why does Finland still call him a goat?"),
     ]),
   ]),
  ]),
 (4, "Still a Goat",
  "Dziś: chata dla Eleanor Roosevelt (1950) i Wioska Mikołaja; dzieci-kozły 13 stycznia; Gävle i spalone kozły; w Wigilię Joulupukki puka do drzwi i pyta o grzeczne dzieci; imię wciąż znaczy kozioł; puenta: rogi pod czapką.",
  [
   ("Laponia", "Koło podbiegunowe latem 1950; wioska Mikołaja zimą nocą", [
     ("Chata i listy", [
      ("roosevelt", "PO", "pan", N,
       "koło podbiegunowe pod Rovaniemi latem 1950 (11 czerwca — lato): las brzóz i świerków, łąka · od pierwszej klatki auto wjeżdża z lewej i hamuje · 1,7 s »Eleanor Roosevelt«: wysiada i od razu idzie w prawo (Gemini 4.12: „skróć stanie przy aucie”); podpis „Eleanor Roosevelt” · 3,1 s »Arctic Circle«: CIĘCIE na inny plan: przez łąkę wykłada się biała linia koła, słupek „ARCTIC CIRCLE” stoi za autem, niezasłonięty (Gemini 4.12), Eleanor przeskakuje linię i macha · 6,3 s »cabin«: CIĘCIE na inny plan: trzej cieśle wbiegają z prawej (wcześniej ręka z młotkiem wystawała zza kadru — Gemini 3.12, akt IV 0:00), wbijają gwoździe w przyspieszonym tempie, chata rośnie · 7,1 s »two weeks«: kalendarz na nitce zrzuca kartki · 8,1 s po kwestii: GAG: CIĘCIE na cieśli: ostatni przybija sobie rękaw do ściany, „OOPS!”",
       "L: In 1950, Eleanor Roosevelt visited the Arctic Circle near Rovaniemi, and locals built her a cabin in under two weeks."),
      ("wioska", "PŚ", "naj", N,
       "wioska zimą nocą, poczta · od pierwszej klatki wokół chaty wyrastają domki, do 1,5 s »Santa Claus Village« stoi cała wioska z lampkami — wszystkie lampki mienią się jak zapalone (reżyser 3.12, marker 2,93 s: „niech te wszystkie bombki się mienią, jakby świeciły”) · 3,4 s »letters«: CIĘCIE na inny plan: worki listów spadają z nieba · 4,8 s »from all over the world«: CIĘCIE na inny plan: koperty z różnymi znaczkami wirują przed kamerą · 6,5 s po kwestii: GAG: elf-listonosz znika pod workiem, wystaje tylko czapka",
       "L: That cabin grew into Santa Claus Village, where letters to Santa arrive from all over the world."),
     ]),
   ]),
   ("Kozły dziś", "Ulica w zachodniej Finlandii 13 stycznia; plac w Gävle nocą", [
     ("Dzieci-kozły", [
      ("nuutti_dzis", "PP", "naj", N,
       "ulica w zachodniej Finlandii w dzień · od pierwszej klatki dzieci w papierowych rogach wbiegają z lewej i w 1,2 s są na środku ulicy (Gemini 4.12: „powolny przemarsz obok żółtego domu”), dokazują w miejscu · 2,5 s »children«: CIĘCIE na inny plan: kręcą się i podskakują (Gemini 3.12: „postacie wędrują powoli od lewej do prawej”) · 4,4 s »dress up«: podskakują, rogi im się trzęsą · 5,1 s »goats«: CIĘCIE na inny plan: biegną pod drzwi · 5,9 s »knocking«: pukają — trzy uderzenia · drzwi otwierają się na zawiasie i z ciepłej sieni wychodzi pani (reżyser 3.12, marker 5,90 s: „otwórz te drzwi i z tych drzwi wychodzi ta babka”), rzuca dzieciom cukierki · po kwestii: GAG bez tabliczki (Gemini 3.12: zróżnicuj gagi): pani podaje najmniejszemu kubek dziecięcych glögi bez alkoholu — łyk, zielenieje z niesmaku i wylewa je do zaspy",
       "L: And every thirteenth of January, children in western Finland still dress up as goats and go knocking."),
     ]),
     ("Gävle", [
      ("gavle", "PO", "odj", N,
       "plac w Gävle nocą; od pierwszych chwil na plac zjeżdżają na linach trzy snopy słomy (Gemini 3.12: martwy początek) · 1,5 s »Sweden«: nad placem zjeżdża na nitce słomiana gwiazda i się kręci · 3,2 s »straw goat«: CIĘCIE na inny plan: ze snopów wyrasta olbrzymi kozioł ze słomy z czerwonymi wstążkami · 6,0 s »burned«: CIĘCIE na inny plan: zapala się — płomienie, strażak wbiega zza kadru (wcześniej czerwone wiaderko wystawało przy prawej krawędzi — Gemini 3.12) · 7,0 s »1966«: licznik BURNED na nitce nad wolnym niebem z lewej (Gemini 4.12: „przy prawej krawędzi”) przeskakuje do 30 · 8,0 s po kwestii: GAG: strażak gasi pożar jednym — większym — wiaderkiem: przechyla je i woda leje się łukiem na ogień, bucha para, „PSSST!” (reżyser 3.12, marker 7,47 s: „większy ten kubeł i jak będzie gasił, to ma wylać wodę”)",
       "L: Across the sea in Sweden, Gävle builds a giant straw goat each Christmas, and thirty of them have burned since 1966."),
     ]),
   ]),
   ("Wigilia", "Dzisiejszy dom z zewnątrz; pokój z choinką i drzwiami", [
     ("Puk", [
      ("puk", "PP", "jaz", N,
       "dzisiejszy dom z zewnątrz w Wigilię; od pierwszej klatki Joulupukki idzie z workiem na plecach, sznur worka w dłoni na piersi (reżyser 3.12: „popraw trzymanie worka”), laska w drugiej ręce; bałwan przesunięty w lewo, w kadrze (marker 5,97 s) · 0,8 s »Christmas Eve«: w oknach zapalają się świeczki · 3,2 s »goats once did«: CIĘCIE na inny plan: na śniegu za nim przez chwilę cień z rogami · 4,5 s »walks up«: CIĘCIE na inny plan: plan średni, kamera idzie z nim (Gemini 3.12: „kamera za nisko — deski, worek i nogi”) · 5,1 s »house«: CIĘCIE na inny plan: staje przed drzwiami · 5,5 s »knocks«: puka dłonią w drzwi — puk, puk, puk; tabliczka KNOCK KNOCK KNOCK! zjeżdża z pierwszym uderzeniem (Gemini: „napis za późno”) · 6,3 s po kwestii: GAG: od pukania bałwanowi odpada marchewka z nosa (reżyser 3.12: „niech mu odpadnie marchewka z nosa”)",
       "L: And on Christmas Eve, Joulupukki still does what the goats once did: he walks up to the house and knocks."),
      ("grzeczne", "PŚ", "naj", N,
       "dzisiejszy pokój z choinką, ta sama rodzina co w haku, na stole kubek glögi · od pierwszej klatki drzwi otwierają się szeroko, skrzydło na ścianie (reżyser 3.12, marker 2,60 s: „poszerz te drzwi żeby nie było szpary”), w progu wyrasta Joulupukki z workiem na plecach i wchodzi do pokoju · 1,9 s »question«: zamach — rzuca worek łukiem na stół, worek ląduje z hukiem na obrusie (marker 3,20 s: „rzuć na ten stół ten worek”), dzieci podskakują · 3,6 s »knows«: CIĘCIE: Mikołaj woła z dłonią przy ustach, nad nim tabliczka WHO'S BEEN GOOD? (marker 4,93 s: „tabliczka po angielsku: Kto był grzeczny?”) · 5,0 s »good children«: CIĘCIE: dzieci podnoszą ręce · 5,6 s »here«: CIĘCIE: GAG: tata też podnosi rękę, mama robi krok, łapie go za przedramię i ściąga rękę w dół, a tata odchyla się zawstydzony",
       "L: Then he asks the question every Finnish child knows: are there any good children here?"),
     ]),
     ("Imię", [
      ("nazwa", "Z", "naj", N,
       "ciąg „grzeczne”: worek na stole, kubek glögi na stole, dzieci, tata, mama, kot · od pierwszej klatki dzieci opuszczają ręce i podchodzą do worka, mama idzie po kubek, kot przechodzi na dywanik · Mikołaj w drzwiach z bliska, żongluje laską — podrzuca, laska wiruje obok głowy i wraca do dłoni (reżyser 3.12: „do 3,60 zrób żonglowanie tą laską”); lampki choinki się mienią („niech światełka się mienią na choince”) · 1,0 s »American«: czerwony płaszcz błyska · 2,9 s »bishop«: CIĘCIE na inny plan: w ostatnim podrzucie laska z błyskiem zmienia się w pastorał, Mikołaj łapie go (3,60 s Studio), unosi go jak biskup do błogosławieństwa, dzieci się kłaniają (Gemini 4.12: „statyczny środek”) · 4,4 s »Christmas goat«: tabliczka JOULUPUKKI obraca się na CHRISTMAS GOAT · 5,6 s po kwestii: GAG: tabliczka z imieniem odjeżdża w górę, mama podaje mu kubek glögi z dużą, czytelną etykietą ALCOHOL-FREE (marker 6,17 s: „popraw napisy na etykiecie”), tabliczka „HE'S DRIVING THE SLEIGH!” (powrót gagu z haku, reżyser 3.12; Gemini 3.12: jedna tabliczka naraz)",
       "L: His look is American and his kindness comes from a bishop, but his name still means Christmas goat."),
      ("b_koniec", "Z", "naj", N,
       "puenta, ciąg „nazwa” (reżyser 4.12: ujęcie zaczyna się tam, gdzie skończyło się poprzednie): ten sam pokój, Joulupukki w otwartych drzwiach, mama z kubkiem glögi przy nim, dzieci przy stole z workiem, tata, kot na dywaniku · od pierwszej klatki Joulupukki odmawia kubka (prowadzi sanie), macha na pożegnanie i znika w zamieci, drzwi się zamykają, mama cofa się z kubkiem · 1,4 s »knocks«: drzwi puchną w rytm puk-puk-puk, tabliczka KNOCK KNOCK, wszyscy odwracają się do drzwi · 2,0 s »door«: CIĘCIE szerzej: drzwi otwierają się na zamieć, zza rampy wyskakuje z powrotem Joulupukki · 2,5 s »Christmas«: macha · 3,9 s »check«: CIĘCIE: zbliżenie na czapkę, sięga do niej · 4,3 s »horns«: uchyla czapki — wyskakują dwa małe rogi z błyskiem · 5,1 s po kwestii: GAG: CIĘCIE: dzieci odskakują, kot ucieka z sierścią na sztorc; twarde cięcie, kurtyna na ostatniej klatce",
       "L: So if someone knocks on your door this Christmas Eve, check for horns."),
     ]),
   ]),
  ]),
] 

# ---- Ciągłość ujęć (reżyser 4.12.2026: „scena n się tak jakby zaczyna na nowo, a nie jest kontynuacją sceny n-1 … nigdzie nie
# ma zapisanej tej spójności i ciągłości scenariusza i ujęć”; „kozioł jest 2:37.96, a w 2:38.16 już go nie ma — takich sytuacji
# być nie może, chyba że jest zmiana ujęcia, ale musi być spójność”). Dla każdego ujęcia: (rodzaj, wejście, wyjście).
#  "ciąg" — to samo miejsce i ta sama chwila: pierwsza klatka = ostatnia klatka poprzedniego ujęcia (te same postacie w tych
#           samych strojach i miejscach, te same rekwizyty); cięcie może zmienić tylko plan kamery;
#  "skok: <łącznik>" — inne miejsce albo czas; łącznik mówi, co przenosi widza (słowo kwestii, rzecz, postać, kierunek ruchu).
# Wejście i wyjście to stan sceny w pierwszej i ostatniej klatce. Akcja trwa już w pierwszej klatce (bez pustej sceny), a ostatnie
# zdarzenie kończy się co najmniej 0,7 s przed cięciem. Sprawdza: output/joulupukki/kontrola_ciaglosci.py.
CIAGLOSC_UJEC = {
 "tytul": ("skok: kurtyna startu po zapowiedzi rozsuwa się na dzisiejszy pokój",
           "zasunięta kurtyna", "pokój w Wigilię: dziewczynka przy drzwiach, chłopiec obok, mama i tata przy stole z garnkiem, kot na dywaniku"),
 "b_wigilia": ("ciąg", "jak koniec „tytul”: cała rodzina na swoich miejscach, kot śpi",
               "dziewczynka z dłonią na klamce, chłopiec za nią, tabliczka KNOCK KNOCK KNOCK! odjeżdża"),
 "b_prog": ("ciąg", "dziewczynka z dłonią na klamce (ta sama poza), chłopiec, rodzice przy stole, kot",
            "kozioł z kubkiem przy garnku za stołem, tata za stołem, dzieci pod stołem, mama z prawej, miotła na wieszaku"),
 "b_nazwa": ("ciąg", "jak koniec „b_prog”: kozioł przy garnku, tata, dzieci pod stołem, mama, miotła na wieszaku",
             "kozioł z garnkiem pod pachą przy drzwiach, drugi kozioł (z pieca) przy nim, mama z ręcznikiem, tata i dzieci przy stole"),
 "b_pytanie": ("skok: przed ten sam dom — kozły wychodzą drzwiami, którymi kozioł z garnkiem właśnie wyszedł",
               "drzwi domu otwierają się, kozły z garnkiem wychodzą do sań", "pusty dom nocą po ściemnieniu, zawieszka „Finland, 1800s”"),
 "wies": ("skok: ściemnienie i zawieszka „Finland, 1800s” — wieś o zmierzchu zapala się gotowa, słońce już zachodzi",
          "wieś o zmierzchu, piątka chłopaków dokazuje na drodze", "chłopcy zniknęli w prawo do obory, wrota trzasnęły, obora drży, pies ucieka"),
 "stroj": ("skok: do środka tej obory — ta sama piątka wpada z lewej (kierunek biegu jak we „wies”)",
           "chłopcy w tych samych ubraniach wbiegają z lewej", "cała piątka w strojach kozłów; ogon-witka chlasta sąsiada: OUCH!"),
 "drzwi": ("skok: noc, pierwszy dom — ta sama piątka kozłów w tych samych strojach co na końcu „stroj”",
           "kozły już brną przez zaspy pod chatę (prowadzi kozioł z kijem)", "gospodarz w progu z talerzem ości, kozły pod czapą śniegu (FLUMP!)"),
 "stol": ("skok: do środka tej samej chaty — dwa kozły z bandy otrzepują się ze śniegu z FLUMP! i siadają do resztek",
          "izba tej chaty, kozły przy stole otrzepują śnieg, gospodyni z łyżką", "kozioł przy beczce beka, świeca gaśnie"),
 "psoty": ("skok: podwórze tej samej chaty — dwa kozły wylatują zza prawej kulisy (wyrzuceni z izby po beknięciu), za nimi ten sam gospodarz z miotłą",
           "kozły w locie z prawej, gospodarz wybiega z miotłą", "sanie wiozą gospodarza z górki, kozły uciekają w lewo"),
 "maska": ("skok: następny dom (inny sąsiad w drzwiach) — kozioł z bandy pod jego drzwiami",
           "kozioł w masce przed drzwiami sąsiada, sąsiad w progu", "sąsiad sam w progu: MATTI?!, kozioł uciekł w prawo za kadr"),
 "foto": ("skok: rok 1928 (kwestia „In 1928…”), podwórze w dzień", "trzy kozły już pozują, fotograf przy aparacie",
          "kozły po zdjęciu, CHEESE!"),
 "koniec1": ("skok: noc nad jeziorem — banda z XIX w. wraca po lodzie", "kozły już idą po lodzie",
             "kozły na lodzie, zorza i mitra nad lasem"),
 "myra": ("skok: akt II — ciepłe południe, port Myry (kwestia „In the 300s…”)", "port w słońcu, mewa krąży, rybak wyciąga sieć",
          "biskup z mewą na mitrze, tabliczka „Myra · today's Turkey”"),
 "ojciec": ("skok: nocna uliczka w Myrze (kwestia „Legend says…”)", "ojciec wbiega z prawej przed dom z pustą sakiewką",
            "ojciec przed domem, córki w oknie, mole z sakiewki"),
 "zloto": ("ciąg", "ta sama uliczka: ojciec przed domem, córki w oknie", "ojciec w domu, okno ciemne, biskup za rogiem"),
 "ponczochy": ("skok: do środka domu ojca — sakiewka z „zloto” wpadła przez to okno", "sakiewka z „zloto” spada przez okno i turla się, ojciec drzemie przy palenisku",
               "ojciec z gwiazdkami po BONK!"),
 "policzek": ("skok: sala soboru (kwestia „Another, much later legend…”)", "biskupi w ławach", "heretyk kręci się jak bąk"),
 "bari": ("skok: kościół w Mirze nocą, 1087 (kwestia „Even his bones…”)", "marynarze już wbiegają na palcach",
          "mnich z miotłą, łódź z relikwiami na horyzoncie"),
 "zderzenie": ("skok: scena przedzielona — biskup z aktu II i kozioł z aktu I (kwestia „two visitors”)",
               "kurtyna już opada, goście wychodzą zza niej", "biskup przy domu Myry, kozioł kłania się przy chacie: TA-DA!"),
 "koniec2": ("ciąg", "jak koniec „zderzenie”: biskup przy domu Myry, kozioł przy chacie",
             "statek z biskupem znika za lewą kulisą (do Ameryki), kozioł macha za nim"),
 "ameryka": ("skok: Nowy Jork — ten sam statek wpływa z prawej, biskup zeskakuje na dach (kierunek ruchu jak w „koniec2”)",
             "statek za dachami, biskup skacze na dach", "Mikołaj w czerwieni przy kominie, renifery na nosach, POP!"),
 "oboz": ("skok: obóz Unii, 1863 — sanie z reniferami z „ameryka” zlatują do obozu", "Nast przy desce już szkicuje",
          "Nast z gwiazdkami, żołnierze machają skarpetami"),
 "futro": ("skok: Finlandia ok. 1920 (kwestia „Back in Finland…”)", "kosmaty Mikołaj w drzwiach sali z workiem i dzbanem",
           "dziewczynka ryczy na Mikołaja z ławki"),
 "korva": ("skok: fjeldy Laponii, 1927 — radio już zjeżdża na nitce", "radio w drodze w dół nad fjeldami",
           "ucho w zboczu, kozioł pod uchem woła po grzane wino"),
 "koniec3": ("ciąg", "to samo zbocze pod uchem w tym samym świetle, kozioł z „korva” pod uchem",
             "zmierzch: Mikołaj w saniach podskakuje razem ze swoim cieniem z rogami"),
 "roosevelt": ("skok: akt IV — koło podbiegunowe latem 1950", "auto już wjeżdża na łąkę", "chata gotowa, cieśla z rękawem przybitym do ściany"),
 "wioska": ("skok: ta sama chata zimą nocą — wokół niej wyrasta wioska (kwestia „That cabin grew…”)", "chata Roosevelt w śniegu nocą",
            "poczta w wiosce, elf pod workiem listów"),
 "nuutti_dzis": ("skok: dziś, 13 stycznia (kwestia „And every thirteenth of January…”)", "dzieci w rogach już wbiegają na ulicę",
                 "pani w drzwiach, najmniejszy wylewa glögi do zaspy"),
 "gavle": ("skok: Szwecja, plac w Gävle (kwestia „Across the sea in Sweden…”)", "snopy słomy już zjeżdżają na linach",
           "strażak po gaszeniu, PSSST!, licznik BURNED: 30"),
 "puk": ("skok: Wigilia dziś przed domem z haka (kwestia „And on Christmas Eve…”)", "Joulupukki już idzie z workiem przed domem",
         "Joulupukki puka w drzwi, bałwanowi spadła marchewka"),
 "grzeczne": ("skok: do środka tego domu — drzwi, w które pukał, otwierają się na pokój z haka", "drzwi się otwierają, Joulupukki wchodzi",
              "rodzice przy stole (gag z ręką taty), worek na stole"),
 "nazwa": ("ciąg", "ten sam pokój: Joulupukki przy drzwiach, worek na stole", "mama podaje mu kubek glögi, HE'S DRIVING THE SLEIGH!"),
 "b_koniec": ("ciąg", "jak koniec „nazwa”: Joulupukki z kubkiem przy drzwiach",
              "Joulupukki zagląda z powrotem w drzwi i uchyla czapki: rogi; kot ucieka"),
}
# Zamiana lalki albo arkusza na oczach widza (obłok, błysk, zdjęta maska, przebieranie) — pary nazw lalek albo arkuszy.
PRZEMIANY = {
 "stroj": [("chlopak", "chlopak_kozuch"), ("chlopak_kozuch", "chlopak_maska"), ("chlopak_maska", "chlopak_rogi"),
           ("chlopak_rogi", "koziol"),  # przebiera się na oczach widza (o to chodzi w ujęciu)
           ("chlopak2", "koziol2"), ("chlopak3", "koziol3_ok"), ("chlopak4", "koziol4"), ("chlopak5", "koziol5")],  # w kłębach siana
 "maska": [("koziol", "koziol_bez")],
 "ameryka": [("biskup Mikołaj", "Mikołaj w czerwieni")],
 "oboz": [("mikolaj_nast_red", "mikolaj_nast_red2")],
 "b_koniec": [("joulupukki", "joulupukki_rogi")],
}
WEJSCIA_NA_CIECIU = {}  # klucz → lalki, które na cięciu „ciąg” mogą wejść (np. z ciemnego kąta, zza kadru — opisane w wejściu)
# Lalki, które w ujęciu wchodzą albo schodzą zza przeszkody, której kontrola nie widzi (zaspa, okno, łódź) — z powodem.
WEJSCIA_W_UJECIU = {
 "b_prog": ["kozioł"],  # mała ciemna sylwetka wyłania się z zamieci w głębi za progiem i rośnie, aż stanie w drzwiach
 "b_nazwa": ["drugi kozioł"],  # wypada z drzwiczek paleniska pieca w kłębie sadzy
 "drzwi": ["gospodarz"],  # wychodzi z ciemnego otworu drzwi chaty na próg
 "ojciec": ["córka 1", "córka 2", "córka 3"],  # wyskakują w oknie jedna nad drugą (otwór przycina, Wytyczne 1.1)
 "bari": ["marynarz 1 (w łodzi)", "marynarz 2 (w łodzi)", "marynarz 3 (w łodzi)"],  # mali marynarze w odpływającej łodzi
 "oboz": ["Mikołaj na rysunku"],  # rysunek wyrasta na kartce pod ołówkiem
 "korva": ["dziecko 1", "dziecko 2", "dziecko 3"],  # wyskakują zza zaspy
 "nuutti_dzis": ["sąsiadka"],  # wychodzi z ciemnego otworu drzwi na próg
}

# Ujęcia akcji (konflikt na scenie) — mapa tempa (Podręcznik → Metoda, 3): pierwsza najpóźniej 0:30 (tu 0:18), trzy przed 3:00
AKCJA = ['b_prog', 'b_nazwa', 'drzwi', 'stol', 'psoty', 'zloto', 'policzek', 'bari', 'ameryka', 'oboz', 'futro', 'roosevelt', 'gavle']
HAK = ["b_wigilia", "b_prog", "b_nazwa"]  # w haku oddech 0,4 s i pauza 1,0 s
JEZYK = "en"
TEMPO_EN = 2.64  # klon z przepisem teatru (Imam / Diuna, TEATR_TEMPO 1.06, 28.11.2026) — do pierwszego nagrania
SLOWNIE = {"1823": "eighteen twenty-three", "1863": "eighteen sixty-three", "1087": "ten eighty-seven",
           "1927": "nineteen twenty-seven", "1928": "nineteen twenty-eight", "1950": "nineteen fifty",
           "1966": "nineteen sixty-six", "1930s": "nineteen thirties", "300s": "three hundreds"}
# czas po kwestii na wydarzenie, które ma się skończyć na oczach widza, na gag albo na tytuł aktu na kurtynie (1,2 s)
WYDLUZ = {"korva": 0.5, "nazwa": 0.9, 'zderzenie': 1.4, 'b_prog': 0.6, 'b_nazwa': 0.4, 'b_pytanie': 0.6, 'drzwi': 0.5, 'stol': 0.0, 'psoty': 0.6, 'foto': 1.8, 'koniec1': 0.0, 'ponczochy': 1.2, 'policzek': 0.2, 'bari': 0.0, 'ameryka': 1.3, 'oboz': 0.6, 'futro': 0.3, 'roosevelt': 0.2, 'gavle': 0.4, 'nuutti_dzis': 1.1, 'b_koniec': 0.8, 'koniec3': 0.7}  # akty II–IV: Gemini 3.12 „wytnij martwe sekundy” — wydłużenia tylko pod gag; 4.12 (próbka na telefon): b_prog 1,8 → 0,6, stol 0,6 → 0, bari 0,5 → 0, korva 1,2 → 0,5; tytul 4,1 → 2,8 s; reżyser 4.12: koniec3 +0,7 s (Mikołaj trzęsie się ze strachu po podskoku)
PAUZA_PO = {"ujecie": 1.1, "beat": 1.4, "scena": 1.8, "akt": 2.3}
# akty II–IV (Gemini 3.12: martwe sekundy, przejścia aktów bez kurtyny): po kwestii trzymamy ≥ 1 s (reżyser 28.11), nie dłużej
PAUZA_PO_AKT = {n: {"ujecie": 1.0, "beat": 1.0, "scena": 1.1, "akt": 1.0} for n in (2, 3, 4)}
PAUZA_PO_AKT[1] = {**PAUZA_PO, "akt": 1.0}  # koniec aktu I: bez kurtyny, twarde cięcie
PAUZA_UJ = {"b_koniec": 0.6, "stol": 1.3}  # stol: Gemini 4.12 — „przytnij końcówkę przy beczce, nie ciągnij BURP”  # puenta: twarde cięcie zaraz po geście (Gemini: „twarde domknięcie bez długiego wygaszania”)
HAK_PAUZA = 1.0


def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = txt.replace(k, v)
    return txt


LEKTOR = Path(__file__).resolve().parents[4] / "output/joulupukki/lektor_en"  # klon głosu autora, poza repo
BEZ_NAGRAN = [False]  # True: długości z tempa lektora (TEMPO_EN), w którym ułożono akcję ujęć


def nagranie(dzwiek):
    """Długość nagranej kwestii (lektor_en/<klucz>.json) albo None, gdy jeszcze jej nie ma albo tekst się zmienił."""
    txt = kwestia(dzwiek)
    for f in LEKTOR.glob("*.json") if txt and LEKTOR.exists() and not BEZ_NAGRAN[0] else ():
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") == txt and "duration" in meta:
            return meta["duration"]
    return None


ODDECH = {"zap_stroj": 0.2, "tytul": 0.2}
KLUCZ_KWESTII = {}


def okno_tempa(dzwiek, hak=False):
    """(start, długość) kwestii według tempa lektora — rytm, w którym ułożono akcję."""
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    if not KLUCZ_KWESTII:
        KLUCZ_KWESTII.update({kwestia(x[5]): x[0] for _n, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh})
    return (ODDECH.get(KLUCZ_KWESTII.get(txt), 0.4 if hak else 0.6), len(slownie(txt).split()) / TEMPO_EN)


def okno_kwestii(dzwiek, hak=False):
    """(start, długość) kwestii w ujęciu: oddech, potem nagranie lektora — a zanim powstanie, tempo lektora."""
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def _norm(s):
    import re
    return re.sub(r"[^a-z0-9']", "", s.lower())


def slowa_nagrania(dzwiek):
    """Początki słów nagranej kwestii (s od początku nagrania), po jednym na słowo `slownie(kwestia)` — z Whispera
    (lektor_en/<klucz>.slowa.json, faster-whisper z czasami słów). None, gdy nagrania albo czasów słów nie ma.
    Reżyser 4.12.2026: „prawie w każdym ujęciu na początku mało się dzieje i im bliżej końca, tym bardziej przyspiesza” —
    zdarzenia liczone z tempa rozpiski trzeba było ściskać do krótszego nagrania (do 1,47×) i rozjeżdżały się ze słowami
    o 0,2–1,2 s; od 4.12 zdarzenie na słowie stoi w chwili, w której lektor naprawdę to słowo mówi."""
    import difflib
    txt = kwestia(dzwiek)
    if not txt or BEZ_NAGRAN[0] or not LEKTOR.exists():
        return None
    for f in LEKTOR.glob("*.slowa.json"):
        meta = json.loads(f.read_text(encoding="utf-8"))
        if meta.get("text") != txt:
            continue
        ws = [_norm(s) for s in slownie(txt).split()]
        rt = [(_norm(p), w["a"]) for w in meta["slowa"] for p in slownie(w["w"]).replace("-", " ").split()]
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
    w sekundach; (4) Gemini 2.12: odcinek bez zmiany w kadrze (cięcie, wydarzenie, gag) dłuższy niż 4,5 s."""
    import re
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
            limit = 3.5 if r[0] >= 2 else 4.5  # Gemini 3.12 (akty II–IV): „martwe sekundy” — stanie i machanie bez nowej rzeczy
            if najd > limit:
                uw.append(f"{r[2]}: {najd:.1f} s bez zmiany w kadrze (Gemini: najwyżej {limit} s)")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    mowa = sum(okno_kwestii(r[7])[1] for r in rows)
    for n, t, *_ in AKTY:
        a = [r for r in rows if r[0] == n]
        print(f"akt {n} {t:28s} {len(a):3d} ujęć {sum(r[5] for r in a):6.1f} s")
    print(f"razem {len(rows)} ujęć, {int(total // 60)}:{total % 60:04.1f}, lektor {mowa:.0f} s ({mowa / total:.0%}), "
          f"bez słów {sum(1 for r in rows if not kwestia(r[7]))} ujęć, słów {sum(len(slownie(kwestia(r[7])).split()) for r in rows)}")
    uw = kontrola_rytmu(rows)
    print(f"kontrola rytmu: {len(uw)} uwag")
    for u in uw:
        print("  -", u)
