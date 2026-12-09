# Karta filmu: NVIDIA — How Refusing One Free GPU Built a $3 Trillion Empire

Kolejność i zasady: Podręcznik → „Metoda filmu od A do Z” (`docs/podrecznik/00_METODA.md`), „Oryginalność i bezpieczeństwo
kanału” (`docs/podrecznik/14_ORYGINALNOSC.md`, zasady z 8.12.2026 — pierwszy długi film po „Warrenie Buffecie”).

Paper Theatre · lektor EN · 16:9 · **cel ok. 7:20** (eksperyment 4 z Metody „krótszy film 6–8 min” + pierwsze pełne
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
| W 2017 r. po osiągnięciu $100 za akcję Jensen zrobił tatuaż logo NVIDII i przyznał w *Fortune*: „I was crying like a baby. My kids were with me, and they were like, 'Dad, you've gotta control yourself.'” | Wywiad Jensena Huanga dla *Fortune* (listopad 2017) | Wywiad prasowy (relacja człowieka) | **TAK (puenta / rozładowanie)** | Salon tatuażu, igła, fontanna papierowych łez, dzieci machają rękami |
| Jedna akcja z IPO 1999 ($12) po serii splitów (2:1, 3:2, 4:1, 10:1) rozrosła się do 480 akcji w 2024; 26 września 2023 Denny's odsłoniło mosiężną tabliczkę w loży założycieli | Dokumenty korporacyjne / historia splitów NVDA (`sec.gov`); *QZ* / *Hindustan Times* (26.09.2023) | Dokument finansowy + prasa | TAK | Papierowy bilet `$12` mnoży się w wachlarz 480 biletów; mosiężna tabliczka w Denny's |

- **Rodzaje źródeł w filmie (4 rodzaje):** (1) książki (*The Nvidia Way* Tae Kima, *The Thinking Machine* Stephena Witta), (2) podcasty i relacje ludzi (*Acquired* Podcast, wywiady G. Hintona, J. Huanga, I. Bucka, B. Dally'ego), (3) dokumenty urzędowe i techniczne (SEC Form S-1 1999, SEC 10-K 3dfx 2000, SEC Form 8-K/10-Q Bumpgate 2008, specyfikacja DGX-1 / ImageNet 2012), (4) gazety i magazyny z epoki (*The New Yorker*, *Fortune*, *EE Times*, *The Japan Times*).
- **Fakty spoza Wikipedii w haku:** e-mail Hintona z 2009 („Can you send me a free one?” → „They said no”) i rachunek rodziców Krizhevsky'ego za prąd (z *The Thinking Machine* / *The New Yorker*).
- **Fakty spoza Wikipedii w puencie:** dokładna dedykacja na pierwszym DGX-1 wręczonym byłemu studentowi Hintona + płacz przy tatuażu za $100 z wywiadu *Fortune* 2017 + 480 akcji z jednej akcji IPO po $12.
- **Sporne albo legendarne → jak powie lektor:** dokładne kwoty przychodu i odpisów podajemy zgodnie z SEC (`$92.7 million`, `$70 million`, `$196 million`), a słynną anegdotę o Valentine'ie i e-mailu Hintona podajemy jako relację ich samych („Huang later recalled…”, „Hinton recalled…”).
- **Inscenizacja wymyślona przez nas (gagi wizualne):** czerwona pieczątka `DENIED` spadająca z nitki, trójkąt DirectX miażdżący kwadraty, szafa IKOS zjadająca sejf, śnieg topniejący za oknem w Toronto i licznik prądu wirujący jak śmigło, licznik `30 DAYS` na nitce, papierowe łzy w salonie tatuażu. Lektor nigdy nie przypisuje postaciom zmyślonych cytatów.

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

## 5. Scenografia (trzy podejścia do powtarzających się scenerii, 100 % własne)

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| **Biuro / Laboratorium NVIDIA (Santa Clara)** | 1995–1997: ciasny start-up z kartonami, tablicą kwadratów i licznikiem `30 DAYS` | 2006–2009: ciemne laboratorium krzemu z dymiącymi laptopami i czerwonym wykresem | 2012–2016: nowoczesna ciemno-szmaragdowa hala inżynierska z białą tablicą `AI` |
| **Świat inwestorów i rywali** | 1993 Sequoia Capital: gabinet Dona Valentine'a z mahoniowym biurkiem i telefonem | 1996 Tokio (Sega): minimalistyczny gabinet z ekranami shoji i nocną panoramą Tokio | 1999–2000 Arena 3D & Nasdaq: neonowa scena targów 3dfx vs GeForce i tablica IPO `$12` |
| **Świat nauki / AI** | 2004 Stanford: sala laboratoryjna Iana Bucka z tablicą równań BrookGPU | 2009 Toronto: zawalony książkami gabinet prof. Hintona z monitorem CRT | 2012 Toronto: zimowa sypialnia Alexa Krizhevsky'ego z oknem na śnieg i licznikiem prądu |
| **Detale krzemu i dokumentów (ciemne tło)** | 1995: zbliżenie karty NV1 z portami padów i trójkątem DirectX | 2006–2008: wafel krzemowy z zielonym blokiem CUDA i dokument SEC `-$196M` | 2012–2024: wykres ImageNet 2012 i wachlarz 480 akcji z biletu `$12` |
| **Bar Denny's i finał (San Jose / SF)** | 1993: nocna czerwona loża Denny's z neonem za szybą i dzbankiem kawy | 2016: jasny loft OpenAI w San Francisco (wniesienie DGX-1) | 2017 / 2023: salon tatuażu (`$100`) i dzienna loża Denny's z mosiężną tabliczką |

- Dekoracji na każde 2 minuty: **≥ 7** (limit ≥ 4) · każda lokacja ma własną paletę i własne wnętrze · ta sama dekoracja stoi najwyżej ok. 28 s pod rząd · ZERO arkuszy/mebli z poprzednich filmów (Wytyczne 1.33).

## 6. Kontrole i produkcja (stan na 9.12.2026 — v3.2 zero szpar na stołach, większe obiekty, naprawa cache tekstur na_zywo i 22 markery reżysera)

| Kontrola | Narzędzie | Wynik |
|---|---|---|
| Rytm rozpiski, tempo i unikalność | `docs/filmy/nvidia/ujecia/dane.py` | **0 uwag** · 69 ujęć, `7:24.0` (`444,0 s`), śr. `6,43 s/ujęcie` (cel 5,0–6,5 s), Z+D `30,4 %`, **69/69 unikalnych długości ujęć (`0,6–10,8 s`)** · otwarcie `2,4 / 0,6 / 2,1 / 1,1 / 1,8 / 3,4 s` + zmienione wszystkie długości `1..20` |
| Ciągłość księgi świata | `kontrola_ksiegi.py` + Studio `/continuity/check` | **0 / 0 / 0** (waga 3 / 2 / 1) |
| Oryginalność języka | `scripts/powtorzenia_kwestii.py nvidia` | **0 par** z `431` kwestiami innych filmów kanału |
| Różnorodność scenografii | `output/nvidia/kontrola_scenografii.py` | **0 błędów** · `29` dekoracji w filmie, min. `7`, śr. `10,8` w oknie 120 s, maks. `27,3 s` (`sc_nasdaq99` od `3:08.9`) |
| Obce wycinki i meble | `scripts/kontrola_filmu.py nvidia` | **0 obcych** — 100 % własny zestaw (`zestaw_nv.py`, +22 nowe rekwizyty w v3, `jensen_mlody_o`, 3 nowe wielowarstwowe dekoracje `dennys_zewn`, `nasdaq_parkiet`, `autostrada_cuda`) |
| Ciągłość klatek i cięć | `output/nvidia/kontrola_ciaglosci.py` | **0 błędów** na wszystkich 69 ujęciach (`PRZEMIANY` dla `hak_pytanie`, `dennys_wyjscie`, `valentine_grozba`, `tokio_ratunek`, `alex_prad`, `tatuaz_placz`) |
| Układ sceny (dłonie/meble) | `SZKIC=1 output/nvidia/kontrola_ukladu.py --krok 3` | **0 błędów** we wszystkich sprawdzonych klatkach (`krok 3`) |
| Test „końca świata” | `SZKIC=1 output/nvidia/render.py kontrola` | **69/69 OK**, **0 pustek** (0 px magenty) |
| Kontrola ruchu | `PROCESY=3 output/nvidia/kontrola_ruchu.py` | **0 błędów, 0 uwag** na 69/69 ujęciach (`pierwsza zmiana ≤ 0,5 s`, wyrównane ćwiartki) |
| Arkusze v3.2, pełne klatki i 22 markery reżysera | Wizualna kontrola pełnych klatek `1280×720` + weryfikacja WebGL `1527` wycinków (`659/659` PNG) | W `output/nvidia/na_zywo.py` `_HASH` zmieniony na `WeakKeyDictionary` z kontrolą proporcji i bezwarunkowym `_HASH.clear()` w `przeladuj()`, co wyeliminowało podmienianie/rozciąganie i odbijanie tekstur w Studio WebGL (`0` błędnych proporcji na `1527` wycinkach, `659/659` PNG na dysku); `uklad.py` (`POWIERZCHNIE` `v=17/15`) + `uklad_nv.py` (`K.na_blacie`, `K.blat_y`, `_dol_rek`) usunęły szpary nad blatami w 69 ujęciach i powiększyły obiekty stołowe (+20–35 %); wdrożone i sprawdzone na klatkach `1280×720` wszystkie 22 markery i 3 uwagi reżysera (m.in. 3-etapowa choreografia `tokio_ratunek` z rzutem czeku, drżeniem i upadkiem, wyrzut kart i łyk kawy w `dennys_tabliczka`, żywe lampy zielona/fioletowa poza napisem w `sc_nasdaq99`, ostre `licznik_prad` `kWh`, wyrównane do kabli `pad_saturn`, `odmowa_powod` z `lustro=True` bez odbitego `BUMPGATE $196M`, ostre tabliczki/tablice `blur=0`, `helm_piksel`) |
| Dźwięk (`a2` + `a3`) | `dzwiek_baza.py` + `efekty.py` | Wgrane do Studio (`444,0 s` oba); w scenach `POWAGA` zero gagów i komicznych akcentów |
| Studio i podgląd na żywo | `studio_film.py` + `kontrola_filmu.py nvidia --studio --podglad` | Projekt `prj_3e463b82f9a14a0e`, oś 69 ujęć (`444,0 s`), klatki v1 wysłane (rew. `777`), ciągłość `0/0/0`, podgląd WebGL `na_zywo.py` **69/69** (`wersja 1`, `0/1527` rozjazdów tekstur), `kontrola_filmu.py --studio --podglad` `[OK]` poza lektorem PC |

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
