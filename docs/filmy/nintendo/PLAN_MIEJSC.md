# Plan miejsc: The Repairman Who Saved Nintendo

**Tła do narysowania od zera: 26**, w tym pełnych 24 i ciasnych kadrów bez ścian 2. Plenery: 9. Tła użyte tylko w jednym ujęciu: 8, razem 42 s (9% filmu): usa56, postoj, podjazd, ryz, koldra, stacja, droga, muzeum_fasada.

Jedno ID to jedno narysowane tło. Warianty zmieniają tylko światło, paletę i to, co stoi luzem albo wisi na nitkach. W żadnym miejscu nie ma logo ani postaci z gier.

Plik tworzy `ujecia/buduj.py`, poprawki wpisuj w `ujecia/miejsca.py`.

## Tła

| Tło (ID) | Ściany · podłoga · stałe meble | Warianty | Ujęć | Czas |
|---|---|---|---|---|
| **magazyn** | blacha falista, brama · goły beton · rzędy automatów tyłem, dźwignia światła, skrzynie | 1 | 8 | 45 s |
| **ulica_usa** (plener) | jedna pierzeja z cegły · mokry chodnik · latarnia, hydrant, jedne drzwi z miejscem na szyld | 1 | 3 | 17 s |
| **pracownia81** | okno na dachy, schody w głębi · jasne deski · deska kreślarska, kosz, stolik z pulpitem automatu | 1 | 5 | 28 s |
| **korytarz** | boazeria, kinkiety · długi dywan · drzwi PRESIDENT, krzesła pod ścianą | 1 | 6 | 33 s |
| **hala_kart** | okna fabryczne · olejony beton · prasy, taśma, kadź z klejem, stołek | 1 | 6 | 35 s |
| **gabinet** | boazeria, okno, drzwi z szybą · parkiet · biurko, fotel, tablica PLANS, regał z trzema wgłębieniami | 3 | 11 | 62 s |
| **ksiega_z_gory** (ciasny kadr) | bez ścian: blat biurka z góry, sukno, kałamarz | 1 | 3 | 16 s |
| **usa56** (plener) | ceglana fasada z szyldem · trawnik · maszt, drzwi do kolan | 1 | 1 | 6 s |
| **postoj** (plener) | drewniane domy · asfalt · słupek postoju | 1 | 1 | 5 s |
| **sklep_toys** (plener) | fasada sklepu z witryną i daszkiem · bruk · licznik na daszku | 1 | 2 | 11 s |
| **podjazd** (plener) | fasada biura, zieleń · żwir · limuzyna z zewnątrz | 1 | 1 | 5 s |
| **limuzyna** | szyby z uciekającym miastem · dywanik · kanapa, kierownica, lusterko | 1 | 2 | 9 s |
| **ryz** | białe kafle · kratka · palnik, stół komisji | 1 | 1 | 5 s |
| **warsztat** | ściana z hakami na narzędzia · deski · stół, imadło, lampa | 2 | 4 | 25 s |
| **konstruktor** | schematy, zielone płytki · linoleum · stół z szufladą OLD PARTS, półka | 1 | 6 | 30 s |
| **koldra** (ciasny kadr) | bez ścian: ciemność, kołdra i fotel ojca w kręgu lampki | 1 | 1 | 4 s |
| **strzelnica** | panele · tor kręgielni · lada, kasa | 1 | 2 | 11 s |
| **stacja** (plener) | wzgórza za stacją · asfalt · dystrybutor, kolejka aut | 1 | 1 | 6 s |
| **pociag** | okna z uciekającym widokiem · linoleum · ławki, uchwyty | 1 | 3 | 19 s |
| **spotkanie** | zasłony · dywan · długi stół z krzesłami | 2 | 2 | 13 s |
| **statek** (plener) | niebo na nitkach · pokład · skrzynie, dziób, fale z listew | 1 | 3 | 17 s |
| **salon** | ciemna boazeria do pasa · dywan · rząd automatów tyłem, lada | 2 | 3 | 20 s |
| **targi** | czarne zasłony · wykładzina · dwa stojaki wystawowe, barierka | 2 | 2 | 10 s |
| **droga** (plener) | drzewa we mgle · asfalt · nic | 1 | 1 | 6 s |
| **muzeum_fasada** (plener) | biała fasada, brama, żywopłot · bruk · wyblakły szyld PLAYING CARDS | 1 | 1 | 5 s |
| **muzeum** | jasne drewno · posadzka · długa lada z torami na piłki | 1 | 2 | 11 s |

## Miejsca i ich warianty

| Tło (ID) | Co widać | Paleta | Co zmienia wariant | Rekwizyt-bohater | Ujęcia | Czas |
|---|---|---|---|---|---|---|
| zapowiedz | cztery skróty z gotowych ujęć | czerń i jeden kolor na skrót | — | — | `zap_3`, `zap_1`, `zap_2`, `zap_5` | 6 s |
| magazyn | Ameryka, 1981: ciemny magazyn, rzędy automatów po horyzont | granat i zimna stal; od usa_budzi wszystkie kolory naraz | światło, od usa_srubki tablica DONE i lampy robocze | dźwignia światła i rzędy automatów tyłem do nas | `b_magazyn`, `usa_telefon`, `d_magazyn`, `usa_srubki`, `d_licznik`, `usa_mario`, `usa_budzi`, `usa_bilans` | 45 s |
| ulica_usa | Ameryka, nocna ulica: pod magazynem, pod salonem gier i przed kinem | asfalt po deszczu, bursztyn latarni, róż neonu | szyld nad drzwiami i kolor neonu, czerwony dywan przed kinem | szyld AMERICAN BRANCH (krzywy w prologu, prosty w usa_kolejka) | `b_rodzina`, `usa_kolejka`, `sl_slawa` | 17 s |
| pracownia81 | Kioto, 1981: pracownia grafika, poranek i późny wieczór | biel papieru, zieleń roślin, czerwień ołówka | pora dnia, ilość kartek; art_guzik to zbliżenie na stolik z pulpitem | kosz pękający od odrzuconych kartek | `art_malarz`, `d_wybor`, `art_szkice`, `art_goryl`, `art_guzik` | 28 s |
| korytarz | przedpokój prezesa: 1981 od tyłu, 1965 rano, 1980 z kolejką, 1981 z twarzą, 1996 w zimnym świetle | ciemny orzech i bursztyn; 1965 jasny krem, 1996 szaroniebieski | światło, wielkość drzwi, kropki oliwy na dywanie | drzwi PRESIDENT, które zmieniają wielkość | `d_niesie`, `d_pytanie`, `reka_drzwi`, `d_zaufanie`, `d_drzwi`, `yo_odejscie` | 33 s |
| hala_kart | Kioto, 1965: hala maszyn do kart | stalowa zieleń, czerwień rewersów kart | — | maszyna wyrzucająca karty jak taśma | `d_start`, `d_klej`, `reka_dyplom`, `reka_chwyt`, `reka_wezwanie`, `reka_awans` | 35 s |
| gabinet | gabinet prezesa, dzień, lata 60. | mahoń, złoto, granat garnituru | dzień za oknem | regał na trzy ratunki | `reka_rozkaz`, `d_regal`, `reka_koniec` | 17 s |
| gabinet | gabinet prezesa, noc | atrament i jedna żółta plama światła | noc albo śnieg za oknem, jedna lampa, stos talii na biurku | lampa prezesa | `plan_upadek`, `reka_zaklad`, `dlug_lata` | 17 s |
| gabinet | gabinet prezesa, 1980–1981 | miód drewna, krem, zieleń lampek | jaśniejsze światło, zapalone lampki; po d_trzeci bez tablicy PLANS | trzy lampki nad regałem | `d_natychmiast`, `auto_dwa`, `art_rym`, `art_popeye`, `d_trzeci` | 28 s |
| ksiega_z_gory | blat prezesa z księgą długów, z góry | zieleń sukna, czerwony atrament | strona księgi i ilość atramentu | księga długów i pęknięcie blatu | `gang_bankrut`, `dlug_suma`, `auto_splata` | 16 s |
| usa56 | USA, 1956: największa fabryka kart świata | czerwona cegła, ostre słońce, błękit bez chmur | — | szyld WORLD'S BIGGEST | `d_mala` | 6 s |
| postoj | Kioto, lata 60.: postój taksówek w dzień | pomarańcz i turkus karoserii | — | taksówki w szyku baletowym | `plan_taxi` | 5 s |
| sklep_toys | sklep TOYS: grudniowy śnieg 1966 i lato 1980 | śnieg i złoto witryny; latem biel słońca i czerwień parasoli | śnieg albo upał, towar w witrynie | licznik na daszku | `reka_milion`, `d_miliony` | 11 s |
| podjazd | podjazd przed firmą, słońce | czerń lakieru, świeża zieleń, błękit | — | czapka szofera na masce | `auto_grypa` | 5 s |
| limuzyna | wnętrze limuzyny w ruchu | czerwona skóra, chrom | — | lusterko z oczami Yokoia | `auto_yokoi`, `auto_pasazer` | 9 s |
| ryz | biała fabryka ryżu | biel kafli, para, czerwone kontrolki | — | garnek INSTANT RICE | `plan_ryz` | 5 s |
| warsztat | 1965–66: kąt narzędziowy po godzinach | bursztyn lampy, brąz listewek | narzędzia na hakach, lista PAYROLL | ramię z listewek | `plan_zasiew`, `reka_warsztat`, `reka_nazwa` | 20 s |
| warsztat | 1997: ten sam stół, pusty | zimna szarość, wygaszony bursztyn | puste haki, sama lampa | ramię, jego własny egzemplarz | `yo_stol` | 6 s |
| konstruktor | pracownia konstruktora: 1969, 1979, 1982, 1989 | zieleń płytek, żółć taśmy, biel schematów; 1989 szarości i jeden błysk metalu | rzeczy na blacie; kz_krzyz i gb_czesci to zbliżenia na ten sam stół | pudełeczko, krzyżak i szuflada OLD PARTS | `reka_milosc`, `auto_pomysl`, `kz_kieszen`, `kz_krzyz`, `gb_czesci`, `gb_motto` | 30 s |
| koldra | gwiazdka 1966: łóżko dziecka i śpiący ojciec, ciasny kadr | granat nocy, ciepła lampka | — | ramię spod kołdry | `reka_dzieci` | 4 s |
| strzelnica | kręgielnia zamieniana w strzelnicę, 1973 | czerń i laserowa czerwień | — | gliniane rzutki na nitkach | `dlug_laser`, `dlug_kredyt` | 11 s |
| stacja | stacja benzynowa bez paliwa, świt | róż świtu, szary beton | — | kartka NO GAS | `dlug_ropa` | 6 s |
| pociag | wagon o zachodzie: 1979, 1980, 1989 | miód zachodu, zieleń siedzeń; 1989 srebro i szary blask ekraników | pasażerowie, światło za oknem, licznik nad drzwiami | rząd gazet | `auto_pociag`, `auto_gra`, `gb_sto` | 19 s |
| spotkanie | sala spotkania dwóch prezesów | biel obrusa, bordo zasłon | biały obrus, ciepłe światło, winietki | winietki na nitkach | `auto_sharp` | 6 s |
| spotkanie | narada w firmie: sprzedaż i reklama | goły blat, zimna biel świetlówek | bez obrusa, zimne światło, tabliczki SALES i MARKETING | las kartek NO | `d_zebranie` | 6 s |
| statek | frachtowiec: noc i dzień na oceanie | granat i srebro fal; w dzień blady turkus | noc albo dzień | fale z listew | `auto_morze`, `usa_rejs`, `art_kod` | 17 s |
| salon | salon gier w Seattle | róż i cyjan neonu | neon | pudełko z monetami | `usa_test`, `usa_zaklad` | 14 s |
| salon | salon gier w Kioto, 1981 | zieleń i ciepły papier lampionów | lampiony zamiast neonu, zawieszka KYOTO; zbliżenie, tła widać mało | dłoń Yokoia pełna monet | `d_moneta` | 6 s |
| targi | hala targowa, 1989: szary i tęczowy | chłodna szarość, z prawej tęcza | dwa urządzenia na stojakach, tłum | tęcza bijąca ze stojaka | `gb_szary` | 6 s |
| targi | ta sama hala, 1995 | czerń i czerwony blask gogli | czerwone gogle na tych samych stojakach | czerwone gogle | `vb_klapa` | 5 s |
| droga | pusta jesienna droga we mgle, bez ludzi i aut | mgła, rdza jednego liścia | — | liść | `yo_droga` | 6 s |
| muzeum_fasada | Uji, 2024: dawna fabryka kart jako muzeum, z zewnątrz, poranek | jasny błękit, biel, zieleń żywopłotu | — | rozsuwana brama, nowa tablica MUSEUM | `mu_fabryka` | 5 s |
| muzeum | sala z długą ladą i piłkami na torach, 2024 | ciepła biel, czerwień i żółć piłek | w mu_koniec na nitkach zjeżdża pusta tablica PLANS i wisi do zaciemnienia | ramię w rękach gości | `mu_monety`, `mu_koniec` | 11 s |
