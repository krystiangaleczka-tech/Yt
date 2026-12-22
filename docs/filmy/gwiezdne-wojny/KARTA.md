# Karta filmu: jak powstała idea „Gwiezdnych wojen”

Paper Theatre · lektor EN · 16:9 · cel 7:30–8:30 · gałąź `claude/gifted-mendel-40xcpc` · Studio: projekt „Star Wars: Where the Idea
Came From” (tytuł roboczy; zakłada go `python3 docs/filmy/gwiezdne-wojny/studio_projekt.py`, w chmurze i na komputerze reżysera) ·
silnik: teatr papierowy z podglądem na żywo, wzór `output/pracownia`

## Etapy

- [x] 1. Pomysł i badanie, oryginalność (1a) — decyzja reżysera (22.12.2026): „Robimy film paper theatre jak powstała idea gwiezdnych
  wojen i np. Porusz też m.in. wątek dlaczego wyszły 4-5-6, a potem 1-2-3”, potem „Odpal docos i lecisz”
- [ ] 2. Szkice A/B/C — gotowe, **czekają na wybór reżysera** (polecam B)
- [ ] 3–4. Pierwsze 3 minuty i plan scenografii (wstępnie niżej, dla szkicu B)
- [ ] 5. Rozpiska, księga, ciągłość, rysunek po aktach
- [ ] 6. Lektor i dźwięk
- [ ] 7. Kontrole
- [ ] 8. Tury markerów, render (reżyser), zestaw publikacji
- [ ] 9. Prognoza w ciemno
- [ ] 10. Wyniki

## 1. Pomysł i badanie

Odpowiedź na pytanie reżysera w jednym zdaniu: 4-5-6 wyszły przed 1-2-3, bo **1-2-3 jeszcze nie istniały**. Numery przyszły później,
a potem przez 16 lat brakowało czasu i techniki, żeby je zrobić.

Co badanie zmieniło w tym, co „każdy wie” (pełna lista ze źródłami: [FAKTY.md](FAKTY.md)):

| Popularna wersja | Co mówią źródła | Co z tym robimy |
|---|---|---|
| Lucas od początku miał dziewięć części i zaczął od czwartej | Szkic z 1975 r. ma tytuł „Episode One” i zapowiada „Episode II”. Jest też niedatowany konspekt, w którym ten sam film to „Episode Six” | główny dowód szkicu B; konspekt pada w filmie wprost (`b_szesc`) |
| W 1977 r. film nazywał się „Episode IV” | Nie miał numeru; napis dodano w kwietniu 1981 r. | hak szkicu B |
| Numer IV wziął się z wielkiego planu | Producent Gary Kurtz: bawili się pomysłem „Episode III, IV, or V”, bo do seriali o Flashu Gordonie wchodziło się w połowie. Fox się nie zgodził | podejrzany nr 2 |
| Scenariusz był za długi, więc Lucas pociął go na części | Tak mówi Lucas. Kurtz: „That's not true”. Szkice to trzy różne historie | lektor podaje obie strony i mówi, kto tak twierdzi |
| Vader od początku był ojcem | W szkicu Leigh Brackett (luty 1978) ojciec jest duchem, a Vader kimś innym. Ojcem zostaje w szkicu z kwietnia 1978 r.; potwierdza to pracownik Lucasfilmu | główny zwrot filmu |
| (nowe) Kiedy pojawiły się puste miejsca I, II, III | W 1978 r. dalszy ciąg przeskoczył na stronach tytułowych z „Episode II” na „Episode V” | najmocniejszy dowód filmu (`b_dwojka`, `numer_piec`) |
| (nowe) Dlaczego 16 lat przerwy | Lucas: dzieci i technika („I had cities, but I couldn't build models that big”) | akt 5 szkicu B |
| (nowe) Mace Windu z 1999 r. | „Mace Windy” to nazwisko z dwóch odręcznych stron z 1973 r. | klamra |

**Popyt: niesprawdzony liczbami.** vidIQ ma 0 kredytów (odnowienie 23.12.2026), a TubeAlfred wymaga logowania. Wiem tylko tyle:

- O samym numerze są już filmy, np. [Why Did George Lucas Start with Episode 4? (He Didn't)](https://www.youtube.com/watch?v=ZXOXY-TyvEo)
  i [Why George Lucas Really Began Star Wars With Episode 4](https://www.youtube.com/watch?v=BL_i7OitCow). Ich wyświetleń nie znam. Wniosek:
  nie bierzemy tytułu „Why Star Wars starts at four”, a wygrywamy dowodami i formą.
- **Okazja z datą:** 19.02.2027 wraca do kin odnowiona wersja z 1977 r.
  ([StarWars.com](https://www.starwars.com/news/star-wars-50th-anniversary-theatrical-release)), a w maju mija 50 lat od premiery. Film warto wydać
  przed 19 lutego. Przy późniejszej publikacji trzeba zmienić kwestię `luty_2027`.
- Do zrobienia po odnowieniu kredytów: jedno wyszukiwanie filmów, które wybiły się ponad normę kanału.

| Kąt | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu | Scena akcji na start |
|---|---|---|---|---|---|
| **B · Star Wars Was Episode One. Then It Wasn't.** | Jak jeden film przeszedł od „One” przez nic do „Four”? | cyfra i archiwistka, która ją goni | winny jest ojciec: przeszłość złoczyńcy potrzebowała miejsca z przodu | że początek powstał na końcu | na widownię spada ogromna papierowa IV |
| A · Everyone Said No to Star Wars | Każda odmowa zmieniła ten film | George Lucas | gdy nikt już nie odmawia, robi się trudniej | skąd różnica między 4-5-6 a 1-2-3 | bramy wytwórni zatrzaskują się falą |
| C · Star Wars Is Made of Junk | Proces o kradzież całej galaktyki | rzeczy: lampa, złom, psia obroża, numer | winny pożyczek, ale nikt nie umie wyjąć swojego kawałka | z czego to naprawdę zrobiono | na stół dowodowy spada lampa błyskowa |

- **Idea filmu**, w każdym szkicu inna i zawsze pierwsze zdanie prologu:
  - B: *Początek wielkiej historii to ostatnia rzecz, jaką znajduje jej autor.* „The beginning of a great story is the last thing its author finds.”
  - A: *Nowego świata nie rodzi natchnienie, tylko odmowa.*
  - C: *Nic nowego nie powstaje z niczego, powstaje ze skrawków, których nikt nie pomyślał połączyć.*
- Z ideą B da się nie zgodzić: Lucas mówi, że początek miał od dawna. Film podaje jego wersję, jego notatki i konspekt z „Episode Six”.
- Próby idei (B): `b_dwa` (numery idą zwyczajnie do przodu), `uczciwie` (są jednak notatki o przeszłości), `brackett_smierc` (dalszy ciąg może nie
  powstać), `czekanie` (Lucas odkłada początek na 16 lat). Dowód: `b_koniec`.

## 1a. Oryginalność

| Film | Kąt jednym zdaniem | Wiodący silnik humoru | Środek dramaturgii | Typ tytułu | Kompozycja miniatury |
|---|---|---|---|---|---|
| Who Fought Russia? (28.11) | popkultura kontra historia | legenda kontra rzeczywistość | tajemnica „kto?” | pytanie | postać po lewej, scena po prawej |
| Before Santa, a Goat Knocked on Your Door (2–4.12) | tradycja kontra prawda | legenda i gagi fizyczne | geneza, przemiana | zdanie z akcji | rekwizyt i duża postać |
| Warren Buffett (7–8.12) | paradoks bohatera | jedna cecha: oszczędność | paradoks | kontrast liczby | mały dom wśród wieżowców |
| NVIDIA | ironia kosztownych błędów | przesada skali i teatr świadomy siebie | ironia losu i zegar | „How…” | dwa obrazy obok siebie |
| Nintendo (poprzedni) | człowiek z zaplecza kontra plan z góry | lektor mówi poważnie, obraz mu przeczy | plan kontra przypadek | „The … Who …” | jeden przedmiot przez cały kadr |
| **ten film, szkic B** | **to, co znasz, kontra papiery** | **ożywiony przedmiot: cyfra, która ucieka, chowa się i pakuje walizkę** | **śledztwo: trzej podejrzani odhaczani po kolei** | **dwa krótkie zdania, drugie przeczy pierwszemu** | **strona tytułowa z wyrwaną cyfrą** |

- Test pięciu filmów: zaliczony dla B. Kąt „to, co znasz, kontra prawda” wraca po trzech innych filmach (Buffett, NVIDIA, Nintendo), a zasada każe
  czekać dwa. Najbliżej jest „Who Fought Russia?”, bo to też tajemnica; różni je przedmiot śledztwa (numer, a nie osoba).
- W A sprawdź ryzyko podobieństwa do NVIDII (człowiek, któremu się nie udaje, aż się udaje). W C, do teatru świadomego siebie z NVIDII.
- Punkt widzenia (B): archiwistka z lupą, postać wymyślona, bez imienia i bez kwestii. Stanowisko lektora: Lucas nie oszukał widzów, tylko
  opowiada swoją historię tak, jak ułożyła się na końcu.
- Jedna oś (B): „So how does one movie go from One, to nothing, to Four?” · na ścianie z korkiem widać, którego podejrzanego już wypuszczono
  · klamra: teczka ze złotym tłoczeniem z 0:23 zamyka film.
- Granica tonu, bez żartów i bez akcentów muzycznych: `szpital`, `brackett_smierc`, `lucas_sam`, w A także `a_przysiega`.
- Palety: pomarańcz i turkus kina 1977, zielona lampa i mahoń archiwum, musztarda gabinetu Foxa, ochra Tunezji, złoto Kalifornii. Bez hanafudowego
  cynobru i warsztatowego bursztynu z Nintendo.
- **W kadrze nie ma postaci, statków, logo ani kroju tytułowego z filmu** (moja propozycja, tak jak przy Nintendo). Bohatera gra pusty manekin krawiecki,
  modele widać od spodu, ekran kina świeci na twarze, litery na kartkach są zatarte. Nazwy mówi tylko lektor.

## 2. Fakty

Wszystkie twierdzenia lektora, źródła i status: [FAKTY.md](FAKTY.md) (59 faktów, 50 źródeł, 14 przeczytanych wprost). Skrypt `fakty.py` sprawdza, czy
każda kwestia ma fakt albo jest oznaczona jako komentarz.

- Rodzaje źródeł: książka o filmie (Chris Taylor, fragment w Salonie), relacje ludzi (Lucas i Kurtz), archiwum scenariuszy (Uniwersytet
  Illinois), skany stron tytułowych, magazyny i prasa. Wikipedia tylko jako mapa.
- Fakty spoza streszczeń: w haku teczka ze złotym tłoczeniem i „Episode One”, w puencie Mace Windy z dwóch odręcznych stron.
- **Do potwierdzenia przed nagraniem:**
  - `lucas_znika`: maszynopis pomijał ojca. Znam to z Wikipedii za książką J. W. Rinzlera „The Making of The Empire Strikes Back”, s. 38–59.
  - `burza97`: że Lucas uznał burzę za dobry znak, pisze jedno słabsze źródło.
  - `a_kina` (tylko A): wiązanie filmu z „The Other Side of Midnight”.
- **Sporne, zawsze z podaniem, kto tak mówi:** wersja Lucasa o pociętym scenariuszu, sprzeciw Kurtza, ostra reakcja De Palmy (sam De Palma jej zaprzecza).
- Wniosek, a nie fakt: że to przeszłość ojca wymusiła numery I–III. Tak pisze badacz Michael Kaminski, a daty się zgadzają, ale Lucas tego nie
  powiedział. W filmie wynika to z kolejności dowodów.
- Wypadło po sprawdzeniu: odmowa Disneya, „burza pół wieku” w Norwegii, dokładna liczba gotowych efektów, brzmienie fałszywej kwestii na planie.
- Inscenizacja wymyślona przez nas: archiwistka i jej lupa, cyfry jako postacie, chmura z walizką, tort z teczek, kosmos na obrusie, taczka
  z maszynopisem, dłoń na pustym koszu w gabinecie Foxa. Żadna postać nie dostaje zmyślonego cytatu.

## 3. Szkice i opakowanie

- Szkice: [porównanie](szkice/SZKICE.md) · **[B](szkice/b/SCENARIUSZ.md)** (7:57) · [A](szkice/a/SCENARIUSZ.md) (7:37) · [C](szkice/c/SCENARIUSZ.md) (7:46)
- Wybór reżysera: […]
- Opakowanie, trzy pary do Test & Compare (dla szkicu B):

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| 1 | Star Wars Was Episode One. Then It Wasn't. | stara strona tytułowa pod zieloną lampą, w miejscu cyfry wyrwana dziura, obok uciekająca papierowa I | teczka z 0:23 |
| 2 | The Script That Ruins the Star Wars Origin Story | dłoń w białej rękawiczce wyciąga z szuflady teczkę ze złotym tłoczeniem | dowód, który przeczy znanej wersji |
| 3 | Star Wars Had No Beginning. So Lucas Made One Last. | trzy puste ramki na czerwonym sznurku, w czwartej świeci IV | gdzie są One, Two i Three |

## 4. Pierwsze 3 minuty (szkic B)

| Czas | Co się dzieje na scenie | Konflikt? | Kwestia EN |
|---|---|---|---|
| 0:00–0:06 | zapowiedź: 5 skrótów, na pierwszej klatce papierowa I urywa się z nitki | tak (obraz) | idea filmu |
| 0:06–0:23 | film bez numeru, potem na widownię spada IV; nikt nie wie, gdzie są trzy pierwsze | tak | But four years later the same movie returns, and now it's Episode Four. |
| 0:23–0:50 | teczka ze złotym tłoczeniem, „Episode One”, pytanie, trzej podejrzani, tytuł | tak | So how does one movie go from One, to nothing, to Four? |
| 0:50–2:01 | zatrzaśnięte drzwi, własny świat na obrusie, dwie strony o Mace Windym, Kurosawa, bramy wytwórni, Fox | tak | But the people who owned the rights sent him away with nothing. |
| 2:01–3:08 | podejrzany nr 1: tort z teczek nie składa się w całość; za długi scenariusz wychodzi na wolność | tak | Suspect one: Lucas says he wrote one enormous script, cut it up, and filmed the middle. |

## 5. Scenografia

Powtarzające się miejsca i ich podejścia (pełna lista z paletami: `MIEJSCA` w `szkice/pula.py`):

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| Kino | ulica z kolejką, 1977 | ciemna sala, 1980 i 1981 | hol i namioty, 1998–1999 |
| Archiwum | stół z teczkami | ściana z korkiem | regały i drabina |
| Drzwi | biuro właściciela praw | aleja wytwórni | gabinet Foxa |
| Pokój do pisania | zima 1973 | deszcz, 1978 | jesień 1994 |
| Burze | Tunezja 1976 | Norwegia 1979 (tylko A) | Tunezja 1997 |

- Szkic B: co najmniej 11 dekoracji na każde 2 minuty (minimum to 4) · plenery 17 %.

## 6–8. Produkcja, kontrole, publikacja

- […] po wyborze szkicu

## 9. Prognoza w ciemno

- […] przed publikacją

## 10. Wyniki

- […]
