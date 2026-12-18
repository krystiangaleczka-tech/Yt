# Karta filmu: NVIDIA — How Refusing One Free GPU Built a $3 Trillion Empire

Kolejność i zasady: Podręcznik → „Metoda filmu od A do Z” (`docs/podrecznik/00_METODA.md`), „Oryginalność i bezpieczeństwo
kanału” (`docs/podrecznik/14_ORYGINALNOSC.md`, zasady z 8.12.2026 — pierwszy długi film po „Warrenie Buffecie”).

Paper Theatre · lektor EN · 16:9 · **po przebudowie pod retencję i akcie 5 7:06 (D10, D11, D12), cel średniego czasu ≥ 4:00 (sekcje 4b, 4c)**; pierwotnie cel ok. 7:20 (eksperyment 4 z Metody „krótszy film 6–8 min” + pierwsze pełne
wdrożenie zasad z 8.12.2026: średnio 5–6,5 s/ujęcie, 0 cięć w środku ujęcia, zapowiedź 5 × ok. 1 s, źródła wielu rodzajów) ·
gałąź `film/nvidia` (worktree `.claude/worktrees/nvidia`, od najnowszego commitu `741991c`) · Studio `prj_3e463b82f9a14a0e` ·
silnik `uklad.py` + `papier.py` (z gałęzi `741991c`, dekoracje i lalki w 100 % własne) · eksperyment z planu `1 + 4 + 8.12`

## Etapy

- [x] 1. Pomysł i badanie, oryginalność (1a) — polecenie reżysera (8.12.2026): „rozpocznij tworzenie filmu o firmie NVIDIA,
  przeprowadz tworzenie filmu na nowej galezi i odpal studio i zrob to od A do Z czyli od kadego etapu w studio, pamietaj
  o oryginalnosci, zrodlach roznych, dokumentach, ksiazkach ew, jakis narracjach, podcastach aby ta opowiesc byla inna niz
  wszystkie na necie”
- [x] 2. Szkice ujęć (trzy: A · One Free Card, B · Thirty Days, C · Squares vs Triangles, z mapą tempa, scenografią, gagami
  i opakowaniem) — wybór: **A · One Free Card** (najmocniejsza oryginalność i klamra spoza Wikipedii, pełna zgodność z testem 5 filmów)
- [x] 3–4. Pierwsze 3 minuty i plan scenografii (sekcje 4–5)
- [ ] 5. Rozpiska (`ujecia/dane.py`), księga świata, ciągłość (0 błędów wagi 3 i 2), rysunek wszystkich aktów
- [ ] 6. Lektor (skrypt + paczka PC) i dźwięk (muzyka a2 + efekty a3 z własnych tematów synth/techno-teatralnych)
- [ ] 7. Kontrole: `kontrola_filmu.py --studio --podglad` 0 błędów, `kontrola_ukladu.py`, `kontrola_ciaglosci.py`, `kontrola_ruchu.py`, Gotowość filmu
- [ ] 8. Zestaw publikacji (`PUBLIKACJA.md`, miniaturki, paczka PC), recenzje aktów, commit i push
- [ ] 9. Prognoza w ciemno — zapisana przed statystykami
- [ ] 10. Wyniki 48 h / 7 / 28 dni po źródłach ruchu, opakowanie, jedna decyzja

## 1. Pomysł i badanie

- **Popyt (wyszukiwarka YouTube i newsy 8.12.2026):** NVIDIA pozostaje jednym z najgorętszych tematów technologicznych na
  YouTube (wielomilionowy popyt na hasła „Nvidia history”, „Jensen Huang story”, „how Nvidia won AI”).
- **Nasycenie i luka:** niemal wszystkie istniejące filmy na YouTube powtarzają dwa zgrane schematy:
  1. chronologiczne streszczenie z Wikipedii („NVIDIA: The Whole Story 1993–2026”, „The ENTIRE History of NVIDIA in 14 Minutes”),
  2. identyczne powtórki motywu Segi („30 Days From Bankruptcy — How Sega Saved Nvidia”, „How Sega Accidentally Saved NVIDIA”).
  Natomiast historia **odmówionego w 2009 r. e-maila Geoffreya Hintona o jedną darmową kartę graficzną**, połączona jako jedna oś
  przyczynowo-skutkowa z trzema wcześniejszymi katastrofami firmy (NV1/Sega, IKOS za 1/3 ostatniej gotówki, Bumpgate $196M + wojna
  Wall Street o CUDA) i zwieńczona ręcznym wniesieniem pierwszego superkomputera DGX-1 byłemu studentowi Hintona w OpenAI w 2016 r.,
  pojawia się jedynie w pojedynczych krótkich Shortsach („A Professor Asked Nvidia for One Free Card”), a NIE jako spójny długi film
  dokumentalno-satyryczny.
- **Trzy kąty (trzy różne szkice w Studio):**

| Kąt | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu, czego nie wiedział | Scena akcji na start | Dowód popytu / luki |
|---|---|---|---|---|---|---|
| **A · One Free Card** (WYBRANY) | Firma, która w 2009 r. odmówiła ojcu AI jednej darmowej karty, przetrwała tylko dzięki temu, że ten sam człowiek kazał studentom kupić dwie karty za prąd rodziców | Odrzucona karta graficzna & Jensen Huang vs sceptycy | W 2009 powiedzieli „NIE”, bo sami płonęli (Bumpgate + krach 80 %); w 2016 Jensen osobiście niesie DGX-1 studentowi tego samego profesora | Jak odmowa z 2009, kwadraty NV1, emulator IKOS za $1M, $196M z SEC 10-K i sypialnia w Toronto tworzą jedną nić | 0:11 e-mail leci w dymiące biuro Santa Clara → czerwona pieczątka `DENIED` rozbija monitor; 0:21 sypialnia w Toronto topi śnieg | Luka w długim formacie; pojedyncze Shortsy o e-mailu Hintona pokazują wysoką ciekawość, brak pełnego filmu łączącego całą oś |
| B · Thirty Days | Jedna firma przez 30 lat nie wyłączyła zegara 30 dni do bankructwa i cztery razy przeżyła egzekucję | Zegar „30 DAYS” i Jensen Huang | Za każdym razem ratował ich zakład uznany za samobójstwo (IKOS, GeForce, CUDA, AI) | Jak licznik 30 dni łączy Tokio 1996, 3dfx 2000, Bumpgate 2008 i OpenAI 2016 | 0:11 gabinet Segi w Tokio: kontrakt ląduje na stole, licznik spada z 30 na 29 | Temat „30 Days From Bankruptcy” ma duży popyt, ale bardzo wysokie nasycenie (kilkanaście identycznych tytułów) |
| C · Squares vs Triangles | Trzy nierówne pojedynki dziwaka branży: kwadraty vs trójkąty (Microsoft/3dfx), darmowy krzem vs Wall Street, karty do gier vs superkomputery | Outsider krzemu kontra giganci | Każda porażka uczyła NVIDIĘ robić broń, której rywale nie rozumieli | Dlaczego karta NV1 miała porty pada Sega Saturn i jak zabił ją trójkąt DirectX | 0:11 stalowy trójkąt DirectX miażdży kwadratowe kafelki karty NV1 na ladzie sklepu | Wysoka wartość techniczna, ale węższy krąg odbiorców na miniaturze niż A |

- Tytuł roboczy EN: **How Refusing One Free GPU Built a $3 Trillion Empire** (wyszukiwarka YouTube sprawdzona 8.12.2026: brak takiego tytułu; najbliższe są jedynie krótkie Shortsy „A Professor Asked Nvidia for One Free Card” i „Nvidia Said No to the Godfather of AI”).

## 1a. Oryginalność (przed szkicami; Podręcznik → Oryginalność, 8.12.2026)

| Film | Kąt jednym zdaniem | Wiodący silnik humoru | Środek dramaturgii | Typ tytułu | Kompozycja miniatury |
|---|---|---|---|---|---|
| Japanese Mythology vs Real History (21.11) | Mit kontra prawdziwa historia | Legenda kontra rzeczywistość (bogowie jak rodzina) | Przemiana / geneza | X vs Y | Postać po lewej + scena po prawej |
| GTA 6's Ending vs Bonnie and Clyde (25.11) | Popkultura kontra prawdziwa historia | Legenda z gazet kontra bieda | Upadek / pościg | X vs Y | Zbliżenie dwóch twarzy w ciemni |
| Who Fought Russia? The Imam Who Inspired Dune (28.11) | Popkultura (Diuna) kontra historia | Legenda kontra rzeczywistość | Tajemnica („kto?”) | Pytanie | Postać po lewej + scena po prawej |
| Before Santa, a Goat Knocked on Your Door (2–4.12) | Tradycja kontra prawdziwa historia | Legenda kontra rzeczywistość + gagi fizyczne | Geneza / przemiana | Zdanie z akcji | Rekwizyt gagu + duża postać / zaprzęg |
| Warren Buffett — The Richest Man on Earth Lived in a $31,500 House (7–8.12) | Paradoks bohatera (miliarder w małym domu) | Jedna komiczna cecha postaci (oszczędność) | Paradoks („jak to możliwe?”) | Kontrast liczby / paradoks | Mały dom wśród wieżowców + starszy pan |
| **ten film (NVIDIA · Szkic A)** | **Ironia kosztownych błędów i odrzuceń: odmowa jednej darmowej karty (2009) spina serię katastrof, z których zrodził się silnik AI** | **Przesada skali i fizyki + teatr świadomy siebie** (młot trójkątów miażdży kwadraty, emulator pożera sejf, sypialnia topi śnieg za oknem, licznik prądu jak śmigło, igła tatuażysty) | **Ironia losu + zegar** (widz zna cenę każdej decyzji, gdy bohaterowie stawiają ostatnie pieniądze) | **„Jak” („How Refusing One Free GPU Built a $3 Trillion Empire”)** | **Dwa obrazy obok siebie / kontrast skali + przedmiot-symbol** (po lewej mała karta pod czerwoną pieczątką `DENIED`; po prawej świecąca skrzynia DGX-1 niesiona w rękach) |

- **Test pięciu filmów:** **ZALICZONY.** Cztery przed Buffetta były w schemacie „to, co znasz, kontra prawda”, Buffett był „paradoksem bohatera”. NVIDIA nie powtarza żadnego z nich: ma inny kąt (ironia błędów i odrzucenia), inny silnik humoru (przesada fizyki i teatr świadomy siebie zamiast skąpstwa czy mitu), inny środek dramaturgii (ironia + zegar), inny typ tytułu („How…”) i inną kompozycję miniatury (kontrast dwóch przedmiotów obok siebie).
- **Punkt widzenia i stanowisko lektora jednym zdaniem:** Oczami sceptyków i odrzuconych (Irimajiri, Don Valentine, Wall Street, Geoffrey Hinton, jego studenci) z wyraźnym stanowiskiem: *Nvidia nie wymyśliła rewolucji AI w sali konferencyjnej — przetrwała trzy śmiertelne błędy przez upór i paranoję „30 dni do upadku”, dzięki czemu jako jedyna miała gotową autostradę, gdy obcy studenci z sypialni w Toronto wyprzedzili na niej świat.*
- **Jedna oś:**
  - **Pytanie z haka (0:09–0:44):** Jak firma, która w 2009 r. odmówiła ojcu AI jednej darmowej karty za $500, trzy lata później stała się jedynym silnikiem całej ery AI?
  - **Wraca w środku (Akt III, ~4:50):** Powrót do 2008–2009 wyjaśnia powód odmowy: dymiące laptopy (Bumpgate, $196M z SEC 10-K), krach kursu o 80 % i walka na śmierć i życie o obronę „darmowego krzemu” CUDA przed Wall Street.
  - **Klamra na końcu (Akt IV, ~6:25–7:20):** W 2016 r. prezes firmy, która odmówiła jednej karty, sam niesie pierwszą skrzynkę superkomputera DGX-1 (moc 250 serwerów) do OpenAI — prosto w ręce byłego studenta Hintona, Ilyi Sutskevera — a na biurku zostaje oprawiona pieczątka `NO` obok zegara `30 DAYS`.
- **Szkielet opowieści (inny niż w Buffecie):** Odmowa w punkcie krytycznym (2009) → skok do 2012 (skutek w sypialni) → cofnięcie do 3 wcześniejszych katastrof (1993–2008: NV1/Sega + IKOS → 3dfx/CUDA → Bumpgate/Wall Street) → powrót do 2009 i pełne zrozumienie odmowy → przełom 2012 i odwrócenie odmowy w klamrze 2016–2024.
- **Granica tonu (od których scen bez żartów i bez puzonów/akcentów muzycznych):**
  1. Zwolnienie 60 % załogi w 1996 (`zwolnienia_96`) — ciche wynoszenie kartonów, puste biurka, zero gagów;
  2. Rozmowa z Shoichiro Irimajirim w Tokio (`tokio_spowiedz`, `tokio_ratunek`) — szczerość w obliczu bankructwa, zero żartów;
  3. Krach 2008 i samotna obrona CUDA przy tablicy (`krach_80`, `samotny_cuda`) — powaga, ciężki puls basowy, bez puzonu i tabliczek-żartów.
- **Lokacje i palety (żadna z Buffetta!):** Chłodny łupkowy granat (`#121B2B`) + szmaragdowy neon krzemu (`#46B964` / `#76E040`) + bursztynowy neon knajpy lat 90. (`#D98A3C`) + mroźny błękit Toronto (`#1F344D`) + czerwień krachu i pieczątek (`#C93B32`). Żadnych beżowych domów z Omaha, przędzalni ani zimowych chat z Joulupukki.
- **Tempo (Rytm, „Tempo i obraz długiego filmu”, 8.12.2026):** średnio ~5,7 s na ujęcie (cel 5,0–6,5 s) · 1–2 konkretne akcje na ujęcie · **0 cięć w środku ujęcia** · zapowiedź **5 × ~1 s** (0,9 / 1,2 / 0,9 / 1,2 / 1,8 s) · zbliżenia i detale (`Z`, `D`) **~30 %** (cel ≥ 20 %).

## 1b. Idea filmu (Podręcznik → Retencja, zasada 0; reżyser 14.12.2026: „każdy film musi mieć ideę”)

- **Idea:** *Nie wygrywa ten, kto przewidzi przyszłość, tylko ten, kto przetrwa i nie porzuci swojego zakładu, kiedy
  wszyscy każą.* W tym filmie: Nvidia nie przewidziała AI — sama odmówiła Hintonowi jednej karty — a mimo to była
  gotowa, bo przeżyła trzy katastrofy i nie wyrzuciła CUDA, kiedy kazała Wall Street.
- **Dlaczego da się z nią nie zgodzić:** wielu powie, że Nvidia po prostu miała szczęście albo genialnie przewidziała
  AI. Film pokazuje odmowę z 2009 roku — dowód, że nie przewidziała — i lata płacenia za „pustą autostradę”.
- **Pytanie makro → idea:** „Why was the company that said no suddenly ready for AI?” (hak_pytanie, 0:32) →
  „the GPUs had the power — CUDA unlocked it” (dally_cytat, 4:59) → idea uogólniona w klamrze.
- **Próby idei** (bohater może ją porzucić): ikos_sejf 1:48 (ostatnie pieniądze na emulator), cuda_koszt 3:28 (gracze
  nie chcą CUDA, marże krwawią), wallstreet_bunt 3:59 (inwestorzy chcą wyrzucić CUDA) → samotny_cuda (Jensen odmawia).
- **Dowód:** klamra_koniec 5:58 — „They refused one free card — but never killed CUDA, and never stopped the
  thirty-day clock.”
- **Pierwsze zdanie prologu** (reżyser 15.12.2026: „to zdanie ma być jako pierwsze zdanie w prologu na początku”, D11):
  lektor od 1. sekundy nad zapowiedzią (zap_1 → zap_5: młot DirectX na NV1, likwidacja, korona 3dfx, płonące laptopy,
  DGX-1) — „The winner isn't whoever predicts the future — it's whoever survives and won't drop their bet when everyone says quit.” Kurtyna: „Today, most AI runs on Nvidia's chips.” Dotychczasowe pierwsze zdanie
  („In 2009, a struggling graphics maker refused one free card…”) wypadło; odmowę opowiada hak.
- W rozpisce: `RETENCJA["idea"]` w `ujecia/dane.py`; `scripts/kontrola_retencji.py` sprawdza zdanie, próby i dowód
  (0 błędów).

## 2. Fakty (cztery rodzaje źródeł; Wikipedia najwyżej jako mapa)

| Twierdzenie (tak, jak powie lektor) | Źródło (link i fragment) | Rodzaj źródła | Poza Wikipedią? | Jak pokażę |
|---|---|---|---|---|
| W 2009 r. prof. Geoffrey Hinton wysłał do NVIDII e-mail: „Powiedziałem tysiącowi badaczy uczenia maszynowego, żeby kupili karty NVIDII. Wyślecie mi jedną darmową?” — odpowiedzieli „nie” | Stephen Witt, *The Thinking Machine* (Viking, 2025) & *The New Yorker* (2023): „I sent an e-mail saying, 'Look, I just told a thousand machine-learning researchers they should go and buy Nvidia cards. Can you send me a free one?' They said no.” (`newyorker.com`, `wnycstudios.org`) | Książka + wywiad prasowy (relacja człowieka) | **TAK (hak)** | Monitor w gabinecie Hintona, list leci do Santa Clara, czerwona pieczątka `DENIED` |
| W 2012 r. studenci Hintona — Alex Krizhevsky i Ilya Sutskever — kupili dwie konsumenckie karty GTX 580; Krizhevsky uruchomił je w sypialni w domu rodziców, a rodzice płacili ogromny rachunek za prąd | Stephen Witt, *The Thinking Machine* (2025); relacja G. Hintona w *The New Yorker*: „Actually, it was his parents who paid for the quite considerable electricity costs” | Książka + relacja człowieka | **TAK (hak i zwrot)** | Sypialnia nocą, dwie świecące GTX 580 topią śnieg za oknem, licznik prądu wiruje jak śmigło |
| AlexNet rozbił konkurs ImageNet 2012 z bezprecedensową przewagą nad światowymi laboratoriami, uruchamiając erę deep learningu na GPU | Dokumentacja ImageNet ILSVRC 2012 (Krizhevsky, Sutskever, Hinton) & *The Thinking Machine* | Dokument naukowy + książka | Częściowo (szczegół sypialni i rachunku poza) | Zielony słupek wykresu ImageNet przebija sufit i rozrzuca słupki rywali |
| Założyciele Jensen Huang, Chris Malachowsky i Curtis Priem założyli NVIDIĘ (5 kwietnia 1993) po nocnych naradach w barze Denny's na Berryessa Road w East San Jose z ok. $40 000 | Tae Kim, *The Nvidia Way* (W. W. Norton, 2024); *Acquired* Podcast (`acquired.fm`); komunikat Denny's / *QZ* 2023 | Książka + podcast + prasa | TAK (szczegóły loży i $40k) | Czerwona loża Denny's, neon za oknem, dzbanek kawy, serwetka ze szkicem i nazwą `INVIDIA` |
| Przed założeniem firmy szef LSI Logic Wilf Corrigan zadzwonił do Dona Valentine'a (Sequoia Capital): „Wysyłam ci dzieciaka, jednego z najlepszych ludzi — daj mu pieniądze” | *Acquired* Podcast (wywiad i historia NVIDII, `acquired.fm`) + archiwum Sequoia Capital (`sequoiacap.com`) | Podcast + relacja archiwalna inwestora | **TAK** | Telefon na biurku, głos z głośnika, telefon w gabinecie Sequoia |
| Jensen przyznał, że położył pitch przed Valentine'em („barfed my pitch”), ale Valentine zainwestował $2M (przy wycenie $6M z Sutter Hill) ze słowami: „If you lose my money, I'll kill you” | *Acquired* Podcast (`acquired.fm`) + Sequoia Capital (`sequoiacap.com`) | Podcast + relacja człowieka | **TAK** | Kartki prezentacji rozsypują się po podłodze, Valentine kładzie czek i grozi palcem |
| Pierwszy chip NV1 (1995, Diamond Edge 3D) używał kwadratowych powierzchni (quadratic texture mapping) i miał wbudowane dwa porty padów Sega Saturn; Microsoft wybrał w DirectX trójkąty, co zabiło NV1 | Tae Kim, *The Nvidia Way* (2024); *Tom's Hardware* / *IEEE Computer* / archiwa *AnandTech* | Książka + prasa branżowa z epoki | TAK (detal portów Saturna i mechanika) | Detal karty z portami padów; wielki trójkąt DirectX miażdży kwadratowe kafelki |
| Po klapie NV1 i załamaniu projektu NV2 dla Segi NVIDIA zwolniła ok. 60 % pracowników i miała gotówkę na ok. 9 miesięcy (~$3M przy spalaniu ~$330k/mies.) | Tae Kim, *The Nvidia Way* (2024); relacje pracowników | Książka | **TAK** | Scena poważna: biurka pustoszeją, kartony wynoszone ze sceny |
| Jensen poleciał do Tokio i powiedział prezesowi Segi Shoichiro Irimajiriemu wprost: nasz chip nie zadziała, zerwij kontrakt, ale daj nam resztę pieniędzy, inaczej znikniemy — Irimajiri dał $5M w akcjach | *The Japan Times* (spotkanie w Tokio); *Acquired* Podcast; *The Nvidia Way* | Prasa + podcast + książka | TAK (dokładne trzy zdania) | Minimalistyczny gabinet shoji w Tokio, kontrakt na stole, czek $5M |
| Z ostatnich $3M gotówki Jensen wydał cały $1M (jedną trzecią kasy) na sprzętowy emulator IKOS, skracając projekt RIVA 128 z 2 lat do 9 miesięcy bez prawa do drugiego tape-outu | Tae Kim, *The Nvidia Way* (2024) | Książka | **TAK** | Ogromna szafa emulatora IKOS połyka jedną trzecią sejfu z banknotami; licznik 9 miesięcy |
| RIVA 128 (sierpień 1997) sprzedała milion sztuk w cztery miesiące, podnosząc przychód kwartalny z $5,5M do $23,5M, gdy firmie został ostatni miesiąc na wypłaty | Tae Kim, *The Nvidia Way* (2024); SEC Form S-1 (1998/1999) | Książka + dokument SEC | **TAK** | Taśma pudełek RIVA 128, słupek przychodu skacze 4×, zegar zatrzymuje się na `01` |
| Mantra Jensena od kryzysu 1996: „Our company is thirty days from going out of business” | *Fortune*, *The Nvidia Way* (Tae Kim, 2024), wywiady Jensena | Prasa + książka + relacja | TAK | Mechaniczny zegar `30 DAYS` na nitce wracający w kluczowych kryzysach |
| IPO NVIDII 22 stycznia 1999 na Nasdaq po $12 za akcję; prospekt SEC S-1 pokazał $92,7M przychodu za 9 mies. 1998 (napędzone przez RIVA 128) | SEC Form S-1 / prospekt końcowy NVIDIA (21–22.01.1999, `sec.gov`) | Dokument urzędowy (SEC) | **TAK** | Tablica Nasdaq `NVDA $12`, prospekt S-1 z liczbą `$92.7M` |
| Sega sprzedała swoje akcje NVIDII ok. 1999–2000 za ok. $15M (potrajając $5M inwestycji) — gdyby trzymała, byłyby warte miliardy; współzałożyciel Curtis Priem sprzedał wszystkie swoje akcje do 2006 | *The Next Web*, *Inc.*, wywiady z Irimajirim i Priemem | Prasa + relacje | TAK | Szybki uścisk dłoni `$5M → $15M`, a za plecami wykres rośnie poza sufit |
| W sierpniu 1999 GeForce 256 wprowadził pojęcie „GPU” (sprzętowe T&L), a 15 grudnia 2000 NVIDIA podpisała umowę zakupu aktywów i patentów rywala 3dfx (Voodoo) za $70M gotówki + 1M warunkowych akcji (zamknięcie 18.04.2001) | Komunikat prasowy 15.12.2000 (*EE Times*, *CNET*, *HotHardware*) + SEC Form 10-K NVIDIA (`sec.gov`) | Dokument SEC + prasa z epoki | **TAK** | Arena 3D: król Voodoo traci koronę, młot aukcyjny i umowa `$70M` |
| Doktorant ze Stanforda Ian Buck stworzył BrookGPU (obliczenia ogólne na kartach graficznych); Jensen zrekrutował go w 2004, a w listopadzie 2006 uruchomili CUDA na architekturze G80 | Wywiady z Ianem Buckiem (*Acquired*, Stanford), oficjalna dokumentacja CUDA 2006, *The Thinking Machine* | Podcast + relacja + dokumentacja | TAK | Tablica Stanforda, Ian Buck z kartami, zielony blok CUDA wbudowany w wafel krzemowy |
| 2 lipca 2008 NVIDIA zgłosiła w SEC Form 8-K wadliwy materiał lutowniczy w mobilnych GPU („Bumpgate”, laptopy Apple/HP/Dell), a w Q2 FY2009 zaksięgowała dokładnie $196M odpisu | SEC Form 8-K (2.07.2008) & Form 10-Q/10-K (`sec.gov`); *EE Times* (2008) | Dokument urzędowy (SEC) + prasa z epoki | **TAK** | Dymiące laptopy (jasny dym na ciemnym tle!), dokument SEC z pieczątką `-$196M` |
| W 2008 r. akcje NVIDII spadły niemal o 80 % (ok. 76–80 % od szczytu); Wall Street naciskało na porzucenie kosztownego CUDA, które nie przynosiło zysku | Raporty rynkowe 2008, SEC 10-K, *The Thinking Machine* (Stephen Witt) | Dokument + książka + prasa | TAK | Czerwony wykres spada przez podłogę, tłum analityków z tabliczkami `KILL CUDA!` |
| Po przełomie ImageNet 2012 Jensen wysłał list do całej firmy przestawiający NVIDIĘ na AI; Bill Dally ze Stanforda powiedział: „Without Jensen we'd be ten years behind” | Stephen Witt, *The Thinking Machine* (2025) | Książka + relacja człowieka | **TAK** | Tablica w Santa Clara: `GAMING` zmazane, pisane `AI`; cytat Billa Dally'ego |
| W sierpniu 2016 Jensen osobiście dostarczył do OpenAI w San Francisco pierwszy superkomputer DGX-1 (8× Tesla P100, 170 teraflopsów = 250 serwerów w jednej skrzyni) i podpisał flamastrem: „To Elon and the OpenAI Team! To the future of computing and humanity.” | *Fortune* (2016), *TOP500*, archiwum OpenAI/NVIDIA, *The Thinking Machine* | Prasa z epoki + dokument techniczny + książka | **TAK (puenta)** | Jensen osobiście niesie świecącą skrzynię DGX-1 do biura OpenAI, wręcza Ilyi Sutskeverowi i pisze dedykację |
| Po osiągnięciu $100 za akcję Jensen zrobił tatuaż logo NVIDII (rok tatuażu niepewny — w filmie bez daty, D5) i przyznał w *Fortune* (2017): „I was crying like a baby. My kids were with me, and they were like, 'Dad, you've gotta control yourself.'” | Wywiad Jensena Huanga dla *Fortune* (listopad 2017) | Wywiad prasowy (relacja człowieka) | **TAK (puenta / rozładowanie)** | Salon tatuażu, igła, fontanna papierowych łez, dzieci machają rękami |
| Jedna akcja z IPO 1999 ($12) po serii splitów (2:1, 3:2, 4:1, 10:1) rozrosła się do 480 akcji w 2024; 26 września 2023 Denny's odsłoniło mosiężną tabliczkę w loży założycieli | Dokumenty korporacyjne / historia splitów NVDA (`sec.gov`); *QZ* / *Hindustan Times* (26.09.2023) | Dokument finansowy + prasa | TAK | Papierowy bilet `$12` mnoży się w wachlarz 480 biletów; mosiężna tabliczka w Denny's |

- **Rodzaje źródeł w filmie (4 rodzaje):** (1) książki (*The Nvidia Way* Tae Kima, *The Thinking Machine* Stephena Witta), (2) podcasty i relacje ludzi (*Acquired* Podcast, wywiady G. Hintona, J. Huanga, I. Bucka, B. Dally'ego), (3) dokumenty urzędowe i techniczne (SEC Form S-1 1999, SEC 10-K 3dfx 2000, SEC Form 8-K/10-Q Bumpgate 2008, specyfikacja DGX-1 / ImageNet 2012), (4) gazety i magazyny z epoki (*The New Yorker*, *Fortune*, *EE Times*, *The Japan Times*).
- **Fakty spoza Wikipedii w haku:** e-mail Hintona z 2009 („Can you send me a free one?” → „They said no”) i rachunek rodziców Krizhevsky'ego za prąd (z *The Thinking Machine* / *The New Yorker*).
- **Fakty spoza Wikipedii w puencie:** dokładna dedykacja na pierwszym DGX-1 wręczonym byłemu studentowi Hintona + płacz przy tatuażu za $100 z wywiadu *Fortune* 2017 + 480 akcji z jednej akcji IPO po $12.
- **Sporne albo legendarne → jak powie lektor:** dokładne kwoty przychodu i odpisów podajemy zgodnie z SEC (`$92.7 million`, `$70 million`, `$196 million`), a słynną anegdotę o Valentine'ie i e-mailu Hintona podajemy jako relację ich samych („Huang later recalled…”, „Hinton recalled…”).
- **Inscenizacja wymyślona przez nas (gagi wizualne):** czerwona pieczątka `DENIED` spadająca z nitki, trójkąt DirectX miażdżący kwadraty, szafa IKOS zjadająca sejf, śnieg topniejący za oknem w Toronto i licznik prądu wirujący jak śmigło, licznik `30 DAYS` na nitce, papierowe łzy w salonie tatuażu. Lektor nigdy nie przypisuje postaciom zmyślonych cytatów.

### 2a. Weryfikacja faktów i poprawki kwestii (10.12.2026, przegląd scenariusza)

Tabela powyżej to stan po szkicu Gemini. Przy przeglądzie każde twierdzenie lektora sprawdzono w niezależnych źródłach
(wyszukiwanie w sieci, 10.12.2026). Kwestie zmienione w `ujecia/dane.py` (decyzja D5 w księdze świata):

| Było | Jest | Dlaczego (źródło) |
|---|---|---|
| Valentine wired $2 million | Sequoia backed them anyway | runda $2M to Sequoia $1M + Sutter Hill $1M (relacje inwestorów); groźba „lose my money, I'll kill you” zostaje |
| laid off 60%, under forty engineers | lay off about half of his hundred employees | potwierdzone „half of its 100 employees” (86Box, historia RIVA 128); 60 % i „<40” bez potwierdzenia |
| flew to Tokyo, Sega president | went to face Sega's boss | Irimajiri był w 1996 r. prezesem i CEO Sega of America, prezesem Segi od 1998 (Wikipedia, nippon.com); miejsce spotkania niepotwierdzone |
| NV2 chip failed, begged | NV2 was the wrong design, asked Sega to cancel — but still pay | słowa Jensena (przemówienie NTU 2023, Tom's Hardware, BGR) |
| Down to $3M, $1M IKOS emulator | bought a giant chip emulator from a company about to shut down | emulator i firma na skraju zamknięcia: Jensen w Acquired (10.2023); kwot i nazwy nie potwierdził żaden dostępny tekst |
| two years into nine months | skipped the prototype and went straight to the factory | „went straight to production… hadn't seen a prototype” (Acquired, PC Gamer, Moneywise) |
| sold one million chips fast | shipped — a million sold in four months | ~1 mln w 4 miesiące (Moneywise, Wikipedia RIVA 128) |
| revenue $5.5M → $23.5M | sales jumped from $5 million to $87 million | SEC S-1: przychód z produktów 9 mies. do IX 1997 $5,2M → 9 mies. do X 1998 $86,8M |
| hit Nasdaq at $12 after $92.7M | went public at $12 a share | 3,5 mln akcji po $12, 22.01.1999 (prospekt 424B4, sec.gov) |
| GeForce 256 coined the word GPU | was sold as the world's first GPU | nazwę „GPU” wymyślono wcześniej; NVIDIA reklamowała GeForce 256 jako pierwszy GPU |
| 3dfx patents for $70M in cash | what was left of 3dfx for $70M plus stock | $70M gotówki + 1 mln akcji (komunikat 15.12.2000) |
| CUDA embedded general-computing silicon… | launched CUDA — and started building it into every gaming chip | kwestia do wypowiedzenia; fakt bez zmian (G80, XI 2006) |
| plunged nearly 80% in months | lost over 80% in a year | ok. $39 (X 2007) → ok. $6 (XI 2008) |
| analysts demanded kill CUDA now | Investors called CUDA a money pit and wanted it gone | brak źródła na konkretne żądanie analityków; presja inwestorów opisana ogólnie |
| That crisis explains Hinton's email | That was the year Hinton's email arrived | związek przyczynowy był naszą interpretacją |
| parents quietly paid a massive electric bill | Hinton later joked: we paid for the cards — his parents paid for the electricity | słowa Hintona (36Kr, The New Yorker 2023) |
| making older methods instantly obsolete | won ImageNet 2012 with 15% errors — the runner-up made 26% | 15,3 % wobec 26,2 % (Krizhevsky i in., 2012) |
| pivoted overnight | bet the whole company on AI | „overnight” bez źródła |
| Dally: AI would lag ten years | Bill Dally: the GPUs had the power — CUDA unlocked it | cytatu o 10 latach nie znaleziono; ten jest potwierdzony (wywiad Dally'ego, MarketScreener) |
| packed 250 servers inside one box | squeezed the power of 250 servers into one box | 250 serwerów to porównanie wydajności NVIDII, nie zawartość skrzyni |
| Ilya — the student refused in 2009 | Hinton's student from that bedroom win | odmówiono Hintonowi, nie Ilyi |
| passed $100 in 2017 | promised: if the stock hit $100… | 2017 to rok wywiadu w Fortune, nie tatuażu (data tatuażu niepewna: 2014 lub wcześniej) |
| shares worth trillions | 480 — in a company worth trillions | 480 akcji to ok. $60 tys., biliony to wartość firmy |
| bronze plaque | plaque | materiału nie potwierdzono |
| hook: refused $500, built the whole empire | said no… suddenly ready for AI; most of AI runs on its chips | jaśniejsze pytanie haka i obietnica |
| finał: thirty-day clock never stopped | never killed CUDA, and never stopped the thirty-day clock | puenta łączy oba wątki osi |

Potwierdzone i bez zmian: Denny's i $40 000, „invidia”, telefon Corrigana, porty Sega Saturn i kwadraty NV1, trójkąty
DirectX, $5M od Segi i sprzedaż za $15M, mantra „thirty days”, odejście Priema i darowizny (Fortune 2024), Ian Buck
i BrookGPU, CUDA XI 2006, Bumpgate i odpis $196M, e-mail Hintona i odmowa (Witt, The New Yorker 2023), dwie GTX 580
w sypialni, DGX-1 dla OpenAI z dedykacją, tatuaż za $100 i płacz przy dzieciach (Fortune 16.11.2017), 480 akcji
z jednej akcji IPO, tabliczka w Denny's (IX 2023).

## 3. Szkice i opakowanie

- Szkice: `docs/filmy/nvidia/szkice/{a,b,c}/szkic.json` (budowa i kontrole: `szkice/buduj_szkice.py`, podsumowanie: `szkice/SZKICE.md`).
- Wybrany szkic: **A · One Free Card** (najlepsza oryginalność z testu 5 filmów, klamra 2009 → 2012 → 2016 spoza Wikipedii, idealne tempo 5–6,5 s bez cięć wewnątrz ujęcia).
- Opakowanie — trzy pary do Test & Compare (każda obiecuje to, co pokazuje pierwsza minuta; brak logo/znaków towarowych stron trzecich):

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| **1** | `How Refusing One Free GPU Built a $3 Trillion Empire` | Kontrast dwóch stron: po lewej mała karta gamingowa pod czerwoną pieczątką `DENIED` na granatowym tle; po prawej świecąca szmaragdowa skrzynia DGX-1 niesiona przez zszokowanego Jensena; u góry jedna tabliczka `THEY SAID NO?!` | Odmówiona karta (0:15) i zwrot ku imperium AI (0:27–0:39) |
| **2** | `How One Rejected Email Sparked the AI Revolution` | Duża twarz profesora w okularach trzymającego e-mail `FREE GPU?` po lewej, wielka czerwona pieczątka `NO` w środku, za oknem dwie zielone karty topiące śnieg | E-mail Hintona (0:11), odmowa (0:16) i sypialnia z 2012 (0:21) |
| **3** | `Why Nvidia Almost Died Three Times Before Winning AI` | Mechaniczny licznik `30 DAYS` pękający na nitkach nad głową Jensena, po lewej dymiący laptop, po prawej szmaragdowy blask wafla krzemowego | Kryzysy, dymiące biuro (0:15) i przetrwanie przez paranoję |

## 4. Pierwsze 3 minuty (Szkic A · One Free Card)

| Czas | Co się dzieje na scenie | Konflikt? | Kwestia EN |
|---|---|---|---|
| 0:00–0:06 | Zapowiedź (5 ujęć: 0,9 / 1,2 / 0,9 / 1,2 / 1,8 s): młot trójkąta, szafa IKOS, korona 3dfx, krach Wall Street, skrzynia DGX-1 | — | In two thousand nine, a struggling graphics company refused one free card — and nearly missed the AI revolution. |
| 0:06–0:09 | Kurtyna startu rozsuwa się na gabinet w Toronto | — | So how did they end up owning it? |
| 0:09–0:15 | **Pierwszy konflikt (0:11):** Profesor Hinton wysyła e-mail o jedną darmową kartę; papierowy list wystrzeliwuje w prawo | **tak** | A Toronto professor emailed Nvidia after telling a thousand scientists to buy their chips: send me one free card. |
| 0:15–0:21 | **Akcja (0:16):** List wpada z lewej w dymiące biuro w Santa Clara; wielka czerwona pieczątka `DENIED` rozbija monitor | **tak** | From a headquarters choking on crisis and red ink, the answer came back in one cold word: no. |
| 0:21–0:27 | **Akcja + gag (0:22):** Zimowa sypialnia w Toronto (2012): dwie karty GTX 580 ryczą, topią śnieg za oknem, licznik prądu wiruje | **tak** | Three years later, his students bought two gaming cards themselves and ran them hot inside a parent's bedroom. |
| 0:27–0:33 | **Zwrot (0:29):** Detal wykresu ImageNet 2012 — zielony słupek z sypialni rozbija sufit nad rywalami | **tak** | Those two gaming cards shattered the world's biggest AI contest and left tech giants stunned overnight. |
| 0:33–0:39 | Pytanie osi: w Santa Clara Jensen puszcza flamaster patrząc na wykres | — | Why was the company that refused one five-hundred-dollar card the only one ready for that night? |
| 0:39–0:44 | Pomost w czasie: ściemnienie i zawieszka `EAST SAN JOSE, 1993` nad neonem Denny's | — | The answer starts sixteen years earlier in a sticky diner booth in East San Jose. |
| 0:44–3:00 | Akt I: Denny's (1993) → nieudany pitch i groźba Valentine'a (1993, **akcja**) → młot DirectX miażdży NV1 (1995, **akcja**) → zwolnienia 60 % (1996, powaga) → spowiedź w Tokio przed Irimajirim (1996, powaga) → szafa IKOS za $1M i RIVA 128 (1997, **akcja**) | **tak (7 akcji < 3:00)** | Szczegóły w `dane.py` i `ROZPISKA.md` |

- Pierwszy konflikt w sekundzie: **0:11** (limit ≤ 0:20) · akcje przed 3:00: **7** (limit ≥ 3) · najdłuższa przerwa bez akcji w pierwszych 3 min: **~29 s** (limit ≤ 75 s).
- W 0:06–0:30 nie ma przedstawiania z podpisami, objaśniania pojęć ani tła od początku chronologii: **SPRAWDZONE**.

## 4b. Przebudowa pod retencję (13–14.12.2026, decyzja D10)

Powód: wyniki „Warrena Buffetta” (średni czas 2:46 z 6:57, odpływ 2:20–3:30 na kronice „w roku X”) i cel reżysera:
średni czas obejrzenia **co najmniej 4:00** (Podręcznik → Retencja, rozdział 16). Tabela z sekcji 4 to stan sprzed
przebudowy; obowiązuje ta niżej (z `ujecia/dane.py`, łącznik i stawka z adnotacji `RETENCJA`).

- Kwestie: 27 przepisanych na łańcuch ALE/DLATEGO (29 × „ale”, 30 × „dlatego”), 0 kwestii zaczynanych datą
  (było 14, 22 %); fakty bez zmian względem 2a (te same źródła), zmienił się szyk i łącznik.
- Pętla makro: „Why was the company that said no suddenly ready for AI?” (hak_pytanie, 0:30) → dally_cytat (4:57, 81 %);
  14 mikropętli, zazębionych; punkt obietnicy: stanford_buck w 2:58 (49 %) — „the real clue to our mystery”.
- Wycięte ujęcia bez stawki: dennys_nazwa, dennys_wyjscie, valentine_tel, priem_odchodzi (z miejscem rpi).
- Głos: J-cut 0,3 s, przerwy między kwestiami 0,65–0,95 s (średnio 0,65 s, było 1,48 s), po puencie 1,0 s, cisza
  1,4 s w 4 miejscach. Muzyka: 18 bloków tematów, najdłuższy 63 s.
- Długość **6:07** (było 7:03), po D11 **6:09**. Uczciwie: 4:00 przy 6:09 to ok. 65 % średniego obejrzenia — więcej, niż kanał miał
  dotąd (Buffett ok. 40 %). Dłuższy film podnosi minuty tylko beatami ze stawką; propozycje dla reżysera w raporcie.
- Kontrola: `python3 scripts/kontrola_retencji.py docs/filmy/nvidia/ujecia` — 0 błędów, 0 uwag
  (raport `kontrola_retencji.md`).

| Czas | Ujęcie | Łącznik | Stawka | Pętla | Kwestia EN |
|---|---|---|---|---|---|
| 0:00.0 | zap_1 | — |  |  | The winner isn't whoever predicts the future — it's whoever survives and won't drop their bet when everyone says quit. *(D11, 15.12: idea filmu; wcześniej „In 2009, a struggling graphics maker refused one free card — and almost missed AI.”)* |
| 0:02.4 | zap_2 | — |  |  |  |
| 0:03.0 | zap_3 | — |  |  |  |
| 0:05.1 | zap_4 | — |  |  |  |
| 0:06.2 | zap_5 | — |  |  |  |
| 0:08.3 | kurtyna | — |  |  | Today, most AI runs on Nvidia's chips. *(D11: kurtyna 4,2 s; od tej chwili czasy niżej +2,1 s)* |
| 0:10.5 | hak_email | ale |  |  | Yet it all began when a Toronto professor asked Nvidia for one free card. |
| 0:16.3 | hak_dym | ale | tak |  | Inside a crisis headquarters, someone stamped back a cold no. |
| 0:20.5 | hak_sypialnia | dlatego |  |  | So his students bought two gaming cards and turned a bedroom into an oven. |
| 0:26.2 | hak_wykres | ale | tak |  | That bedroom rig crushed the world's top image-recognition contest. |
| 0:30.3 | hak_pytanie | dlatego | tak | otwiera makro | So why was the company that said no suddenly ready for AI? |
| 0:36.4 | hak_most | dlatego | tak | otwiera: Who threatened them with death — and why? | The answer starts in a loud 1993 diner — and with a death threat. |
| 0:42.8 | dennys_trojka | dlatego | tak |  | Here, Jensen Huang and two engineer friends quit their jobs and bet $40,000 on 3D gaming chips. |
| 0:50.6 | valentine_pitch | ale | tak |  | But $40,000 wasn't enough, and Jensen admits his pitch to investor Don Valentine was terrible. |
| 0:57.8 | valentine_grozba | ale | tak | otwiera: Will they lose Valentine's money?; zamyka: Who threatened them with death — and why? | Sequoia backed them anyway — and Valentine warned: lose my money, I'll kill you. |
| 1:03.4 | nv1_porty | ale | tak |  | They nearly did: their first chip, NV1, even bolted Sega gamepad ports onto PCs. |
| 1:09.9 | nv1_kwadraty | ale | tak |  | Worse, instead of triangles, Nvidia gambled everything on curved squares called quads. |
| 1:14.9 | nv1_mlot | ale | tak |  | Microsoft built DirectX on triangles — crushing quads. |
| 1:18.3 | nv1_polki | dlatego | tak |  | Almost every NV1 came back from the stores, and cash ran nearly dry. |
| 1:24.6 | zwolnienia_96 | dlatego | tak |  | Jensen had to lay off about half of his hundred employees. |
| 1:30.1 | tokio_wejscie | dlatego | tak |  | Nearly broke, Jensen went to face Sega's boss, Shoichiro Irimajiri. |
| 1:34.3 | tokio_spowiedz | ale | tak | otwiera: Will Sega pay for a chip it will never get? | He admitted NV2 was the wrong design, and asked Sega to cancel — but still pay. |
| 1:41.2 | tokio_ratunek | ale | tak | zamyka: Will Sega pay for a chip it will never get? | Moved by his honesty, Irimajiri turned $5 million into a lifeline investment. |
| 1:46.8 | ikos_sejf | ale | tak | otwiera: Will the last try work? | The money covered one last try, so Jensen bought an emulator from a company about to shut down. |
| 1:54.1 | ikos_wyscig | dlatego | tak |  | With cash for one shot, they skipped the prototype and went straight to the factory. |
| 2:00.2 | riva_premiera | ale | tak | zamyka: Will the last try work? | It worked: the RIVA 128 shipped in 1997 — a million sold in four months. |
| 2:08.1 | riva_przychod | dlatego | tak |  | Sales jumped from $5 million to $87 million within a year. |
| 2:13.1 | riva_zegar | ale | tak | otwiera: Will they ever stop the thirty-day clock?; zamyka: Will they lose Valentine's money? | Nvidia survived — yet Jensen kept reminding everyone they were thirty days from ruin. |
| 2:18.9 | ipo_dzwon | dlatego |  | otwiera: What did that $12 share become? | Wall Street took notice: Nvidia went public at $12 a share — remember that number. |
| 2:25.5 | sega_sprzedaz | ale |  |  | Sega cashed out $15 million — decades too early. |
| 2:29.2 | geforce_gpu | ale | tak |  | Nvidia doubled down: GeForce 256 was sold as the first GPU, taking 3D math off the CPU. |
| 2:38.9 | dfx_krol | ale | tak | otwiera: Can they topple the king of 3D? | But one rival still ruled 3D gaming like royalty: 3dfx, makers of Voodoo cards. |
| 2:46.2 | dfx_wyscig | dlatego | tak |  | Nvidia shipped faster chips every six months until 3dfx stumbled and cracked. |
| 2:52.3 | dfx_korona | dlatego | tak | zamyka: Can they topple the king of 3D? | So Nvidia bought what was left of the king for $70 million plus stock. |
| 2:58.1 | stanford_buck | ale |  | otwiera: What did Ian Buck's hack turn into?; punkt obietnicy | But the real clue to our mystery hid at Stanford, where Ian Buck hacked gaming cards to run science. |


## 4c. Akt 5 „Everyone Says Quit” — krach 2022 i ChatGPT (15.12.2026, decyzja D12)

Powód: reżyser 15.12 („A jest sens?” → „Tak”) — dopisać scenę o 2022 i ChatGPT, jeśli niesie stawkę i dowodzi idei.
Krach 2022 to najmocniejsza próba idei w filmie: rynek mówi „odpuść” (−66 %, zakaz eksportu), a Jensen podnosi zakład
(R&D +39 %, H100). ChatGPT pół roku później zamienia ten zakład w kolejki. Pozew Intela pominięty: akt ma już dwa ciosy,
trzeci byłby kroniką bez nowej stawki.

| Ujęcie | Miejsce | Kwestia EN | Fakt i źródło |
|---|---|---|---|
| krypto_wyprzedaz | sklep_zewn97 (2022, plener) | But in 2022 crypto crashed, and miners dumped their used gaming cards by the crate. | Krach krypto 2022 i koniec kopania na kartach po przejściu Ethereum na proof-of-stake (09.2022); używane karty zalewają rynek — [RCR Wireless](https://www.rcrwireless.com/20220825/network-infrastructure/nvidia-earnings-fall-short-on-gaming-glut) |
| krach_22 | magazyn22 | Gaming sales fell by a third, unsold chips piled up, and Nvidia's stock lost two-thirds. | II kw. FY23: gaming −33 % r/r, odpisy zapasów ok. $1,2–1,3 mld — [NVIDIA, wyniki wstępne](https://nvidianews.nvidia.com/news/nvidia-announces-preliminary-financial-resultsfor-second-quarter-fiscal-2023); kurs od szczytu 11.2021 do dołka 13.10.2022 ok. −66 % (zamknięcia; Benzinga: −68 % śródsesyjnie) — [Benzinga](https://benzinga.com/trading-ideas/long-ideas/23/03/31374305/as-chatgpt-frenzy-grows-heres-how-much-1000-invested-in-nvidia-during-october-lows-would) |
| zakaz_chiny | magazyn22 | Worse, Washington blocked sales of its top AI chips to China. | 31.08.2022: licencja na eksport A100/H100 do Chin, ok. $400 mln sprzedaży zagrożone — [CNBC](https://www.cnbc.com/2022/08/31/nvidia-stock-falls-after-us-government-restricts-chip-sales-to-china.html) |
| badania_40 | lab16 (2022) | Yet Jensen raised research spending almost 40%, doubling down on H100, a chip built for AI. | FY2023: przychód $26,97 mld (płasko), R&D $7,34 mld wobec $5,27 mld (+39 %) — [NVIDIA FY2023](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-fourth-quarter-and-fiscal-2023), [CFO commentary (SEC)](https://sec.gov/Archives/edgar/data/1045810/000104581023000014/q4fy23cfocommentary.htm), [macrotrends](https://www.macrotrends.net/stocks/charts/NVDA/NVDA/research-development-expenses); H100 ogłoszony w marcu 2022 |
| chatgpt_start | openai16 (11.2022) | But that November, OpenAI — the lab with Jensen's first DGX-1 — launched ChatGPT. | Start 30.11.2022; pierwszy DGX-1 trafił do OpenAI w 2016 (sekcja 2a) |
| chatgpt_100m | openai16 (11.2022) | Trained on Nvidia chips, it hit 100 million users in two months — the fastest-growing app yet. | UBS przez Reuters, 1.02.2023 — [Reuters/Yahoo](https://finance.yahoo.com/news/1-chatgpt-sets-record-fastest-051929384.html?.tsrc=rss); dziesiątki tysięcy A100 w superkomputerze Microsoftu dla OpenAI — [Bloomberg](https://www.bloomberg.com/news/articles/2023-03-13/microsoft-built-an-expensive-supercomputer-to-power-openai-s-chatgpt) |
| iphone_moment | gtc23 | Jensen called it AI's iPhone moment — and every tech giant rushed to buy H100s. | GTC 21.03.2023 (online): „We are at the iPhone moment of AI” — [blog NVIDII](https://blogs.nvidia.com/blog/gtc-keynote-spring-2023) |
| kolejka_h100 | hq_zewn23 (plener) | Waitlists grew so long that Elon Musk joked GPUs were harder to get than drugs. | WSJ CEO Council, 23.05.2023: „GPUs at this point are considerably harder to get than drugs” — [Mint](https://www.magzter.com/stories/newspaper/Mint-Mumbai/THE-AI-BOOM-RUNS-ON-CHIPS-BUT-THEIR-SUPPLY-TRAILS-DEMAND) |
| splity_480 | gielda (2024) | Each $12 IPO share became 480 — and Nvidia soared past $3 trillion. | bez zmian faktów (sekcja 2a); „after ChatGPT” wypada, bo ChatGPT ma własną scenę |

- Akt 4 kończy się na tatuaz_placz (kurtyna aktu V); splity_480, dennys_tabliczka i klamra_koniec przechodzą do aktu 5.
- Nowe pętle: „Will Jensen drop the AI bet this time?” (zakaz_chiny → badania_40), „Will the H100 bet pay off?”
  (badania_40 → kolejka_h100). badania_40 to czwarta próba idei.
- Nowe miejsca: magazyn22, gtc23 (studio keynote bez widowni — GTC 2023 była online), hq_zewn23 (plener). Warianty
  2022: sklep_zewn97, lab16, openai16 (rymy z 1997 i 2016: ten sam sklep, ta sama prasa, ten sam DGX-1).
- Długość **7:06** (73 ujęcia, średnio 5,83 s). Obietnica stanford_buck 42 %, makro zamknięte w dally_cytat 70 %.
  4:00 przy 7:06 to ok. 56 % średniego obejrzenia — łatwiej niż 65 % przy 6:09, ale tylko jeśli widz dotrwa do aktu 5.
- Kontrola: `kontrola_retencji.py` 0 błędów, 0 uwag; `kontrola_ksiegi.py` 0/0/0. Ujęcia narysowane (arkusze klatek
  obejrzane): `kontrola_ukladu.py` 0 we wszystkich 9 ujęciach aktu, `kontrola_ruchu.py` 0 błędów, `kontrola_ciaglosci.py` 0,
  `render.py kontrola 63–71` OK, `kontrola_scenografii.py` OK (37 miejsc, 9 plenerów, 16 % ujęć), dźwięk każdego zdarzenia
  w `efekty.py`. Lektor: 8 nowych kwestii i zmieniona kwestia splity_480 do nagrania.

## 5. Scenografia (trzy podejścia do powtarzających się scenerii, 100 % własne)

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| **Biuro / Laboratorium NVIDIA (Santa Clara)** | 1995–1997: ciasny start-up z kartonami, tablicą kwadratów i licznikiem `30 DAYS` | 2006–2009: ciemne laboratorium krzemu z dymiącymi laptopami i czerwonym wykresem | 2012–2016: nowoczesna ciemno-szmaragdowa hala inżynierska z białą tablicą `AI` |
| **Świat inwestorów i rywali** | 1993 Sequoia Capital: gabinet Dona Valentine'a z mahoniowym biurkiem i telefonem | 1996 Tokio (Sega): minimalistyczny gabinet z ekranami shoji i nocną panoramą Tokio | 1999–2000 Arena 3D & Nasdaq: neonowa scena targów 3dfx vs GeForce i tablica IPO `$12` |
| **Świat nauki / AI** | 2004 Stanford: sala laboratoryjna Iana Bucka z tablicą równań BrookGPU | 2009 Toronto: zawalony książkami gabinet prof. Hintona z monitorem CRT | 2012 Toronto: zimowa sypialnia Alexa Krizhevsky'ego z oknem na śnieg i licznikiem prądu |
| **Detale krzemu i dokumentów (ciemne tło)** | 1995: zbliżenie karty NV1 z portami padów i trójkątem DirectX | 2006–2008: wafel krzemowy z zielonym blokiem CUDA i dokument SEC `-$196M` | 2012–2024: wykres ImageNet 2012 i wachlarz 480 akcji z biletu `$12` |
| **Bar Denny's i finał (San Jose / SF)** | 1993: nocna czerwona loża Denny's z neonem za szybą i dzbankiem kawy | 2016: jasny loft OpenAI w San Francisco (wniesienie DGX-1) | 2017 / 2023: salon tatuażu (`$100`) i dzienna loża Denny's z mosiężną tabliczką |

- Dekoracji na każde 2 minuty: **≥ 7** (limit ≥ 4) · każda lokacja ma własną paletę i własne wnętrze · ta sama dekoracja stoi najwyżej ok. 28 s pod rząd · ZERO arkuszy/mebli z poprzednich filmów (Wytyczne 1.33).

## 6. Kontrole i produkcja (stan na 9.12.2026 — v4 wdrożenie wiążącej oceny Gemini 4 próbek i danych YouTube Studio)

| Kontrola | Narzędzie | Wynik |
|---|---|---|
| Rytm rozpiski, tempo i unikalność | `docs/filmy/nvidia/ujecia/dane.py` | **0 uwag** · 69 ujęć, `6:55.9` (`415,9 s`), śr. `6,03 s/ujęcie` (cel 5,0–6,5 s), Z+D `31,9 %`, **69/69 unikalnych długości ujęć (`0,6–10,3 s`)** · skrócone otwarcie i 1. minuta (`kurtyna` `2,5 s`, `hak_email` `5,4 s`, Denny's `12,4 s`), `dfx_*` `20,0 s`, stół DGX-1 `18,7 s`; pauzy `TEATR_TEMPO=1.08`, `PAUZY_SKALA=0.65` |
| Ciągłość księgi świata | `kontrola_ksiegi.py` + Studio `/continuity/check` | **0 / 0 / 0** (waga 3 / 2 / 1) |
| Oryginalność języka | `scripts/powtorzenia_kwestii.py nvidia` | **0 par** z `431` kwestiami innych filmów kanału |
| Różnorodność scenografii | `output/nvidia/kontrola_scenografii.py` | **0 błędów** · `30` dekoracji w filmie, min. `7`, śr. `11,2` w oknie 120 s, maks. `19,7 s` (`sc_nasdaq99` od `2:51.4`) |
| Obce wycinki i meble | `scripts/kontrola_filmu.py nvidia` | **0 obcych** — 100 % własny zestaw (`zestaw_nv.py`, własny `zegar_biurowy` w Sequoia zamiast `licznik_prad`, `blur=0` + większe napisy pod telefon, `BROOK GPU / MATH -> PIXELS`, miniatury A/B/C przebudowane pod CTR mobile) |
| Ciągłość klatek i cięć | `output/nvidia/kontrola_ciaglosci.py` | **0 błędów** na wszystkich 69 ujęciach (`PRZEMIANY` dla `hak_pytanie`, `dennys_wyjscie`, `valentine_grozba`, `tokio_ratunek`, `alex_prad`, `tatuaz_placz`) |
| Układ sceny (dłonie/meble) | `SZKIC=1 output/nvidia/kontrola_ukladu.py --krok 3` | **0 błędów** we wszystkich sprawdzonych klatkach (`krok 3`) |
| Test „końca świata” | `SZKIC=1 output/nvidia/render.py kontrola` | **69/69 OK**, **0 pustek** (0 px magenty) |
| Kontrola ruchu | `PROCESY=3 output/nvidia/kontrola_ruchu.py` | **0 błędów, 0 uwag** na 69/69 ujęciach (`pierwsza zmiana ≤ 0,5 s`, wyrównane ćwiartki) |
| Zoomy, napisy pod telefon i poprawki v4 | Przegląd klatek `1280×720` (`hak_email`, `hak_dym`, `dennys_*`, `valentine_tel`, `dfx_korona`, `stanford_buck`, `dgx_podpis`) + 4 próbki `nvidia_akt{1..4}_lekka.mp4` | Wdrożono dynamiczne najazdy (`hak_email`, punch-in `DENIED` w `hak_dym` z kontekstem `2009 CRISIS · -80%`, zoom na stół i kelnerkę w Denny's, `dfx_krol`/`wyscig`/`korona`, `dgx_podpis` `TO THE FUTURE`), zastąpiono `licznik_prad` klasycznym `zegar_biurowy` w `sc_sequoia93`, powiększono napisy na rekwizytach/tablicy Stanforda oraz przebudowano miniatury A/B/C (`miniatury_test_compare_320.png`) |
| Dźwięk 3-stanowy (`a2` + `a3`) | `dzwiek_baza.py` + `efekty.py` | Przebudowano muzykę na 3 wyraźnie rozdzielone stany (`zapowiedz` `-17,77 dBFS`, `diner90` `-21,38 dBFS` Rhodes, `kryzys` `-23,37 dBFS` sub-dron + ciemne smyczki + 0 perkusji w `POWAGA`, `arena` `-19,78 dBFS`, `triumf_ai` `-17,83 dBFS`, twarde wyciszenia ciszy na ciosach) oraz przeliczono efekty (`415,90 s` oba, szczyt `0,8027`) |
| Studio i podgląd na żywo | `studio_film.py` + `kontrola_filmu.py nvidia --studio --podglad` | Projekt `prj_3e463b82f9a14a0e`, oś 69 ujęć (`415,9 s`), klatki v1 (rew. `921`), audio (rew. `924`), ciągłość `0/0/0`, podgląd WebGL `na_zywo.py` **69/69** (`wersja 1`, `0/1519` rozjazdów tekstur, `658/658` PNG), `kontrola_filmu.py --studio --podglad` `[OK]` poza lektorem PC |

## 7. Pakiet dla reżysera (lektor + render końcowy)

- Lektor EN (`output/nvidia/lektor_en.py`, 65 kwestii ze słownikiem `WYMOWA`) oraz render końcowy 1080p (`output/nvidia/zloz.py`, `pc/1_nagraj_lektora.bat`, `pc/2_renderuj_film.bat`, `paczka_pc.py`) przygotowane pod PC z kartą NVIDIA RTX — zgodnie z zasadą `AGENTS.md` render końcowy uruchamia wyłącznie reżyser po odsłuchu i zatwierdzeniu montażu w Studio.

## 8. Publikacja i miniatury

- 3 warianty Test & Compare wygenerowane i obejrzane (`output/nvidia/publikacja/miniatura_{A,B,C}.png` + `miniatury_test_compare_320.png`) oraz pełny opis z rozdziałami, źródłami, przypiętym komentarzem i deklaracją wykonania w `output/nvidia/publikacja/PUBLIKACJA.md`.

## 9. Prognoza w ciemno (zapisana przed publikacją — 8.12.2026)

- **Założenie główne (kąt „One Free Card”):** Odbiorcy z YouTube widzieli już dziesiątki generycznych biografii „How Nvidia Built a $3T Empire” i „How Sega Saved Nvidia”. Oparcie całej dramaturgii o mało znany, ironiczny e-mail Geoffreya Hintona z 2009 r. (odmowa 1 darmowej karty → 3 kryzysy wyjaśniające *dlaczego* → sypialnia 2012 → osobista dostawa DGX-1 do Ilyi Sutskevera w OpenAI) powinno podnieść retencję pierwszych 30 sekund i pierwszych 3 minut powyżej typowych filmów biograficznych kanału.
- **Prognozowany CTR (Test & Compare, 7 dni):** **5,5–7,5 %** (faworyt: wariant **A** `How Refusing One Free GPU Built a $3 Trillion Empire` + `THEY SAID NO?!`, silny kontrast wizualny między czerwoną pieczątką `DENIED` a świecącą skrzynią `DGX-1 · $3T`; wariant **C** `TWO $500 CARDS` jako drugi kandydat dla publiki gaming/tech).
- **Prognozowana retencja:** **68–74 % w 0:30** (szybka 5-cięciowa zapowiedź + ironiczny konflikt w 0:10), **48–54 % AVD** (~3:30–3:55 z 7:18 dzięki szybkiemu tempu 6,35 s/ujęcie i 27 wariantom scenografii).
- **Największe ryzyko do weryfikacji po 48 h:** czy techniczne nazwy w akcie I–II (`IKOS`, `3dfx`, `RIVA 128`) nie spowodują lekkiego spadku retencji w 2:00–3:30 u mniej technicznych widzów — do sprawdzenia na wykresie retencji w YouTube Studio po 48 h.

## 10. Wyniki

- [do uzupełnienia po publikacji: 48 h / 7 dni / 28 dni]
