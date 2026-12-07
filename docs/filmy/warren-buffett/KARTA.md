# Karta filmu: Warren Buffett — całe życie w 7 minut z hakiem

Kolejność i zasady: Podręcznik → „Metoda filmu od A do Z” (`docs/podrecznik/00_METODA.md`, dziś na gałęzi
`film/pierwszy-cesarz`). Decyzje reżysera jego słowami, z datą.

Paper Theatre · lektor EN · 16:9 · **cel ok. 7:15** (reżyser, 7.12.2026: „zróbmy to w 7 minut z hakiem” — to eksperyment 4
z Metody „krótszy film 6–8 min”, zgoda reżysera jest w tym zdaniu; przy otwarciu w akcji = eksperyment 1) · szkice na gałęzi
`claude/tech-company-video-strategy-m2vv29` (własna gałąź i worktree filmu po wyborze szkicu) · Studio: projekt do założenia,
import szkiców w sekcji 3 · silnik: najnowszy teatr długich filmów (Joulupukki: gałąź `dune`) — do potwierdzenia po wyborze ·
publikacja: jak najszybciej — Buffett zmarł 1.12.2026, popyt jest teraz (sekcja 1) i będzie opadał.

## Etapy

- [x] 1. Pomysł i badanie — decyzja: „Dobra, to robimy Warrena Buffetta, całą jego historię i zróbmy to w 7 minut z hakiem.
  Pamiętaj o wszystkich wytycznych. Oraz musimy polepszyć jeszcze retencję.” (7.12.2026); wzór szkiców: „Też wytyczne i wzór
  szkiców z Mikołaja i z Shortsa o USA, VS Litwa, koszykówka też weź” (7.12.2026)
- [ ] 2. Szkice ujęć (trzy, z mapą tempa, scenografią, gagami i opakowaniem) — A/B/C gotowe 7.12 (`szkice/`, kontrole 0 błędów),
  czekają na wybór: „[…]” ([data])
- [ ] 3–4. Pierwsze 3 minuty i plan scenografii (sekcje 4–5 — dziś dla wszystkich trzech szkiców, po wyborze dla jednego)
- [ ] 5. Rozpiska (`ujecia/dane.py`), księga świata, ciągłość (0 błędów wagi 3), rysunek po aktach
- [ ] 6. Lektor i dźwięk — zgoda na próbkę nowego dźwięku: „[…]” ([data])
- [ ] 7. Kontrole: `kontrola_filmu.py` 0 błędów, Gotowość filmu zielona, Studio sprawdzone
- [ ] 8. Tury markerów, render (reżyser), zestaw publikacji
- [ ] 9. Prognoza w ciemno — zapisana [data], przed statystykami
- [ ] 10. Wyniki 48 h / 7 / 28 dni po źródłach ruchu, opakowanie, jedna decyzja

## 1. Pomysł i badanie

- **Źródło kąta:** śmierć Buffetta 1.12.2026 ([komunikat Berkshire](https://www.berkshirehathaway.com/dec0126.pdf)) i decyzja
  reżysera z 7.12: całe życie, ok. 7 min, lepsza retencja. Retencja według Metody (rozdział 3): pierwszy konflikt do 0:20, trzy
  akcje przed 3:00, w 0:06–0:30 bez przedstawiania postaci z podpisami, bez objaśnień i bez tła od początku chronologii.
- **Popyt (vidIQ, 7.12.2026):** „warren buffett story” ok. 220,6 tys. wyszukiwań miesięcznie, +1141 %, 6.12 jednego dnia
  21,5 tys. (+14,8 %), konkurencja 52/100, rynki: Indie 31 %, Pakistan 19 %, Wietnam 9 %; „warren buffett” 4,19 mln (+664 %);
  „warren buffett documentary” 236,8 tys. (+1848 %); „warren buffett history” 300 tys. (+49 %); „history of warren buffett”
  276 tys.; „warren buffett biography” 84 tys.; „how warren buffett got rich” 47 tys.; „warren buffett life story” 46 tys.
- **Co się teraz wybija (odczyt 7.12.2026):**
  - długie: FORGOTTEN EMPIRES „Inside the $31,500 Home Warren Buffett Lived In Until His Death at 96” — 2,64 mln w 4 dni (24:02);
    Atlas Napkin (2,3 tys. subskrypcji) „Warren Buffett: The Full Life Story of the World's Most Frugal Billionaire” — 472 tys.
    w 5 dni (12:28, 450× ponad typowy wynik kanału); CNBC Television „Remembering the life and legacy of billionaire investor
    Warren Buffett” 1,36 mln (13:01); How Business Worked „The Complete Career Of Warren Buffett” 84 tys. w 3 dni (41:02);
    THIRTEEN 47,3 tys. (71×); starszy Big Company „How Warren Buffett Made His Fortune” 1,31 mln (2022);
  - Shortsy: Ticker Tales (Munger, „Charlie? Charlie?”) 2,63 mln w 5 dni; „The Rejection That Changed Warren Buffett's Life”
    458 tys.
- **Nasycenie tego tygodnia:**
  - **zemsta za ósemkę** — dużo filmów, słabe wyniki: „Warren Buffett: The 12.5-Cent Grudge That Built a $1 Trillion Empire”
    13 wyświetleń (11:09), „Warren Buffett's Revenge Cost Him $200 Billion” 221, Short „Warren Buffett's $200 Billion Revenge”
    3,6 tys., Shortsy o zemście i zwolnieniu prezesa („…Out of Spite”, „…Then Fired the CEO”) 0,5–20 tys., Short „He Chiseled
    Me for an Eighth” 1065. Wyjątek: CNBC „Warren Buffett on
    the 'dumbest stock I ever bought'” 299 tys. Wniosek: sama zemsta w tytule nie ciągnie — w A jest hakiem w akcji, a tytuł
    obiecuje człowieka, który go oszukał;
  - **dom za $31 500** — jeden wielki hit (2,64 mln), reszta od 106 do 19,4 tys. (If History Lost 19,4 tys., Eric Stanley
    14,7 tys.). Wniosek: temat ma widzów, tytuł B musi się różnić od „Inside the $31,500 Home…”;
  - **całe życie** — Atlas Napkin pokazuje, że „full life story” w 12 min działa nawet na małym kanale; nasz film ma ok. 7 min
    i akcję od 0:10.
- **Trzy kąty = trzy szkice** (w Studio, etap „Szkice ujęć”; szczegóły `szkice/SZKICE.md`):

| Kąt | Jedno zdanie | Bohater | Zwrot | Co widz wie na końcu | Scena akcji na start | Dowód popytu |
|---|---|---|---|---|---|---|
| A · Na złość | Za jedną ósmą dolara Buffett na złość przejął tonącą przędzalnię — i zrobił z niej firmę wartą bilion | Buffett i prezes, który go „oskubał” | przędzalnia tonie, ratuje go ubezpieczalnia i float | jak spór o centy stał się Berkshire Hathaway i czemu sam nazwał to błędem za 200 mld | dane słowo, list na 11 3/8, dłuto, hak ściąga prezesa ze sceny (0:10–0:36) | CNBC „dumbest stock” 299 tys.; zemsta w Shortsach 0,5–20 tys. |
| B · Dom | Jeden z najbogatszych ludzi świata nigdy nie wyprowadził się z pierwszego domu — i obiecał oddać prawie wszystko | Buffett i dom przy Farnam Street | w krachu 2008 robi zakupy, a wraca do domu za $31 500 | czemu ponad 1 % nie dałby mu szczęścia; dom to „trzecia najlepsza inwestycja”, dwie lepsze to obrączki | parkiet 2008 w panice, zakupy pod prąd (0:10–0:26) | FORGOTTEN EMPIRES 2,64 mln; If History Lost 19,4 tys. |
| C · Kółko | Buffett całe życie odkupywał to, co kochał jako chłopiec: gazetę, colę, ubezpieczalnię | chłopiec z 1936 i starszy pan, który wraca po swoje | zamknięte drzwi w 1951 → cała GEICO w 1996 | że kupował tylko to, co rozumiał od dziecka | gazeciarz o świcie, pies za rowerem; gazeta kupiona 30 lat później (0:10–0:46) | biografie (Atlas Napkin 472 tys.); kąt bez konkurencji w wyszukiwarce |

- **Tytuły sprawdzone w wyszukiwarce YouTube 7.12.2026** (żaden nie istnieje): „The Man Who Chiseled Warren Buffett” (najbliższy:
  Short „Warren Buffett (1930–2026): "He Chiseled Me for an Eighth"”, 1065 wyświetleń), „The Richest Man on Earth Lived in
  a $31,500 House” (najbliższy: „Inside the $31,500 Home Warren Buffett Lived In Until His Death at 96” — ten sam temat, inne
  słowa), „Warren Buffett Bought Back His Childhood” (wyszukiwarka zwraca tylko ogólne biografie).

## 2. Fakty

Źródła sprawdzone 7.12.2026; cytaty z listów Berkshire porównane z tekstem listów. Skróty:
BRK-14 = [list do akcjonariuszy 2014](https://www.berkshirehathaway.com/letters/2014ltr.pdf) (rozdział „Berkshire — Past,
Present and Future”); BRK-10 = [list 2010](https://www.berkshirehathaway.com/letters/2010ltr.pdf);
BRK-95 = [list 1995](https://www.berkshirehathaway.com/letters/1995.html); BRK-83 = [list 1983](https://www.berkshirehathaway.com/letters/1983.html);
BRK-23 = [list 2023](https://www.berkshirehathaway.com/letters/2023ltr.pdf);
BRK-26 = [komunikat Berkshire z 1.12.2026 z hołdem Grega Abla](https://www.berkshirehathaway.com/dec0126.pdf);
CNBC-10 = [CNBC, 18.10.2010, transkrypcja](https://www.cnbc.com/id/39724884) i [artykuł](https://www.cnbc.com/2010/10/18/warren-buffett-buying-berkshire-hathaway-was-200-billion-blunder.html);
GP = [list Buffetta do Giving Pledge (2010)](https://givingpledge.org/pledge/warren-buffett);
AP = [AP, 2.12.2026: „For Warren Buffett, 55th and Farnam Street was home sweet home”](https://www.wsbtv.com/news/national/warren-buffett-55th/J4ZG5EN2I4ZLRIVYVBVV5EMVDU/).

| Twierdzenie (tak, jak powie lektor) | Źródło | Jak pokażę |
|---|---|---|
| W wieku 6 lat kupował colę po sześć butelek i sprzedawał po jednej, po 5 centów („a nickel a bottle”) | [list 1989](https://www.berkshirehathaway.com/letters/1989.html): „in 1936 that I started buying Cokes at the rate of six for 25 cents from Buffett & Son, the family grocery store, to sell around the neighborhood for 5 cents each”; [Coca-Cola Company, 2026](https://www.coca-colacompany.com/media-center/Warren-Buffett-1930-2026) | ulica przed sklepem dziadka w upale, skrzynka, słoik z monetami |
| W wieku 11 lat kupił pierwsze akcje: trzy; kurs zaraz spadł; sprzedał przy małym zysku, potem kurs wystrzelił („Lesson learned: patience”) | BRK-26 (Abel: „bought three shares of Cities Service and sold them too soon. It was a lesson in patience”); [Time](https://time.com/3935235/warren-buffett), [Motley Fool 2013](https://www.fool.com/investing/general/2013/09/07/1-crucial-investing-lesson-warren-buffett-learned.aspx) (38,25 $ → 27 $ → sprzedaż po 40 $ → 202 $) | biuro maklerskie 1942, tablica kursów, słoik monet na ladzie |
| Ojciec wybrany do Kongresu, rodzina przeniosła się do Waszyngtonu; roznosił gazety przed świtem | [PBS NewsHour](https://www.pbs.org/newshour/economy/warren-buffetts-first-tax-return-filed-age-14) (trasy Washington Post i Times-Herald); [Wikipedia](https://en.wikipedia.org/wiki/Warren_Buffett) | ulica szeregowych domów o świcie, kopuła Kapitolu |
| W wieku 14 lat złożył pierwsze zeznanie podatkowe i odliczył rower jako koszt firmy | BRK-26; PBS NewsHour (35 $ za rower, 10 $ za zegarek, 7 $ podatku) | kuchnia przy lampie, formularz |
| Jako nastolatek z kolegą kupił flipper za 25 $ i postawił go u fryzjera | [CNBC 2018](https://www.cnbc.com/2018/06/19/warren-buffett-bought-a-25-pinball-machine-in-1946-and-made-money.html) (kolega Don Danly) | zakład fryzjerski z flipperem przy oknie |
| W wieku 19 lat zdawał do Harvard Business School; rozmowa w Chicago trwała ok. 10 minut; odrzucony | [Fortune, 4.12.2026](https://fortune.com/2026/12/04/warren-buffett-harvard-business-school-rejection/) | pokój rozmów w Chicago, krzesło-katapulta |
| Dowiedział się, że Graham, autor jego ulubionej książki, uczy na Columbii; dostał się | Fortune 4.12.2026 („The Intelligent Investor”; Graham i Dodd na Columbii); BRK-95 („I wanted to study under Ben Graham”) | korytarz i sala wykładowa Columbii |
| Idea Grahama: kupić dolara za 40 centów i zostawić sobie margines bezpieczeństwa | Buffett, „The Superinvestors of Graham-and-Doddsville” (1984: „buying dollar bills for 40 cents”); Graham, „The Intelligent Investor”, rozdz. 20 „Margin of Safety” | Graham stuka kredą, przypina dolara do tablicy |
| W sobotę w 1951 pojechał pociągiem do Waszyngtonu, do ubezpieczalni, w której Graham był prezesem rady; drzwi zamknięte; walił, aż otworzył woźny; jedyny pracujący tego dnia dyrektor rozmawiał z nim ok. 4 godzin | BRK-95: „Ben was Chairman of Government Employees Insurance Company”; „on a Saturday in January, 1951, I took the train to Washington… I pounded on the door until a custodian appeared”; „one man working on the sixth floor… Lorimer Davidson”; „spent four hours or so” | drzwi siedziby w zimową sobotę, zabawkowy pociąg na nitce, biuro na szóstym piętrze |
| Po studiach zaproponował Grahamowi pracę za darmo; Graham odmówił; Buffett żartował, że był „przewartościowany” | Fortune 4.12.2026; [Financial History 139](https://fhmagazine.org/financial-history-139-fall-2021/0883599001635940960?page=27) | gabinet Grahama na Wall Street, kartka „$0” |
| W Omaha bał się wystąpień; zapłacił 100 $ za kurs; to jedyny dyplom na ścianie jego biura | [Business Insider 2015](https://www.businessinsider.nl/lessons-from-how-to-win-friends-and-influence-people-2015-4), Fortune 4.12.2026 (kurs Dale'a Carnegiego; certyfikat z 1952) | sala kursu, kolana stukają; dyplom w ramce na ścianie |
| 1956: spółka inwestycyjna z rodziną i przyjaciółmi; sam włożył 100 $ | [kalendarium 1956 (Wiley/O'Reilly)](https://www.oreilly.com/library/view/warren-buffett-on/9780470502303/9780470502303_year-1956.html) (Buffett Associates: 105 100 $, z tego 100 $ jego) — drugie źródło do sprawdzenia | salon, siedmioro wspólników kładzie koperty |
| 1958: dom w Omaha za 31 500 $; nigdy się z niego nie wyprowadził; pięć sypialni; pierwszy kupiony dom | AP („Living in the same home for nearly 70 years until his death”; „five bedrooms”); BRK-10 („For the $31,500 I paid for our house…”); [AP 2019](https://m.washingtontimes.com/news/2019/jun/15/omaha-woman-living-in-warren-buffetts-old-house-re/) (wcześniej wynajmował dom przy Underwood Avenue) | dom przy Farnam Street: 1958 dzień, 2008 noc wśród rezydencji, 2026 zimowy zmierzch |
| Dom nazwał trzecią najlepszą inwestycją; dwie najlepsze to obrączki | BRK-10: „the third best investment I ever made was the purchase of my home… (The two best investments were wedding rings.)” | tabliczka na trawniku, błysk obrączek (B) |
| 1962: zaczął kupować tanie akcje tonącej przędzalni w Massachusetts — Berkshire Hathaway | BRK-14 („I purchased BPL's first shares of Berkshire in December 1962… $7.50”); [Wikipedia: Berkshire Hathaway](https://en.wikipedia.org/wiki/Berkshire_Hathaway) (New Bedford) | fabryka z zewnątrz, brama, kominy |
| Takie akcje nazywał niedopałkami: jedno ostatnie darmowe pociągnięcie | BRK-14: „like picking up a discarded cigar butt that had one puff remaining in it… the puff would be free” | Warren podnosi niedopałek przed bramą i się krztusi |
| 1964: prezes przędzalni zapytał, za ile sprzeda; Buffett: 11,50 $; „Fine, we have a deal” | BRK-14: „Stanton had asked me at what price BPL would sell its holdings. I answered $11.50, and he said, ‘Fine, we have a deal.’” | gabinet prezesa 1964, tabliczka „$11.50” |
| Pisemna oferta przyszła na 11 3/8 $ — o ósmą część dolara mniej („chiseled”) | BRK-14 (list z 6.05.1964: 11,375 $; „Stanton's chiseling”); CNBC-10: „He chiseled me for an eighth” | koperta, dłuto odcina z monety klinik ósemki, tabliczka „$11 3/8” |
| To go rozzłościło („mad”); dokupił akcji, przejął kontrolę nad spółką i zwolnił prezesa | CNBC-10 („this made me mad”); BRK-14 („I bristled”, „irritated by Stanton's chiseling, I… began to aggressively buy more Berkshire shares”; kontrola na zebraniu zarządu na początku maja 1965; „he lost his job”) | Warren gniecie list, akcje sypią się z sufitu, hak ściąga prezesa ze sceny |
| Po latach nazwał to błędem za 200 mld $ („the dumbest stock I ever bought”) | CNBC-10 (jego własny szacunek utraconej wartości) | tabliczka „$200,000,000,000”, krosna stają |
| 1967: wziął gotówkę z przynoszącej straty przędzalni i kupił ubezpieczalnię w Omaha | BRK-14: „Early in 1967, I had Berkshire pay $8.6 million to buy National Indemnity Company” | jesień przed bramą fabryki, biuro ubezpieczalni z beczką |
| Ubezpieczenie daje float: klienci płacą dziś, szkody przychodzą po latach, pieniądze w międzyczasie można inwestować | BRK-14 (float od 1967) | klienci wrzucają monety do beczki, Warren wynosi wiadro |
| Charlie Munger odciągnął go od niedopałków: kupuj wspaniałe firmy po uczciwych cenach | BRK-14: „It took Charlie Munger to break my cigar-butt habits… buy wonderful businesses at fair prices” | stolik w restauracji w Omaha; podpis „Charlie Munger” |
| 1972: 25 mln $ za firmę cukierniczą See's; czekoladki zarabiały dla niego przez dziesięciolecia | [PBS NewsHour](https://www.pbs.org/newshour/economy/some-of-warren-buffetts-best-and-worst-investments-in-his-60-years-at-berkshire-hathaway), [Fortune 2012](https://fortune.com/2012/08/22/warren-and-charlie-and-the-chocolate-factory/) (kupował Blue Chip Stamps, spółka kontrolowana przez Buffetta i Mungera) | taśma z czekoladkami, tabliczka „$25,000,000” |
| 1973: duży pakiet Washington Post — gazety, którą roznosił na rowerze | [Fortune, 12.02.2014](https://fortune.com/2014/02/12/post-bezos-buffett-looking-to-exit-washington-posts-former-owner/) (ok. 11 mln $ w 1973; AP: 10,6 mln $); PBS NewsHour (trasy gazeciarza) | redakcja i drukarnia, gazeta z prasy w rękach |
| 1983: kupił większość ogromnego sklepu meblowego od Rose Blumkin, 89-letniej imigrantki, na uścisk dłoni | [Wikipedia: Rose Blumkin](https://en.wikipedia.org/wiki/Rose_Blumkin), [CNBC 2019](https://www.cnbc.com/2019/03/01/warren-buffett-and-his-relationship-with-retail-legend-rose-blumkin.html) (90 % Nebraska Furniture Mart, bez audytu); BRK-83 | hala z kanapami po horyzont; podpis „Rose Blumkin” |
| Napisał, że wolałby się mocować z grizzly, niż konkurować z panią B | BRK-83: „I'd rather wrestle grizzlies than compete with Mrs. B and her progeny” | ring — wyobrażenie z listu, niedźwiedź ucieka przed wózkiem pani B |
| 1985, dwadzieścia lat po przejęciu, zamknął przędzalnie | BRK-14: „In 1985, I finally threw in the towel and closed the operation” | pusta hala, krosna pod płachtami |
| 1988: zaczął kupować akcje Coca-Coli — napoju, który sprzedawał jako sześciolatek | [Coca-Cola Company, 2026](https://www.coca-colacompany.com/media-center/Warren-Buffett-1930-2026); [Motley Fool 2019](https://www.fool.com/investing/2019/11/19/heres-how-much-warren-buffett-has-made-on-coca-col.aspx) | skrzynka butelek z czerwonymi kapslami w gabinecie, ticker |
| Pił ok. pięciu puszek coli dziennie i mawiał, że jest w jednej czwartej Coca-Colą | [Fortune, 25.02.2015](https://fortune.com/2015/02/25/warren-buffett-diet-coke/) (2700 kcal dziennie, ćwierć to cola, co najmniej pięć porcji 12 oz) | pięć butelek staje rzędem na biurku |
| Mając 95 lat, pani B pokłóciła się z rodziną, odeszła i otworzyła konkurencyjny sklep po drugiej stronie ulicy; kupił i ten | Wikipedia: Rose Blumkin (1989; Berkshire kupił sklep w 1992); [WOWT, 2.12.2026](https://www.wowt.com/2026/12/02/remembering-warren-buffett-nfm-vice-chairman-describes-familys-working-relationship-with-business-legend/) | ulica z dwoma sklepami naprzeciw siebie |
| 1996: Berkshire przejął całą GEICO, 45 lat po sobocie z woźnym | BRK-95 („we completed the purchase of 100% of GEICO”; „a 45-year association with GEICO”); [Motley Fool 2022](https://www.fool.com/investing/2022/03/11/this-is-warren-buffetts-greatest-acquisition-ever) (2,3 mld $ za resztę, 2.01.1996) | te same drzwi w słońcu, otwarte na oścież |
| Nazywano go Wyrocznią z Omaha; co wiosnę zjeżdżały tysiące ludzi, by godzinami słuchać jego odpowiedzi | BRK-14 (zgromadzenie w maju, 39 tys. osób w 2014, pytania i odpowiedzi od 9:30 do 15:30) | hala zgromadzenia, tabliczka „ORACLE OF OMAHA” |
| Co rano giełda wybierała mu śniadanie: 2,61 $ w zły dzień, 3,17 $ w dobry | film HBO „Becoming Warren Buffett” (2017), za: [Money](https://money.com/heres-what-warren-buffett-eats-for-breakfast-every-day), [VOA](https://www.voanews.com/a/mht-billionaire-buffett-prefers-mcdonalds-breakfast/3700178.html) | stary sedan pod okienkiem drive-thru (bez logo), strzałka wykresu, monety |
| 2006: zobowiązał się oddać większość majątku; później — ponad 99 % | GP: „In 2006, I made a commitment to gradually give all of my Berkshire Hathaway stock to philanthropic foundations”; „More than 99% of my wealth will go to philanthropy”; [Fortune 2006](https://fortune.com/article/warren-buffett-gives-it-away/) | gabinet zimą, podpis wiecznym piórem |
| Powód: więcej niż 1 % nie uczyniłoby jego rodziny ani trochę szczęśliwszą | GP: „Were we to use more than 1% of my claim checks… on ourselves, neither our happiness nor our well-being would be enhanced” („we” = „my family and me”) | (B) gabinet zimą |
| Jesień 2008: banki padają, wszyscy sprzedają; on robi zakupy — 5 mld $ w Goldman Sachs, 3 mld $ w General Electric | [Goldman Sachs, historia](https://www.goldmansachs.com/our-firm/history/moments/2008-buffett-investment) (5 mld $, 23.09.2008); [Berkshire 10-K 2008](https://www.sec.gov/Archives/edgar/data/0001067983/000119312509042055/d10k.htm) (GE 3 mld $, umowa 1.10, wpłata 16.10.2008) | parkiet na czerwono, siwy Warren z wózkiem sklepowym, do wózka spadają wieżowce |
| Napisał w New York Times: „Buy American. I am.” | [NYT, 17.10.2008](https://www.nytimes.com/2008/10/17/opinion/17buffett.html) | gazeta z tytułem nad parkietem |
| Forbes uznał go w 2008 za najbogatszego człowieka świata | [NPR, 6.03.2008](https://www.npr.org/2008/03/06/87938042/buffett-rises-to-top-of-richest-roster), [CNBC, 6.03.2008](https://www.cnbc.com/2008/03/06/warren-buffett-named-worlds-richest-billionaire-by-forbes.html) (62 mld $) | magazyn z jego twarzą na wycieraczce małego domu (okładka bez winiety) |
| 2023: zmarł Charlie Munger, kilka tygodni przed setnymi urodzinami; Buffett nazwał go architektem Berkshire | BRK-23: „Charlie Munger – The Architect of Berkshire Hathaway”; „died on November 28, just 33 days before his 100th birthday” | pusta sala zgromadzenia, reflektor na pustym krześle |
| 1.01.2026, w wieku 95 lat, przestał być prezesem zarządu (CEO); następcą Greg Abel | [PBS NewsHour](https://www.pbs.org/newshour/amp/nation/warren-buffett-will-remain-berkshire-hathaway-chairman-after-greg-abel-takes-over-as-ceo-in-2026); BRK-26 (Abel jako CEO) | gabinet z 1988, konfetti za oknem; podpis „Greg Abel” |
| Zmarł 1 grudnia 2026 w wieku 96 lat | BRK-26: „passed away peacefully today at the age of 96” (1.12.2026) | pusta scena, reflektor nad krzesłem z jego swetrem |
| „Life is like a snowball. The important thing is finding wet snow and a really long hill.” | A. Schroeder, „The Snowball” (2008): [Penguin Random House](https://www.penguinrandomhouse.com/books/162310/the-snowball-by-alice-schroeder/9780553384611/readers-guide/), [CFA Institute](https://rpc.cfainstitute.org/research/financial-analysts-journal/2009/the-snowball-warren-buffett-and-the-business) | długie zbocze zimą, śnieżka rośnie |
| Przędzalnia stała się firmą wartą bilion dolarów | [NBC News, 28.08.2024](https://www.nbcnews.com/business/business-news/buffetts-berkshire-hathaway-hits-1-trillion-market-value-first-us-comp-rcna168601) (pierwsza amerykańska firma spoza technologii z wyceną ponad 1 bln $) | kominy młyna rosną na nitkach w wieżowce |
| (C) Kupował tylko firmy, które rozumiał | [list 1996](https://www.berkshirehathaway.com/letters/1996.html): „You only have to be able to evaluate companies within your circle of competence” | ganek o zachodzie, butelki stukają |

- **Poprawki wobec popularnych wersji (fakty, nie ocena):**
  1. Uścisk dłoni ze Stantonem — w źródłach go nie ma; Stanton powiedział „Fine, we have a deal” (BRK-14). Lektor: „gave his
     word” (A) i „Fine, we have a deal” (B, C); uścisk jest tylko inscenizacją.
  2. „Furious” (filmy i opisy konkurencji) — Buffett mówi „bristled”, „irritated” (BRK-14) i „this made me mad” (CNBC-10).
     Lektor: „mad”.
  3. Przejęcie nie nastąpiło w 1964, tylko na zebraniu zarządu na początku maja 1965 (BRK-14). Lektor nie podaje daty
     przejęcia; „twenty years after the takeover” (1985) liczy od 1965.
  4. 200 mld $ to jego własny szacunek z CNBC (2010), nie rachunek. W BRK-14 inna liczba („$100 billion or so”) dotyczy innej
     decyzji: przyłączenia ubezpieczalni NICO do Berkshire zamiast do spółki partnerów. Lektor: „he later called it a
     two-hundred-billion-dollar mistake”.
  5. „October 2008” → „fall 2008”: Goldman Sachs 23.09, GE 1.10, artykuł w NYT 17.10.2008.
  6. Pakiet Coca-Coli za 1,02 mld $ — brak źródła (podawane kwoty są sprzeczne, najczęściej ok. 1,3 mld $). Lektor nie podaje kwoty.
  7. Flipper: lata 1945, 1946 albo 1947 w różnych źródłach. Lektor: „As a teenager”.
  8. „175 $ miesięcznie z gazet” i przydomek domu „Buffett's Folly” — brak pewnego źródła; nie używamy.
- **Sporne albo skrótowe → jak to mówi lektor:** 200 mld $ — w ciele filmu zawsze z atrybucją („he later called it”),
  w zapowiedzi A skrót („cost Warren Buffett two hundred billion”), atrybucja pada w 0:36; „out of spite” (A) — nasze
  streszczenie jego słów („childish behavior”, „made me mad”); „one-quarter Coca-Cola” — „liked to say” (żart); ceny śniadania
  pochodzą z 2017 — lektor mówi „Every morning” bez roku, w B stoją obok scen z 2008; wiek pani B w 1989 — źródła podają 95
  albo 96, lektor: „At ninety-five”; „the one executive working that day” — w liście „one man working on the sixth floor”,
  asystent prezesa, później prezes.
- **Inscenizacja wymyślona przez nas:** uścisk dłoni miażdżący palce, dłuto odcinające ósemkę z monety i klinik monety, który
  wpada w szparę w podłodze, a na końcu A wraca do monety; hak zza kulis ściągający prezesa; para z uszu; akcje sypiące się
  z sufitu; pies za rowerem gazeciarza; krzesło-katapulta w Chicago; kulka z flippera i piana u fryzjera; zabawkowy pociąg na
  nitce; woźny z miotłą (C 1996: woźny podaje mu klucz); kartka „$0” u Grahama; kolana stukające przy mównicy; niedopałek, którym
  się krztusi; beczka z monetami (float); niedźwiedź na ringu uciekający przed wózkiem pani B; czekoladki znikające z taśmy;
  wózek sklepowy z wieżowcami banków; stosy pieniędzy odjeżdżające za kulisy; rzucanie gazet na ganki (C); chłopiec z 1936
  stukający się butelką ze starszym sobą (C); śnieżka, która rośnie.
- **Zasady obrazu:** prawdziwe osoby (Buffett, Graham, Munger, Stanton, pani B, Abel) jako papierowe lalki z cechami (okulary,
  brwi, sweter), bez zdjęć; bez logo i firmowych krojów: Coca-Cola (butelki z czerwonym kapslem, bez napisu firmowym krojem),
  McDonald's (drive-thru bez logo), GEICO (sama nazwa teatralnymi literami, bez gekona), Forbes (okładka bez winiety),
  Washington Post (tytuł gazety zwykłymi literami). Wymowa dla lektora: GEICO = „guy-co”.
- **Do sprawdzenia przed rozpiską:** (1) transkrypcja CNBC 2010 — strona nie daje się pobrać automatycznie; „He chiseled me for
  an eighth” i „this made me mad” znamy z cytatów, a BRK-14 mówi to samo innymi słowami, więc kwestie zostają; (2) 100 $ Buffetta
  w spółce z 1956 — drugie źródło; (3) wartość Berkshire w dniu nagrania — kwestie mówią „became a trillion-dollar company”
  (prawda od 28.08.2024 bez względu na dzisiejszy kurs); gdyby lektor miał powiedzieć „is”, trzeba sprawdzić; (4) dokładne
  brzmienie „dollar bills for 40 cents” w „Superinvestors” (1984).

## 3. Szkice i opakowanie

- Szkice: `docs/filmy/warren-buffett/szkice/{a,b,c}/szkic.json` (budowa: `szkice/buduj_szkice.py`, podsumowanie i kontrole:
  `szkice/SZKICE.md`). Import do Studio: `python -m studio_core.cli szkice <id projektu> docs/filmy/warren-buffett/szkice`
  albo `POST /api/projects/{id}/sketches/import` z `{"path": "docs/filmy/warren-buffett/szkice"}` · wybór reżysera: […].

| Szkic | Długość | Ujęć | Słów | Pierwszy konflikt | Akcje przed 3:00 | Dekoracji / 2 min (min.) | Cięcie średnio | Gagi |
|---|---|---|---|---|---|---|---|---|
| A · Na złość | 7:27 | 58 | 925 | 0:11 (uścisk miażdży palce) | 8 | 10 | 2,3 s | 38 |
| B · Dom | 7:28 | 58 | 924 | 0:11 (parkiet w panice, 0:12 pękają kolumny banku) | 7 | 8 | 2,4 s | 40 |
| C · Kółko | 7:12 | 57 | 890 | 0:14 (pies rusza za rowerem) | 6 | 9 | 2,3 s | 40 |

- Zasady retencji zastosowane w szkicach (kontrole w `buduj_szkice.py`, wszystkie trzy szkice: 0 błędów, 0 uwag):
  - zapowiedź 0:00–0:06: 10 skrótów najmocniejszych akcji, lektor od 0,2 s, zdanie mieści się w zapowiedzi; żaden skrót nie
    pochodzi z haka swojego szkicu;
  - kurtyna startu 0:06–0:10 z jednym krótkim zdaniem (A „New Bedford, Massachusetts, 1964.” — bez „So how did…” i „It all
    starts…”, zakazanych w Dzienniku);
  - hak w akcji od 0:10, pytanie filmu ok. 0:46; pierwszy podpis z nazwiskiem dopiero 0:51–0:55;
  - 1:40–3:00: akcja albo zwrot co najwyżej co 18 s (C: 16 s); po 3:00 pętla albo zwrot co najwyżej co 31 s;
  - bez kurtyn aktów (Wytyczne 1.26) — pytanie aktu mówi lektor; pętle: drzwi GEICO, cola, gazeta, moneta z ósemką;
  - Gemini 3.12: pauza po kwestii 1,0 s; żaden kadr bez nowej rzeczy dłużej niż 3,5 s; ujęcia dłuższe niż 6 s mają cięcie
    na inny plan na słowie; jedna tabliczka naraz; co drugi gag bez napisu;
  - Wytyczne 1.35: ruch od pierwszej klatki, wydarzenia na słowach lektora, ostatnie co najmniej 0,7 s przed cięciem, ogon po
    kwestii najwyżej 1,3 s (pod gagiem 2,3 s), każde ujęcie to „ciąg” albo „skok” z łącznikiem; Buffett w pięciu wersjach
    wieku (W1–W5), zmiana tylko na skoku z datą;
  - tabliczki i dymki: 0,25 s na słowo + 0,8 s (litwa-1992, 30.11);
  - powtórzenia trzech słów z kwestiami innych filmów kanału (lektor i szkice ze wszystkich gałęzi): brak.
- Opakowanie — trzy pary do Test & Compare (każda obiecuje to, co pokazuje pierwsza minuta swojego szkicu; po wyborze dwie
  pozostałe pary przepiszę pod wybrany początek):

| Para | Tytuł EN | Miniatura (co na niej widać) | Co z pierwszej minuty obiecuje |
|---|---|---|---|
| 1 (A) | The Man Who Chiseled Warren Buffett | młody Warren (1964, okulary w grubych oprawkach) z bliska, wściekły, w dłoni moneta z wyciętą ósemką; czerwone dłuto, chłodne tło młyna; AN EIGHTH?! nad ramieniem | dane słowo, list na 11 3/8, dłuto i hak ściągający prezesa (0:10–0:36) |
| 2 (B) | The Richest Man on Earth Lived in a $31,500 House | siwy Warren w swetrze przed małym domem nocą, za nim świecące rezydencje; czerwona metka „$31,500” na domu; WHY HERE? nad dachem | parkiet 2008, zakupy pod prąd, powrót do domu za $31 500, śniadanie za $2.61 (0:10–0:46) |
| 3 (C) | Warren Buffett Bought Back His Childhood | siwy Warren stuka się butelką z sobą sześcioletnim na ganku; czerwona skrzynka po napojach, niebieski zmierzch; HE BOUGHT IT ALL BACK nad głowami | gazeciarz i gazeta kupiona 30 lat później, cola za 5 centów i akcje coli, zamknięte drzwi i cała GEICO (0:10–0:46) |

## 4. Pierwsze 3 minuty (po wyborze szkicu — dziś mapy tempa wszystkich trzech w `szkice/SZKICE.md`)

| Czas | Co się dzieje na scenie | Konflikt? | Kwestia EN |
|---|---|---|---|
| A 0:00–0:06 / 0:06–0:10 | zapowiedź (krosna stają, pies goni rower, krzesło-katapulta, flipper, beczka, grizzly, czekoladki, parkiet, most, śnieżka) / kurtyna | — | A grudge over one eighth of a dollar cost Warren Buffett two hundred billion. / New Bedford, Massachusetts, 1964. |
| A 0:10–0:36 | gabinet prezesa: uścisk miażdży palce, „$11.50”, list i moneta do koperty, dłuto odcina ósemkę; biuro w Omaha: para z uszu, akcje z sufitu; hak ściąga prezesa ze sceny | tak | He gave his word to sell at eleven fifty a share… / …chiseled for an eighth of a dollar… / Then he fired the man who had shaved off that eighth. |
| A 0:36–0:51 | krosna stają, szyld BERKSHIRE HATHAWAY, „$200,000,000,000”; moneta toczy się przez dziedziniec, kominy rosną w wieżowce | pytanie | …a two-hundred-billion-dollar mistake. / How does a fight over pennies become a trillion-dollar company? |
| B 0:00–0:06 / 0:06–0:10 | zapowiedź / kurtyna | — | One of the richest men on Earth never moved out of his first house. / Where did all that money go? |
| B 0:10–0:26 | parkiet 2008: kolumny banku pękają, maklerzy się tratują; siwy Warren z wózkiem pod prąd, do wózka spadają wieżowce banków | tak | Fall 2008. Banks are collapsing… / One old man from Omaha did the opposite… |
| B 0:26–0:55 | stary sedan, skromny dom wśród rezydencji, „$31,500”; drive-thru „$2.61” / „$3.17”; stosy pieniędzy odjeżdżają za kulisy, „WHY?” | pytanie | Then he drove home… / Every morning, the stock market picked his breakfast… / …Why? |
| C 0:00–0:06 / 0:06–0:10 | zapowiedź / kurtyna | — | Warren Buffett spent his life buying back the things he loved when he was young. / What would you buy back? |
| C 0:10–0:46 | ulica o świcie: chłopiec na rowerze, pies za nim, gazeta łukiem na ganek; redakcja 1973; cola za 5 centów → ta sama butelka w 1988; pięść w zamknięte drzwi GEICO → te same drzwi otwarte | tak (pies) | Washington, 1943. Before dawn, a boy of thirteen races his bike… / Thirty years on… / At six… / And at twenty… |
| C 0:46–0:53 | ganek o zachodzie: siwy Warren na huśtawce, zza huśtawki wychodzi chłopiec z 1936 z butelką | pytanie | Why would a man who could buy anything keep buying back his own past? |

- W 0:06–0:30 żaden szkic nie przedstawia postaci podpisami ani nie objaśnia pojęć: pierwszy podpis „Warren Buffett” A 0:51,
  B 0:55, C 0:53. Akt I zaczyna się od działania (A i B: sześciolatek sprzedaje colę; C: jedenastolatek kupuje pierwsze trzy akcje).

## 5. Scenografia

| Sceneria | Podejście 1 | Podejście 2 | Podejście 3 |
|---|---|---|---|
| Omaha, dzieciństwo | ulica przed sklepem dziadka w upale 1936 | biuro maklerskie 1942 z kredową tablicą kursów | ganek z huśtawką o zachodzie (C) |
| Waszyngton 1943–1951 | ulica szeregowych domów o świcie, kopuła Kapitolu | kuchnia przy lampie | zakład fryzjerski z flipperem |
| Uczelnie | pokój rozmów w Chicago 1950 | sala wykładowa Columbii | gabinet Grahama na Wall Street |
| GEICO i gazeta | drzwi GEICO w zimową sobotę 1951, biuro na szóstym piętrze | te same drzwi w słońcu 1996 | redakcja i drukarnia gazety 1973 |
| Omaha, początki | sala kursu przemawiania | salon 1956 ze stołem kopert | małe biuro 1952–1964 ze szparą na listy |
| Dom przy Farnam Street | 1958, dzień | 2008, noc wśród rezydencji | 2026, zimowy zmierzch |
| Przędzalnia w New Bedford | fabryka z zewnątrz (1962, jesień 1967) | gabinet prezesa 1964 z oknem na halę | pusta hala 1985 |
| Firmy Berkshire | biuro ubezpieczalni z beczką | stolik w restauracji w Omaha | fabryka czekoladek |
| Pani B | hala sklepu meblowego | ring (wyobrażenie z listu) | ulica z dwoma sklepami naprzeciw |
| Gabinet w Omaha | 1988 z tickerem | 2006, zima za oknem | 1.01.2026, konfetti za oknem |
| Pojedyncze | hala zgromadzenia pełna i pusta; parkiet 2008; drive-thru o poranku; pusta scena teatru; długie zbocze zimą | | |

- Dekoracji na każde 2 minuty: najmniej 8–10 (szkice) · wszystkie własne, z poprzedniego filmu tylko silnik (Wytyczne 1.33) ·
  ruch od pierwszej klatki w każdej dekoracji opisany w `szkice/SZKICE.md`.
- Buffett w pięciu wersjach: W1 chłopiec 6–16 lat, W2 student 19–20, W3 młody inwestor 21–34, W4 dojrzały 37–62, W5 starszy pan
  65–96; zmiana wieku tylko na skoku z datą albo za zasłoną.

## 6–8. Produkcja, kontrole, publikacja

- Rozpiska `dane.py` · księga · ciągłość: […] (po wyborze szkicu)
- Lektor (klon, Whisper): […] · dźwięk: rodzaj do ustalenia z reżyserem (propozycja: Ameryka lat 30.–60., ragtime i jazz,
  stukot krosien, ticker giełdowy) → próbka do zgody: […]
- `kontrola_filmu.py warren-buffett --studio --podglad`: […] błędów ([data]) · Gotowość filmu: […]
- Tury markerów: […] · render końcowy (reżyser): […]
- `PUBLIKACJA.md`: tytuł, opis z rozdziałami, napisy EN i PL, przypięty komentarz, Shortsy: […]
- Publikacja: [data, godzina] · reklama: [nie / od … — przy ≥ 60 % w 30 s z ruchu organicznego]

## 9. Prognoza w ciemno ([data] — przed statystykami, później jej nie poprawiamy)

- […]

## 10. Wyniki

| Odczyt | 48 h | 7 dni | 28 dni |
|---|---|---|---|
| Wyświetlenia miniatury / CTR | […] | […] | […] |
| Wyświetlenia: z miniatur / reklama / Shortsy / zewnętrzne | […] | […] | […] |
| Średni czas / procent obejrzenia (organiczny) | […] | […] | […] |
| Zostaje w 6 / 15 / 30 / 60 s / 3 min | […] | […] | […] |
| Sekunda wyraźnego spadku (co wtedy na ekranie) | […] | […] | […] |
| Subskrypcje / udostępnienia / komentarze | […] | […] | […] |
