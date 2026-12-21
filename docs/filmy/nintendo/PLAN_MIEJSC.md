# Plan miejsc: The Repairman Who Saved Nintendo

Miejsca: 32, dekoracje: 21, plenery: 9. Reżyser zatwierdza ten plan raz, przed rysowaniem. Plik tworzy `ujecia/buduj.py`, poprawki wpisuj w `ujecia/miejsca.py`.

Miejsca z tą samą dekoracją dzielą meble i ściany, ale mają inne światło i paletę. Nie ma w nich logo ani postaci z gier.

| Dekoracja | Miejsce | Paleta | Ściana · podłoga · meble | Rekwizyt-bohater | Ujęcia | Czas |
|---|---|---|---|---|---|---|
| zapowiedz | **cztery skróty z gotowych ujęć** | czerń i jeden kolor na skrót | bez ścian, ciemne tło teatru | — | `zap_3`, `zap_5`, `zap_2`, `zap_1` | 6 s |
| magazyn | **Ameryka, 1981: ciemny magazyn, rzędy automatów po horyzont** | granat i zimna stal; od usa_budzi wszystkie kolory naraz | blacha falista · goły beton · dźwignia światła, skrzynie, tablica DONE, lampy robocze | dźwignia światła i rzędy automatów tyłem do nas | `b_magazyn`, `usa_telefon`, `d_magazyn`, `usa_srubki`, `d_licznik`, `usa_mario`, `usa_budzi`, `usa_bilans` | 45 s |
| ulica_usa | **Ameryka, nocna ulica: pod magazynem, pod salonem gier i przed kinem, za każdym razem inny neon** (plener) | asfalt po deszczu, bursztyn latarni, róż neonu | ceglane fasady · mokry chodnik · latarnia, hydrant, szyld AMERICAN BRANCH | szyld AMERICAN BRANCH (krzywy w prologu, prosty w usa_kolejka) | `b_rodzina`, `usa_kolejka`, `sl_slawa` | 17 s |
| pracownia81 | **Kioto, 1981: deska kreślarska pod oknem, poranek i późny wieczór** | biel papieru, zieleń roślin, czerwień ołówka | okno na dachy · jasne deski · deska kreślarska, kosz, lusterko, schody w głębi | kosz pękający od odrzuconych kartek | `art_malarz`, `d_wybor`, `art_szkice`, `art_goryl` | 23 s |
| pracownia81 | **detal: pulpit automatu z jednym guzikiem obok deski** | ciemne drewno, jeden czerwony punkt | bez ściany · blat · pulpit z drążkiem | jedyny guzik | `art_guzik` | 5 s |
| korytarz | **przedpokój prezesa pięć razy: 1981 od tyłu, 1965 rano, 1980 z kolejką, 1981 z twarzą, 1996 w zimnym świetle** | ciemny orzech i bursztyn; 1965 jasny krem, 1996 szaroniebieski | boazeria, kinkiety · długi dywan · drzwi PRESIDENT, krzesła pod ścianą | drzwi PRESIDENT, które zmieniają wielkość, i kropki oliwy na dywanie | `d_niesie`, `d_pytanie`, `reka_drzwi`, `d_zaufanie`, `d_drzwi`, `yo_odejscie` | 33 s |
| fabryka | **Kioto, 1965: hala maszyn do kart** | stalowa zieleń, czerwień rewersów kart | okna fabryczne · olejony beton · prasy, taśma, kadź z klejem, stołek | maszyna wyrzucająca karty jak taśma | `d_start`, `d_klej`, `reka_dyplom`, `reka_chwyt`, `reka_wezwanie`, `reka_awans` | 35 s |
| fabryka | **Uji, 2024: dawna fabryka kart jako muzeum, z zewnątrz, poranek** (plener) | jasny błękit, biel, zieleń żywopłotu | biała fasada · bruk · brama, tablica MUSEUM | rozsuwana brama i wyblakły szyld PLAYING CARDS | `mu_fabryka` | 5 s |
| gabinet | **detal: blat prezesa z księgą długów, z góry** | zieleń sukna, czerwony atrament | bez ściany · blat · księga, kałamarz, stempel | księga długów i pęknięcie blatu | `gang_bankrut`, `dlug_suma`, `auto_splata` | 16 s |
| gabinet | **dzień, lata 60.: ciemne drewno, tablica PLANS i nowy regał** | mahoń, złoto, granat garnituru | boazeria, tablica PLANS · parkiet · biurko, fotel, regał z trzema wgłębieniami | regał na trzy ratunki | `reka_rozkaz`, `d_regal`, `reka_koniec` | 17 s |
| gabinet | **noc: jedna lampa, tablica PLANS w cieniu** | atrament i jedna żółta plama światła | okno z nocą albo śniegiem · parkiet · biurko, lampa, stos talii | lampa prezesa | `plan_upadek`, `reka_zaklad`, `dlug_lata` | 17 s |
| gabinet | **1980–1981: jaśniejszy, regał z lampkami, stara tablica PLANS obok niego (do d_trzeci)** | miód drewna, krem, zieleń lampek | tapeta w prążki, szyba w drzwiach · dywan · biurko, regał | trzy lampki nad regałem | `d_natychmiast`, `auto_dwa`, `art_rym`, `art_popeye`, `d_trzeci` | 28 s |
| usa56 | **USA, 1956: największa fabryka kart świata** (plener) | czerwona cegła, ostre słońce, błękit bez chmur | fasada z szyldem · trawnik · maszt, drzwi do kolan | szyld WORLD'S BIGGEST | `d_mala` | 6 s |
| ulica_kioto | **lata 60.: postój taksówek w dzień** (plener) | pomarańcz i turkus karoserii | drewniane domy · asfalt · słupek postoju | taksówki w szyku baletowym | `plan_taxi` | 5 s |
| ulica_kioto | **sklep TOYS: grudniowy śnieg 1966 i lato 1980** (plener) | śnieg i złoto witryny; latem biel słońca i czerwień parasoli | fasada sklepu · śnieg albo rozgrzany bruk · witryna, daszek z licznikiem | licznik na daszku | `reka_milion`, `d_miliony` | 11 s |
| limuzyna | **podjazd przed firmą, słońce** (plener) | czerń lakieru, świeża zieleń, błękit | fasada biura · żwir · limuzyna | czapka szofera na masce | `auto_grypa` | 5 s |
| limuzyna | **wnętrze limuzyny w ruchu** | czerwona skóra, chrom, uciekające miasto za szybą | szyby · dywanik · kanapa, kierownica | lusterko z oczami Yokoia | `auto_yokoi`, `auto_pasazer` | 9 s |
| ryz | **biała fabryka ryżu** | biel kafli, para, czerwone kontrolki | kafle · kratka · palnik, stół komisji | garnek INSTANT RICE | `plan_ryz` | 5 s |
| warsztat | **1965–66: kąt narzędziowy po godzinach** | bursztyn lampy, brąz listewek | tablica narzędzi · deski · stół, imadło, lista PAYROLL | ramię z listewek | `plan_zasiew`, `reka_warsztat`, `reka_nazwa` | 20 s |
| warsztat | **pracownia konstruktora: 1969 bez kalkulatorów, 1979–80, 1982** | zieleń płytek, żółć taśmy, biel schematów | schematy · linoleum · stół, półka z oliwiarką, długi stół narad | pudełeczko jadące na nitce | `reka_milosc`, `auto_pomysl`, `d_zebranie`, `kz_kieszen`, `gb_motto` | 26 s |
| warsztat | **detal: stół konstruktora z szufladą części** | szarości i jeden błysk metalu | bez ściany · blat · szuflada OLD PARTS, postumenty | krzyżak i szuflada OLD PARTS | `kz_krzyz`, `gb_czesci`, `gb_szary` | 16 s |
| warsztat | **1997: pusty stół, jedna lampa** | zimna szarość, wygaszony bursztyn | puste haki po narzędziach · deski · stół | ramię, jego własny egzemplarz | `yo_stol` | 6 s |
| dom | **pokój dziecka, gwiazdka 1966** | granat nocy, ciepła lampka | papierowe drzwi · tatami · kołdra, fotel ojca | ramię spod kołdry | `reka_dzieci` | 4 s |
| strzelnica | **kręgielnia zamieniana w strzelnicę, 1973** | czerń i laserowa czerwień | panele · tor · lada, kasa | gliniane rzutki na nitkach | `dlug_laser`, `dlug_kredyt` | 11 s |
| stacja | **stacja benzynowa bez paliwa, świt** (plener) | róż świtu, szary beton | wzgórza za stacją · asfalt · dystrybutor, kolejka aut | kartka NO GAS | `dlug_ropa` | 6 s |
| pociag | **przedział i wagon o zachodzie: 1979, 1980, 1989** | miód zachodu, zieleń siedzeń; 1989 srebro i szary blask ekraników | okna z uciekającym zachodem · linoleum · ławki, uchwyty | rząd gazet | `auto_pociag`, `auto_gra`, `gb_sto` | 19 s |
| spotkanie | **sala spotkania dwóch prezesów** | biel obrusów, bordo zasłon | zasłony · dywan · długi stół, winietki | winietki na nitkach | `auto_sharp` | 6 s |
| statek | **frachtowiec: noc i dzień na oceanie** (plener) | granat i srebro fal; w dzień blady turkus | niebo na nitkach · pokład · skrzynie, dziób | fale z listew | `auto_morze`, `usa_rejs`, `art_kod` | 17 s |
| salon | **salon gier w Seattle** | róż i cyjan neonu | ciemna tapeta · dywan w zygzaki · automaty tyłem, lada | pudełko z monetami | `usa_test`, `usa_zaklad` | 14 s |
| salon | **mały salon gier w Kioto, 1981** | zieleń i papierowe lampiony | drewniane listwy · kamień · dwa automaty tyłem, stołki | dłoń Yokoia pełna monet | `d_moneta` | 6 s |
| targi | **hala targowa, 1995** | czerń i czerwony blask gogli | zasłony · wykładzina · stojaki z goglami | czerwone gogle | `vb_klapa` | 5 s |
| droga | **pusta jesienna droga we mgle, bez ludzi i aut** (plener) | mgła, rdza jednego liścia | drzewa w mgle · asfalt · nic | liść | `yo_droga` | 6 s |
| muzeum | **sala z długą ladą i piłkami na torach, 2024** | ciepła biel, czerwień i żółć piłek | jasne drewno · posadzka · lada z torami, tablica PLANS z jedną pinezką | ramię w rękach gości | `mu_monety`, `mu_koniec` | 11 s |
