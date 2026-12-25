# Kontrola ciągłości ujęć — Bras i Michelin

Zapis ciągłości: `docs/filmy/michelin/ujecia/dane.py` → `CIAGLOSC_UJEC`; kontrola: `output/michelin/kontrola_ciaglosci.py`.

Błędów: 0.

## 1. hak_gwiazdy — skok: otwarcie filmu

- wejście: Trzy gwiazdy już ciągną go za nitki w bok, a sos kipi
- wyjście: napięte nitki → te same nitki z bliska
- OK

## 2. hak_prosba — skok: napięte nitki → te same nitki z bliska

- wejście: Nóż już przecina pierwszą nitkę
- wyjście: koperta wyjeżdża w prawo → z lewej wjeżdża talerz
- OK

## 3. hak_talerze — skok: koperta wyjeżdża w prawo → z lewej wjeżdża talerz

- wejście: Talerze suną po nitkach nad stolikami, kamera płynie z nimi
- wyjście: gwar ucina się w pół tonu → cisza na łące
- OK

## 4. hak_wolny — skok: gwar ucina się w pół tonu → cisza na łące

- wejście: Kucharz już wychodzi z mgły na łąkę
- wyjście: wydech → brzęk gwiazdy
- OK

## 5. hak_powrot — skok: wydech → brzęk gwiazdy

- wejście: Pierwsza gwiazda jest już w powietrzu nad blatem
- wyjście: huk o blat → huk pierwszej żaluzji
- OK

## 6. hak_zaluzje — skok: huk o blat → huk pierwszej żaluzji

- wejście: Pierwsza żaluzja leci w dół
- wyjście: jasne okno → jasna szpara pod drzwiami
- OK

## 7. hak_pytanie — skok: jasne okno → jasna szpara pod drzwiami

- wejście: Klucz już się obraca w zamku
- wyjście: światło szpary → słońce nad wzgórzem
- OK

## 8. list_bras — skok: światło szpary → słońce nad wzgórzem

- wejście: Krowa już idzie do okna, huśtawka się buja
- wyjście: łuk drogi pod domem → ten sam łuk, biały, w 1900 r.
- OK

## 9. h1_droga — skok: łuk drogi pod domem → ten sam łuk, biały, w 1900 r.

- wejście: Bracia już pchają wózek pod górę
- wyjście: wózek znika w prawo → z lewej wyjeżdża auto
- OK

## 10. h1_auta — skok: wózek znika w prawo → z lewej wyjeżdża auto

- wejście: Auto pędzi w chmurze pyłu, bracia biegną za nim
- wyjście: kłąb dymu zakrywa kadr → kurz w snopie słońca
- OK

## 11. f_garaz — skok: kłąb dymu zakrywa kadr → kurz w snopie słońca

- wejście: Pająk dociąga ostatnią nitkę między szprychami
- wyjście: nitka pajęczyny → sznurek na mapie
- OK

## 12. f_dokad — skok: nitka pajęczyny → sznurek na mapie

- wejście: Édouard już wbija pinezkę tuż obok domu
- wyjście: stuk pinezki → stuk prasy
- OK

## 13. h1_ksiazki — skok: stuk pinezki → stuk prasy

- wejście: Prasa pracuje na pełnych obrotach
- wyjście: jedna książka spada na maskę → otwiera się
- OK

## 14. h1_srodek — skok: jedna książka spada na maskę → otwiera się

- wejście: Okładka już się unosi
- wyjście: papierowa droga wyjeżdża w prawo → jedzie nią auto
- OK

## 15. f_dom — skok: papierowa droga wyjeżdża w prawo → jedzie nią auto

- wejście: Auto pędzi prosto na drogowskaz HOME
- wyjście: koło auta → opona na mapie
- OK

## 16. h1_guma — skok: koło auta → opona na mapie

- wejście: Opona już toczy się po mapie i sypie okruszkami
- wyjście: błysk obrączki → błysk chłodni
- OK

## 17. f_ta_sama — skok: błysk obrączki → błysk chłodni

- wejście: Wielka okładka już napiera na framugę chłodni
- wyjście: trzask okładki → trzask rozkładanej serwety
- OK

## 18. f_jak — skok: trzask okładki → trzask rozkładanej serwety

- wejście: Bras już idzie z talerzem między krzesłami na stołach
- wyjście: noga stolika → krzywa noga stołu w warsztacie
- OK

## 19. h1_warsztat — skok: noga stolika → krzywa noga stołu w warsztacie

- wejście: Mechanik już wali młotkiem w blat
- wyjście: ciąg dalszy: André zostaje z książką w ręku
- OK

## 20. h1_szacunek — skok: książki pod nogą stołu → ta sama książka na stole

- wejście: André zostaje z książką w ręku
- wyjście: wyjście: krzyk pierwszego sprzedawcy wchodzi przed obrazem
- OK

## 21. h2_reklamy — skok: krzyk pierwszego sprzedawcy wchodzi przed obrazem

- wejście: Sprzedawcy już krzyczą z ramek jeden przez drugiego
- wyjście: ciąg dalszy: ten sam sprzedawca w kadrze
- OK

## 22. h2_cena — skok: ten sam sprzedawca na ścianie → ten sam sprzedawca na plakacie w biurze

- wejście: ten sam sprzedawca w kadrze
- wyjście: wyjście: cisza po krzyku → cicha lada
- OK

## 23. m_jeden — skok: cisza po krzyku → cicha lada

- wejście: Chuda książka już się rozgląda, komu się ukłonić
- wyjście: rękawiczka → rękawiczka z widelcem
- OK

## 24. h2_inspektor — skok: rękawiczka → rękawiczka z widelcem

- wejście: Zza rozłożonej gazety już pracuje widelec
- wyjście: ciąg dalszy: ta sama gazeta z daleka
- OK

## 25. m_sedzia — skok: gazeta z bliska → ta sama gazeta z daleka

- wejście: ta sama gazeta z daleka
- wyjście: wyjście: widelec na talerzu → pusty talerz w stożku światła
- OK

## 26. list_wizyty — skok: widelec na talerzu → pusty talerz w stożku światła

- wejście: Stożek światła już stoi, gość w kapeluszu kroi mięso
- wyjście: ciemność → ranek na rynku
- OK

## 27. h2_gwiazdka — skok: ciemność → ranek na rynku

- wejście: Pierwsza mała gwiazda już spada na szyld
- wyjście: gwiazda z nieba → gwiazda na nici
- OK

## 28. m_droga — skok: gwiazda z nieba → gwiazda na nici

- wejście: Pierwsza gwiazda już ciągnie czerwoną nić przez mapę
- wyjście: napięta nić → prosta droga
- OK

## 29. pay_jedna — skok: napięta nić → prosta droga

- wejście: Auto jedzie, drogowskaz już spada z góry
- wyjście: ciąg dalszy: auto rusza dalej
- OK

## 30. pay_dwie — skok: auto mija drogowskaz → to samo auto jedzie dalej

- wejście: auto rusza dalej
- wyjście: wyjście: ciąg: zakręt prostuje się w dal
- OK

## 31. pay_trzy — skok: auto w zakręcie → to samo auto na prostej

- wejście: zakręt prostuje się w dal
- wyjście: wyjście: okruszek gumy na drodze → kółko na mapie
- OK

## 32. m_guma — skok: okruszek gumy na drodze → kółko na mapie

- wejście: Czarne kółko już sunie po mapie
- wyjście: kurtyna w 0,3 s → mgła na płaskowyżu
- OK

## 33. p_ktos — skok: kurtyna w 0,3 s → mgła na płaskowyżu

- wejście: Ostatnie auto już dojeżdża do kolejki; nad każdym autem buja się na nitce pusty żołądek
- wyjście: żółte okno kuchni → słońce w tej samej kuchni, 1999
- OK

## 34. list_ojciec — skok: żółte okno kuchni → słońce w tej samej kuchni, 1999

- wejście: Ojciec już zdejmuje z haka ciężki pęk gwiazd; zawieszka 1999
- wyjście: zioła na ścianie → listek w pęsecie
- OK

## 35. list_salatka — skok: zioła na ścianie → listek w pęsecie

- wejście: Pęseta Brasa już niesie listek nad talerz
- wyjście: talerz na blacie → ten sam talerz na dłoni kelnera
- OK

## 36. list_talerz — skok: talerz na blacie → ten sam talerz na dłoni kelnera

- wejście: Kelner już stawia krok na linie nad salą, z jednym talerzem na wyciągniętej dłoni
- wyjście: ciąg dalszy: ta sama sala, na dole zapala się reflektor
- OK

## 37. str_winni — skok: lina nad salą → ta sama lina, pod nią reflektor

- wejście: ta sama sala, na dole zapala się reflektor
- wyjście: wyjście: krąg reflektora → okrągłe okienko w drzwiach
- OK

## 38. str_para — skok: krąg reflektora → okrągłe okienko w drzwiach

- wejście: W okrągłym okienku samotny gość już wącha widelec
- wyjście: okrągła rama okienka → okrągły magnes na lodówce
- OK

## 39. list_post — skok: okrągła rama okienka → okrągły magnes na lodówce

- wejście: Bras już szarpie stronę z grubej książki
- wyjście: strona na lodówce → nitka spadająca z szyi
- OK

## 40. list_wolny — skok: strona na lodówce → nitka spadająca z szyi

- wejście: Bras już ściąga przez głowę ciężką nitkę
- wyjście: jasna szyba → jasne okienko urzędu
- OK

## 41. list_klienci — skok: jasna szyba → jasne okienko urzędu

- wejście: Urzędnik już wychyla się z okienka i kręci głową nad stroną Brasa
- wyjście: machające rękawiczki → płatki śniegu
- OK

## 42. czek_zima — skok: machające rękawiczki → płatki śniegu

- wejście: Listonosz już brnie pod górę w pierwszych płatkach
- wyjście: skrzynka na listy → stół urzędnika
- OK

## 43. wol_tak — skok: skrzynka na listy → stół urzędnika

- wejście: Nożyczki urzędnika już tną wielką stronę; zawieszka JANUARY 2018
- wyjście: biała dziura w kartce → białe pole
- OK

## 44. wol_nikt — skok: biała dziura w kartce → białe pole

- wejście: Bras już idzie przez białe pole i zostawia jeden rząd śladów
- wyjście: biel śniegu → biel letniej firanki
- OK

## 45. wol_rok — skok: biel śniegu → biel letniej firanki

- wejście: Bras już miesza sos przy otwartym oknie
- wyjście: jasna kuchnia → jedna lampa w archiwum
- OK

## 46. wol_cykl — skok: jasna kuchnia → jedna lampa w archiwum

- wejście: Pod bujającą się lampą kamera już odjeżdża od rzędu grubych roczników
- wyjście: ciemność → jasny korytarz
- OK

## 47. pow_dyrektor — skok: ciemność → jasny korytarz

- wejście: Majster już odkręca z drzwi tabliczkę DIRECTOR; zawieszka SEPTEMBER 2018
- wyjście: stuk tabliczki → stuk gwiazd o blat
- OK

## 48. pow_dwie — skok: stuk tabliczki → stuk gwiazd o blat

- wejście: Dwie gwiazdy już lecą z sufitu; zawieszka JANUARY 2019
- wyjście: krople sosu na stronie → kartki kalendarza
- OK

## 49. b_pozwolenie — skok: krople sosu na stronie → kartki kalendarza

- wejście: Kartki już odrywają się z kalendarza i spadają jedna po drugiej
- wyjście: kartka na podłodze → zimne światło na podłodze sieni
- OK

## 50. pow_laska — skok: kartka na podłodze → zimne światło na podłodze sieni

- wejście: Klucz w zamku już obraca się sam, od zewnątrz
- wyjście: świt w świetliku → świt za wielką szybą
- OK

## 51. pow_watpliwosci — skok: świt w świetliku → świt za wielką szybą

- wejście: Za szybą pada śnieg, kamera już dojeżdża do Brasa
- wyjście: szara szyba → czerń kuchni
- OK

## 52. pow_presja — skok: szara szyba → czerń kuchni

- wejście: Spod zaworu szybkowaru już wymyka się pierwsza nitka pary
- wyjście: para → mróz nad rzeką
- OK

## 53. pow_alzacja — skok: para → mróz nad rzeką

- wejście: Rodzina już stoi przed gospodą pod szyldem z trzema gwiazdami
- wyjście: czapka w dłoni → kapelusz na wieszaku
- OK

## 54. z_komu — skok: czapka w dłoni → kapelusz na wieszaku

- wejście: Bras z kopertą już idzie prosto na płaszcz w kapeluszu
- wyjście: kapelusz na wieszaku → kapelusz idący wzdłuż żywopłotu
- OK

## 55. str_sasiedzi — skok: kapelusz na wieszaku → kapelusz idący wzdłuż żywopłotu

- wejście: Mężczyzna w kapeluszu już idzie z teczką wzdłuż żywopłotu
- wyjście: tabliczka sąsiadki → wizytówka na talerzu
- OK

## 56. str_wizytowka — skok: tabliczka sąsiadki → wizytówka na talerzu

- wejście: Wizytówka już zjeżdża po obrusie na pusty talerz
- wyjście: ciąg dalszy: ten sam talerz, świeca gaśnie
- OK

## 57. str_duchy — ciąg

- wejście: ten sam talerz, świeca gaśnie
- wyjście: wyjście: pusty stolik → sala pełna gości
- OK

## 58. z_kto_placi — skok: pusty stolik → sala pełna gości

- wejście: Bras już idzie z rachunkiem do pierwszego stolika
- wyjście: rachunek w dłoni Brasa → rachunek długi jak dywan
- OK

## 59. kasa_rachunek — skok: rachunek w dłoni Brasa → rachunek długi jak dywan

- wejście: Rachunek długi jak dywan już wjeżdża przez drzwi do pokoju księgowego
- wyjście: ciąg dalszy: księgowy zawinięty w rachunek patrzy na wykres
- OK

## 60. kasa_strata — skok: księgowy zawinięty w rachunek → ten sam księgowy pod wykresem

- wejście: księgowy zawinięty w rachunek patrzy na wykres
- wyjście: wyjście: kurz z dziury → kurz w gablocie
- OK

## 61. kasa_relikt — skok: kurz z dziury → kurz w gablocie

- wejście: Konsultanci już opuszczają szklany klosz na książkę
- wyjście: szkło gabloty → szyba nad maszyną drukarską
- OK

## 62. kasa_zostaje — skok: szkło gabloty → szyba nad maszyną drukarską

- wejście: Dłoń kierownika już wisi nad dźwignią STOP
- wyjście: książka na taśmie → książka w futrze na sankach
- OK

## 63. kasa_po_co — skok: książka na taśmie → książka w futrze na sankach

- wejście: Książka w futrze i cylindrze już pozuje na sankach, błyska flesz
- wyjście: rękawiczka z rachunkiem → ręce z wielkim czekiem
- OK

## 64. mia_placa — skok: rękawiczka z rachunkiem → ręce z wielkim czekiem

- wejście: Orkiestra już gra, burmistrz idzie z czekiem wielkim jak drzwi
- wyjście: czek na tacy → koperty na mapie
- OK

## 65. t_trzynascie — skok: czek na tacy → koperty na mapie

- wejście: Pierwsze chorągiewki już wbijają się w mapę
- wyjście: chorągiewka na mapie → szyld nad bulwarem
- OK

## 66. t_teksas — skok: chorągiewka na mapie → szyld nad bulwarem

- wejście: Pięciu burmistrzów w kapeluszach już idzie do jednego parkometru
- wyjście: wydrukowane menu → pudełko z prezentem
- OK

## 67. t_kupuja — skok: wydrukowane menu → pudełko z prezentem

- wejście: Burmistrz już zdejmuje wieko z wielkiego pudełka
- wyjście: ruszająca wycieczka → ruszający korek
- OK

## 68. t_1900 — skok: ruszająca wycieczka → ruszający korek

- wejście: Burmistrz już pcha ten sam wózek z książkami wzdłuż korka
- wyjście: kolejka aut → kolejka do okienka
- OK

## 69. mia_uslugi — skok: kolejka aut → kolejka do okienka

- wejście: Bras już stoi pierwszy w kolejce do okienka CUSTOMERS
- wyjście: strażnik ustawia Brasa → kartograf ustawia go na mapie
- OK

## 70. t_towar — skok: strażnik ustawia Brasa → kartograf ustawia go na mapie

- wejście: Kartograf już niesie małego Brasa za fartuch nad mapę
- wyjście: główka pinezki → szpara urny
- OK

## 71. mia_glos — skok: główka pinezki → szpara urny

- wejście: Wielki czek już wsuwa się w szparę urny
- wyjście: kurtyna → wycieczka po gabinecie dyrektora
- OK

## 72. pay_nalezy — skok: kurtyna → wycieczka po gabinecie dyrektora

- wejście: Dyrektor już bierze z biurka kopertę z adresem TIRE COMPANY
- wyjście: ciąg dalszy: dyrektor odwraca się do ściany zdjęć
- OK

## 73. pay_sprzedawca — skok: krzywa ramka za dyrektorem → ta sama ramka z bliska

- wejście: dyrektor odwraca się do ściany zdjęć
- wyjście: wyjście: ramka prostuje się → tabliczka zjeżdża na nitce
- OK

## 74. kl_licznik — skok: ramka prostuje się → tabliczka zjeżdża na nitce

- wejście: Bras już zamiata śnieg pod wielką tabliczką na nitce
- wyjście: miotła → chochla
- OK

## 75. kl_gotuje — skok: miotła → chochla

- wejście: Bras już miesza obiema rękami w parze, bez nitek
- wyjście: talerz do kamery → talerz na łupku
- OK

## 76. kl_spokoj — skok: talerz do kamery → talerz na łupku

- wejście: Pęseta Brasa już niesie ostatni kwiatek
- wyjście: listek nad koszem → zbocze góry na mapie
- OK

## 77. mia_gora — skok: listek nad koszem → zbocze góry na mapie

- wejście: Z wielkiej mapy już wypiętrza się góra z domem na szczycie
- wyjście: dom na papierowej górze → dom na płaskowyżu
- OK

## 78. pay_plateau — skok: dom na papierowej górze → dom na płaskowyżu

- wejście: Drzwi auta już się otwierają, turysta wysiada przed domem
- wyjście: ślad opon → promień latarki
- OK

## 79. pay_linijki — skok: ślad opon → promień latarki

- wejście: Promień latarki już sunie po starej stronie
- wyjście: litery na kołach → drogowskaz
- OK

## 80. pay_wskazowki — skok: litery na kołach → drogowskaz

- wejście: Bras już zdejmuje z szyi drogowskaz z trzema gwiazdami, noszony jak medal
- wyjście: strzałka → reflektor na scenie
- OK

## 81. pay_swiatla — skok: strzałka → reflektor na scenie

- wejście: Kamera już odjeżdża od drogowskazu na ciemną scenę teatru
- wyjście: gasną reflektory → jeden na kurtynie
- OK

## 82. pay_reklama — skok: gasną reflektory → jeden na kurtynie

- wejście: Na środek pustej sceny już zjeżdża jedna papierowa gwiazda
- wyjście: krąg światła na kurtynie → reflektory auta w nocy
- OK

## 83. koda_auto — skok: krąg światła na kurtynie → reflektory auta w nocy

- wejście: ruch od pierwszej klatki
- wyjście: gasną światła auta → półmrok sceny
- OK

## 84. uklon_opon — skok: gasną światła auta → półmrok sceny

- wejście: ruch od pierwszej klatki
- wyjście: koniec filmu
- OK
