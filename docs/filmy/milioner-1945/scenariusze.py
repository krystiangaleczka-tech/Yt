"""Trzy scenariusze filmu „The Weirdest Way to Get Rich in 1945” do wyboru przez reżysera (31.12.2026).

python3 scenariusze.py → kontrola retencji każdego (scripts/kontrola_retencji.py) i plik SCENARIUSZE.md.
Wiersz: klucz | łącznik (A = ale, D = dlatego) | stawka (!) i pauza (p = puenta, c = cisza), f = inscenizacja | obraz (PL) | lektor (EN)
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / "scripts"))

A = """
# Hak
zap_idea | | | Seria skrótów po sekundzie: tłum, plusk w kuli, wybuch kieszeni, bombowiec, karabiny. | People don't buy the best thing. They buy the thing they can't stop talking about.
tlum | | ! | Świt pod domem towarowym Gimbels. Papierowy tłum napiera na drzwi, policjanci trzymają się za ręce jak łańcuch wycinanek. | New York, half past nine in the morning. Five thousand people are pushing at the doors of a department store, and the police have sent fifty extra men.
poco | D | | Drzwi pękają, tłum mija chleb, pończochy i lodówki, hamuje przy jednej ladzie. | They're not here for food, or for nylons. They're here for a pen. One pen, for more than two hundred dollars in today's money.
niedziala | A | ! | Zbliżenie: długopis robi kleksa, przerywa, gubi kulkę. Bohater szybko chowa go za plecy. | But the pen leaks. It skips. Sometimes it won't write at all. And the man who made it has been in the pen business for four months.
pytanie | D | c | Bohater w okularach uśmiecha się do kamery, za nim rośnie góra banknotów. | So how does a pen that barely works make half a million dollars in thirty days?
# 1. Trzy razy zero
opony | A | ! | Młody Milton sprzedaje opony z łatami, cylinder na głowie. Cylinder spada razem z wykresem giełdy. | But Milton Reynolds is used to strange numbers. He made his first million by the age of twenty-six, on second-rate tires. By thirty, the stock market had taken it all.
huragan | D | ! | Floryda: barki wiozą domy w częściach, huragan z papierowych spiral zabiera konwój. | So he tried Florida, and got rich again, shipping houses in pieces by barge. Until a hurricane took one of the convoys, and the fortune with it.
krach | A | !p | Rok 1929: trzeci cylinder leży na ulicy obok dwóch poprzednich. | But he climbed back once more, just in time for the crash of 1929. Three fortunes made. Three fortunes gone.
lekcja | D | | Milton zbiera cylindry i zagląda przez szybę do zakurzonej drukarni: maszyna do szyldów. | So he learned one thing the hard way. Getting in is easy. The trick is knowing when to get out.
sklep | A | | Buenos Aires, słońce, sklep papierniczy. Milton pisze na dłoni, na ladzie, na sprzedawcy. | But then, in the summer of 1945, in a shop in Buenos Aires, he picks up a pen with a tiny ball where the nib should be.
biro | D | ! | Pracownia wynalazcy. László Bíró rozkłada ręce i pokazuje umowę z wielką pieczęcią SOLD. | He goes straight to the inventor, László Bíró, who tells him politely that he's too late. The American rights belong to a giant called Eversharp.
kieszen | A | p | Samolot na nitkach nad mapą. Kieszeń Miltona świeci. | But Milton flies home with several of those pens anyway, and the feeling that he's carrying a million dollars in his breast pocket.
# 2. Najgłupsze zdanie świata
biblioteka | D | | Biblioteka patentów po sufit. Z szuflady wylatuje kurz i kartka z 1888 roku. | His first stop in Chicago is a patent library. The ball itself? Patented back in 1888, and long expired. Only the clever way of feeding the ink is protected.
grawitacja | D | p | Milton puszcza jabłko na głowę inżyniera. Obaj patrzą na długopis. | So he needs a method nobody can own. He picks gravity.
zegar | A | ! | Kalendarz gubi kartki, za oknem już ubierają choinkę. Milton śpi na siedząco. | But the war has just ended, and Christmas is coming. If he misses it, he's sure the pen is worthless. He cuts his sleep to three hours a night.
bar | A | | Deszczowy bar, mokra gazeta, Milton rysuje kółka z nudów i nagle zamiera. | But it still isn't special. Until one rainy evening, in a bar, he notices that he's writing on a soaking wet newspaper.
miska | D | | Miska z wodą, kartka na dnie, kreska. Rybka patrzy. | So he puts a sheet of paper at the bottom of a basin of water, and draws a line. The line stays.
poco_woda | A | p | Cisza. Barman, kot i rybka patrzą na niego jak na wariata. | But who on earth needs to write under water? Nobody. And that was the whole point.
cytat | D | | Plotka biegnie przez miasto jak domino: ucho, telefon, fryzjer, taksówka. | He wanted people to tell each other how ridiculous it was to boast about. Because while they were laughing, they were talking about his pen.
gimbels | D | ! | Gabinet w Gimbels. Zamówienie na 2500. Przy stoliku obok szef Eversharp łamie widelec. | So Gimbels orders twenty-five hundred. And Eversharp hears about it.
straus | A | ! | Klub nocny, groźba szeptem. Dyrektor Gimbels wyciąga pióro i dopisuje zera. | But the threat backfires. The way Reynolds told it, Eversharp's boss warned the store about a lawsuit, and the store raised its order to fifty thousand.
siedemdziesiat | A | ! | Pusta hala. Trzysta osób przy stołach, jeden malutki stosik długopisów. | But there's a problem. Milton has one pen, no factory, and twenty-three days. On day one, three hundred workers make seventy pens.
# 3. Gorączka
dzien1 | A | | Nasze ujęcie: kula z wodą, śmiech, banknoty w górę, licznik. | But the doors open on time. By the evening, ten thousand pens are gone. The store is selling them between the umbrellas and the silver.
polowa | D | | Szyld PROFIT dobija do 541 000. Światło gaśnie na jego uśmiechu. | So that's half of the answer. Thirty days, five hundred and forty-one thousand dollars, after taxes, from a joke about water. The other half is messier.
papier | D | | Worki z listami po sufit. Prasa drukarska wypluwa certyfikaty. | The orders keep coming, faster than the pens. So Milton starts selling paper: numbered certificates for pens that don't exist yet.
zlodzieje | D | ! | Robotnicy wychodzą z hali bardzo sztywni, w każdej nogawce długopisy. | And money that fast attracts company. Three quarters of a million dollars' worth of pens walk out of his own factory.
bombel | A | !p | Elegant w garniturze, w kieszeni rośnie bąbel. Plop. | But now people are actually using them. In a warm jacket pocket the ink rises, makes a bubble, and quietly explodes.
pralnia | D | ! | Góra poplamionych koszul przychodzi pocztą. Milton płaci i kłania się każdej. | So they mail him their cleaning bills, and then the shirts. He pays. A man with a ruined shirt talks to everybody.
wymiany | D | ! | Licznik zwrotów kręci się obok licznika zysku. | In eight months he replaces a hundred and four thousand, six hundred and forty-three faulty pens.
banki | A | !p | Bankier odbija podpis kciukiem i mdleje. Obok kolejka po długopisy się wydłuża. | But when the banks warn that a signature can be lifted with a thumb, sales go up. People want to see the pen that made a bank that angry.
# 4. Kiedy wyjść
konkurencja | A | ! | Jak grzyby wyrastają stoiska: sto kul z wodą, sto rybek. | But a joke only works once. By the next Christmas, about a hundred companies are making ball pens, some for less than three dollars.
wojna | D | ! | Macy's i Gimbels po dwóch stronach ulicy strzelają do siebie cenami z procy. | So Macy's and Gimbels go to war across the street. In one day the prices change five times, all the way down to eighty-four cents.
bombowiec | D | | Milton wciska się do kabiny bombowca tyłem, z garścią długopisów. | Milton needs a bigger story. So he buys a bomber, climbs in behind the pilot, and helps break Howard Hughes's record around the world.
gora | D | ! | Chiny, mgła, papierowe góry. Samolot otoczony żołnierzami. | And when that isn't enough, he goes to China to find a mountain taller than Everest. His plane ends up surrounded by men with machine guns.
rzut | D | !p | Złote długopisy lecą z drzwi, żołnierze nurkują, śmigła ruszają. | So he offers them free pens, throws out handfuls of gold-plated ones, slams the door, and takes off while they're picking them up.
dom | A | ! | Chicago, jesień. Na wystawie jego długopis za 39 centów. Obok trzy stare cylindry. | But at home, his newest pen sells for thirty-nine cents. He's stood here before. Three times.
wyjscie | D | p | Milton gasi światło w hali i sam zdejmuje cylinder, zanim spadnie. | This time he doesn't wait for the crash. He tells his staff there's no tradition to carry on, and walks out of the pen business with the money.
odpowiedz | D | | Naprawiony, idealny długopis leży samotnie na ladzie. | By the time they got the bugs out of the pen, he said, it was time to get out of the pen business. The pen was never the product. The story was.
klamra | D | c | Miska z wodą, kartka z kreską, rybka. Światło gaśnie powoli. | At the bottom of a basin there's a sheet of paper with one line on it. Nobody ever needed to write there. And here you are, listening to a story about it.
"""

B = """
# Hak
zap_idea | | | Skróty: ławka w śniegu gazet, plusk, licznik, wybuch kieszeni, karabiny, kanapa. | One strange idea can make you rich, but only walking away in time keeps you rich.
budzisz | | f | Bohater w bluzie zasypia na kanapie. Kanapa składa się jak książka pop-up i zostaje ławka w Nowym Jorku. | You fall asleep on your couch. You wake up on a bench in New York. It's 1945, and you have exactly twelve dollars and fifty cents.
policjant | A | !f | Telefon bez zasięgu, karta wygięta. Policjant ogląda limonkową koszulkę przez lupę. | But your phone is a black mirror, your bank card is a piece of plastic, and a policeman would like to know why you're dressed like that.
lista | D | !f | Ucieka zaułkiem i pisze na murze listę: INTERNET, BITCOIN, SNEAKERS. Skreśla po kolei. | So you run, and list everything you know about the future. None of it will buy you dinner.
kieszen | A | f | Z kieszeni bluzy wypada tani długopis z banku. Gazeciarz odskakuje. | But in your pocket there's a free pen from your bank. And nobody here has ever seen one.
pytanie | D | c | Długopis rośnie na ladzie jak pomnik. Zjeżdża szyld PROFIT $0. | So here's the question. Can the cheapest thing you own make you a millionaire before spring?
zasada | D | | Wielka pieczątka TRUE wali w kadr, bohater podskakuje. W rogu portrecik Miltona Reynoldsa. | And here's the rule. Every trick you're about to pull really happened. When you see this stamp, a man named Milton Reynolds did it first.
# 1. Jedna rzecz, która działa
rozbiera | A | f | Pokój w hotelu. Rozkręca długopis, kulka ucieka po podłodze przez całe miasto. | But you can't sell one pen. You need thousands. So you take it apart, and you find a tiny ball, thick ink, and nothing else.
evers | A | ! | Biblioteka patentów. Olbrzym EVERSHARP siada na półce. | But somebody owns it. The ball was patented in 1888 and that's expired. The clever ink feed isn't, and the rights belong to a giant called Eversharp.
grawitacja | D | p | Jabłko, głowa, olśnienie. Pieczątka TRUE. | So you do what Reynolds did, and let gravity push the ink down. Nobody owns gravity.
kleks | A | ! | Pierwszy egzemplarz: pisze tylko trzymany pionowo, jak świeczka. Kleks na suficie. | But your first pen leaks. It skips. It only writes if you hold it straight up, like a candle.
pietnascie | D | ! | Liczy na palcach. Z kieszeni wypada ostatnie 12 dolarów i 50 centów. | And each one costs eighty cents to make, so your entire fortune buys fifteen of them.
bar | A | | Bar w deszczu, mokra gazeta, bohater rysuje rybkę. | But then you're sitting in a bar, it's pouring outside, your newspaper is soaked through, and the pen is still writing.
hifish | D | | Nasze ujęcie: ręka w kuli z wodą, HI FISH, rybka: ?! | So you put a sheet of paper in a bowl of water, and you say hello to a fish.
smiech | A | | HA! HA! HA! Cały bar leży ze śmiechu. | But everybody laughs at you. Who on earth needs to write under water?
dlaczego | D | p | Śmiejący się biegną opowiedzieć to dalej, plotka idzie jak domino przez miasto. | And that's exactly why it works. While they're telling each other how ridiculous it is, they're telling each other about your pen.
# 2. Dwadzieścia trzy dni
cena | D | ! | Gabinet w Gimbels: ogromne biurko, malutki bohater, jeden długopis. | So you walk into the biggest shop you can find, with one pen and a straight face, and you don't ask for one dollar. You ask for twelve fifty.
zamowienie | A | ! | Dyrektor milczy. Podpisuje. Dopisuje zero, potem drugie. | But they don't throw you out. They order twenty-five hundred. And when Eversharp starts talking about lawyers, they order fifty thousand.
siedemdziesiat | A | ! | Pusta hala, trzystu obcych ludzi, stosik wielkości kanapki. | But you still have one pen, no factory, and twenty-three days. You hire three hundred people. On the first day they make seventy pens.
sen | D | !f | Kartki kalendarza lecą jak śnieg. Bohater śpi na taśmie i jedzie z długopisami. | At this speed you'll be done in two years. So you sleep three hours a night, and you stop counting the coffee.
drzwi | A | ! | Świt. Za szybą pięć tysięcy twarzy. Bohater przełyka ślinę. | But then it's the twenty-ninth of October. Five thousand people are outside, fifty extra policemen are holding them back, and you're the one with the key.
dziesiec | D | | Drzwi pękają. Banknoty, długopisy, cylinder spada na głowę. | By the evening, ten thousand pens are gone.
polowa | D | p | Licznik staje na 541 000, DAY 30. Bohater w cylindrze, za nim cień dwa razy większy. | In thirty days you make five hundred and forty-one thousand dollars. You're halfway to a million. And this is where the story stops being about a pen, and starts being about you.
# 3. Nikt nie kończy na milionie
certyfikat | A | ! | Lada pusta, tłum dalej stoi. Bohater wyciąga drukarkę. | But you've run out of pens, and the crowd hasn't run out of money. So you sell them numbered pieces of paper that promise a pen.
milion | D | | Fanfara, licznik przebija 1 558 607. Obok zjeżdża z góry drugi szyld: EXIT, z klamką. | By February the counter rolls past one and a half million. You've done it. There's the door. You could walk out right now.
kusi | A | !p | Dłoń na klamce. Dłoń puszcza klamkę. | But nobody walks out at one and a half million.
wybuch | D | ! | Teatr, garnitury, kieszenie robią plop, plop, plop. | And so you're still there when the ink starts warming up in jacket pockets all over the country, makes a bubble, and explodes.
pralnia | D | ! | Koszule przychodzą pocztą i siadają w poczekalni jak klienci. | The shirts arrive by mail, with the cleaning bills pinned to them. You pay every one, and you replace more than a hundred thousand pens.
bank | A | ! | Bankier grozi palcem, palec jest niebieski. | But then the banks tell people not to sign anything with your pen, because the signature comes off on a thumb.
czek | D | | Plaża w Miami, taca z wodą, fotoreporterzy. Czek ląduje w sejfie. TRUE. | So you call the newspapers, sign a check for a hundred thousand dollars under water, and lock it in a vault for a year. That stamp is real.
garaze | A | ! | Samochody wyjeżdżają z garaży, wjeżdżają taśmy. Sto kul, sto rybek. | But while you're posing for photographs, a hundred other companies start making pens. Some of them in garages.
osiemdziesiat | D | ! | Dwa domy towarowe strzelają do siebie cenami. Gwiazda $12.50 topnieje. | The price falls to three dollars, then to one. Then two shops go to war, and in a single day it hits eighty-four cents. The door is still there. It's getting smaller.
# 4. Drzwi
bombowiec | A | ! | Szyld EXIT mruga. Bohater odwraca się od niego i wsiada do bombowca. | But you don't look at the door. You buy a bomber, squeeze in behind the pilot, and fly around the world faster than Howard Hughes.
prezydent | A | | Uścisk dłoni w Białym Domu, konfetti. Konfetti opada na przecenę. | And the President shakes your hand. But the next morning, your new pen still costs ninety-eight cents.
gora | D | ! | Chiny, mgła, bohater w za dużej czapce pilota szuka góry na mapie do góry nogami. | So you go bigger. You fly to China, to look for a mountain taller than Everest.
karabiny | A | ! | Żołnierze wokół samolotu. Bohater podnosi ręce, z rękawów sypią się długopisy. | But the authorities are not amused. There are soldiers with machine guns around your plane, and you're fairly sure you're about to be shot.
rzut | D | p | Złote długopisy w powietrzu, trzask drzwi, start. TRUE. | So you throw them the only thing you have left. Gold-plated pens. They dive, you slam the door, and you're in the air.
chmury | D | !f | Cisza nad chmurami. W szybie odbija się cylinder, który jest już tylko z papieru. | And up there, with empty pockets, you finally see it. You've been running after a joke that stopped being funny a long time ago.
stop | D | | Wystawa: 39 centów. Szyld EXIT wielkości dziurki od klucza. Bohater klęka i przez nią przechodzi. | At home your newest pen sells for thirty-nine cents. So you do the strangest thing a rich person can do. You stop.
reynolds | D | p | Trzy stare cylindry na wieszaku, czwarty trafia w ręce. Pieczątka TRUE, najcichsza w filmie. | Milton Reynolds did too. He had already lost three fortunes by staying too long. This time he closed the factory, and kept the money.
kanapa | A | f | Ławka rozkłada się z powrotem w kanapę. Na bluzie niebieski kleks. | But then you wake up on your own couch, with ink on your hoodie, and twelve dollars and fifty cents in your pocket.
klamra | D | cf | Bierze do ręki długopis z banku. Na stole stoi kula, rybka patrzy: ?! | You reach for the cheapest thing you own. And this time, you look at it a little longer.
"""

C = """
# Hak
zap_idea | | | Trzy sylwetki przy jednym długopisie; każda ciągnie w swoją stronę. | The world doesn't pay the one who is right first. It pays the one who shows up first.
lada | | ! | Sklep w Buenos Aires, światło jak w filmie o napadzie. Mężczyzna w okularach próbuje pióra, kieszeń puchnie. | A man in glasses leans over a counter in Buenos Aires, tries a new kind of pen, and leaves with several of them in his pocket. It's perfectly legal. It's going to look like a robbery.
trzech | A | ! | Podział kadru: wynalazca nad kleksem, prezes nad umową, gość w okularach nad mapą. | But the man who invented that pen lives in the same city. And a company in America has just signed for the rights to it.
pytanie | D | c | Trzy krzesła, jeden długopis pod reflektorem. Gaśnie światło nad jednym z krzeseł. | So there's one who invented it, one who bought it, and one who only saw it. Which of them gets rich?
# 1. Ten, który miał rację
korekta | D | | Budapeszt, redakcja. Stalówka drapie, pryska, pęka. Dziesiąta w koszu. | The first one is László Bíró. He's been a painter, a sculptor, a hypnotist and a journalist, and as a proofreader he keeps destroying one fountain pen after another.
kulka | D | | Kulka toczy się po mokrym asfalcie i zostawia ślad. Bíró klęka na środku ulicy. | So he takes the nib away, puts a tiny ball in its place, and fills the pen with ink as thick as jelly.
ucieczka | A | ! | Peron nocą. Jedna walizka, w walizce rysunki. Bez gagów. | But it's 1938, and Hungary is passing laws against its Jews. He has to leave everything, and start again on the other side of the ocean.
udzialy | D | ! | Bíró odcina po kawałku kartkę z napisem MINE i podaje ją przez stół. Kartka robi się znaczkiem. | In Argentina the pen finally works. But inventing costs money, and Bíró is no salesman. Piece by piece, the rights begin to leave his hands.
# 2. Ten, który zapłacił
straus | D | | Chicago, marmur. Martin Straus, prezes Eversharp, i złoty komplet piór na poduszce. | In America they land with the second man. Martin Straus runs Eversharp, and he has just sold fifty thousand gold pen sets at a hundred and twenty-five dollars each.
porzadnie | D | | Umowy, inżynierowie, billboard MIRACLE PEN IS COMING. | He does everything properly. Contracts, engineers, and an expensive campaign to tell the country that a miracle pen is coming.
wady | A | ! | Cud na stole laboratoryjnym: kleks, przerwa, kleks. Zegar na ścianie rośnie. | But the miracle skips, sticks and leaks. The engineers ask for more time. And Straus gives it to them.
milton | A | ! | Gość w okularach (nasz bohater) wysiada z samolotu i patrzy na wystawy: puste półki, choinki. | But time is just what the third man was hoping for. Milton Reynolds has made three fortunes and lost three fortunes. He knows nothing about pens. He knows everything about Christmas.
odmowa | A | ! | Wspomnienie: Bíró odprowadza go do drzwi, bardzo uprzejmie. | But he can't simply copy it. He'd already asked Bíró for the rights, and the answer was friendly and final. Sold.
biblioteka | D | | Biblioteka patentów. Milton dmucha w kurz: rok 1888. | So he goes to a library, and finds that the ball was patented in 1888. It belongs to everyone now. Only the way the ink reaches it is protected.
grawitacja | D | p | Milton wyrywa z długopisu mądrą część i wyrzuca przez okno. Kapie. | So he throws the clever part away and lets gravity do the work. It isn't a better pen. But he's sure nobody can sue him for it.
# 3. Ten, który zdążył
woda | D | | Bar, mokra gazeta, miska. Rybka patrzy. | And because it isn't better, he needs people to talk about something else. So he tells them it writes under water.
smieszne | A | p | HA! HA! Plotka jak domino obiega miasto i wraca z portfelami. | But that's a ridiculous thing to boast about. He knows. He's counting on people telling each other so.
wyscig | D | ! | Tor wyścigowy: Straus w limuzynie z szoferem, Milton na hulajnodze. | Now it's a race. Eversharp has the patent, the factory and the name. Reynolds has one working pen, and an order for fifty thousand.
siedemdziesiat | A | ! | Trzysta osób, siedemdziesiąt długopisów, choinka za oknem. | But he starts anyway. First day of production, seventy pens. Twenty-three days to go.
tlum | D | ! | Świt na 32. Ulicy. Tłum rusza. W tle inżynierowie Eversharp ostrzą ołówki. | And while Eversharp's engineers are still at their drawing boards, five thousand people are pushing at the doors of Gimbels.
reklama | D | p | Klient z długopisem Miltona stoi pod billboardem Strausa. | Ten thousand pens in a single day. The campaign that warmed up the crowd was paid for by Eversharp.
polowa | A | | Trzy krzesła: na jednym góra pieniędzy, na drugim rysunek, na trzecim znaczek. | After one month, the man who only saw the pen has made five hundred and forty-one thousand dollars. But the pen isn't finished with any of them.
# 4. Rachunek
pozwy | D | ! | Adwokaci biegną ku sobie z workami po milionie i mijają się. Fotoreporterzy klaszczą. | First come the lawyers. A million-dollar lawsuit one way, a million-dollar lawsuit back. Nothing ever comes of either, except publicity.
premiera | A | ! | Straus odsłania swoje cudo za 15 dolarów. Po drugiej stronie ulicy Milton wypuszcza baletnice. | But at last Eversharp launches its pen, at fifteen dollars. And on the very same day, Reynolds brings out a new one. With ballet dancers.
zlodzieje | D | ! | Robotnicy Miltona wychodzą z hali bardzo sztywni. | By now his pens are so famous that his own workers carry them home. Three quarters of a million dollars' worth.
wybuch | A | ! | Kieszenie robią plop. Koszule idą do Miltona gęsiego. | But his old ones are exploding in people's pockets. He has to replace more than a hundred thousand of them.
garaze | A | ! | Samochody na ulicy, w garażach taśmy. Sto małych Miltonów. | But everybody has seen him get away with it. So people park their cars in the street, and turn their garages into pen factories.
pat | A | !p | Straus z pozwem w ręku: przed nim tłum podróbek, a za tłumem macha Milton. | And Straus is trapped. He'd love to sue them. But if he wins, he clears the field for Reynolds.
cena | D | ! | Ceny spadają po schodach: 15, 12.50, 3, 1, 0.84. | So the price falls down the stairs. Fifteen dollars, three dollars, one dollar. On one wild day, eighty-four cents.
strata | D | !p | Marmur pęka. Straus sam zdejmuje tabliczkę z drzwi. | And the company that did everything properly loses more than three million dollars in a year. Straus gives up his chair.
bombowiec | A | | Milton macha z bombowca, z kabiny sypią się długopisy. | But where's the man in glasses? In a converted bomber, breaking the record around the world, and giving away pens. He knows the party's almost over.
wyjscie | D | | Ostatnie 39 centów na wystawie. Milton gasi światło i idzie z walizką. | His newest one sells for thirty-nine cents. So he tells his staff there's no tradition to carry on, closes the door, and keeps the money.
odpowiedz | D | p | Światło na środkowym krześle. Dwa pozostałe w cieniu. | So that's who got rich. Not the one who was right. The one who was there before Christmas.
# Klamra
co_z_biro | A | ! | Buenos Aires, warsztat. Bíró, starszy, dalej coś wymyśla. Bez gagów. | But what about the man at the beginning? László Bíró hardly profited from the pen that changed the world.
bic | D | ! | Paryż: Marcel Bich i przezroczysty długopis. Rząd długopisów owija się wokół globu. | Instead, a Frenchman named Marcel Bich made it simple, cheap and see-through, and his company has sold more than a hundred billion of them.
imie | A | | Dziecko w szkole w Londynie podnosi rękę: „Can I borrow a biro?” Kalendarz: 29 września. | But in Britain nobody asks for a Reynolds. They ask for a biro. And every year, on his birthday, Argentina celebrates Inventors' Day.
koniec | D | c | Trzy krzesła. Na jednym pieniądze, na drugim nic, na trzecim zostaje podpis: Bíró. | The money went to the man who showed up first. The name stayed with the man who was right.
"""

FILMY = {
    "A": dict(tekst=A, tytul="The Pen That Barely Worked and Made a Fortune", podt="Komedia łotrzykowska: jeden człowiek, trzy bankructwa, jeden żart",
              idea="Ludzie nie kupują najlepszej rzeczy, tylko tę, o której nie mogą przestać mówić.",
              streszcz="Twój bohater gra Miltona Reynoldsa, prawdziwego sprzedawcę, który trzy razy dorobił się majątku i trzy razy go stracił. Podpatruje długopis w Argentynie, robi "
              "gorszy, ale legalny, i wymyśla najgłupsze hasło świata: „pisze pod wodą”. Zarabia fortunę, długopisy wybuchają ludziom w kieszeniach, a on ucieka do przodu: bombowcem dookoła "
              "świata i po górę wyższą od Everestu. Tym razem wychodzi z interesu, zanim wszystko runie.",
              plus="Najwięcej gagów i zwrotów, wszystko jest prawdą.", minus="Najbliżej klasycznej biografii, więc najmniej podobny do filmu z linku.",
              makro=("pytanie", "odpowiedz", "Jak długopis, który ledwo działa, zarobił pół miliona w 30 dni?"), obietnica="polowa", proby=["grawitacja", "bombel", "dom"], dowod="klamra",
              petle=[("lekcja", "wyjscie", "Czy tym razem wyjdzie na czas?"), ("biro", "straus", "Czy Eversharp go zatrzyma?"), ("zegar", "dzien1", "Czy zdąży przed świętami?"),
                     ("polowa", "banki", "Co jest tą brzydszą połową?"), ("konkurencja", "dom", "Czy przebije własny żart?")]),
    "B": dict(tekst=B, tytul="You Wake Up in 1945 With $12.50", podt="Gra w bogacenie się: Ty lądujesz w 1945 roku i powtarzasz prawdziwe sztuczki",
              idea="Jeden dziwny pomysł może dać ci majątek, ale zatrzyma go tylko ten, kto umie odejść na czas.",
              streszcz="Bohater w bluzie zasypia na kanapie i budzi się na ławce w Nowym Jorku 1945 roku. Ma 12 dolarów i 50 centów oraz darmowy długopis z banku, jakiego nikt tam nie widział. Lektor mówi do "
              "widza „ty”. Każda sztuczka zdarzyła się naprawdę i dostaje pieczątkę TRUE. Od pierwszego miliona w kadrze wiszą drzwi EXIT, które z każdą sceną się kurczą: czy wyjdzie, zanim znikną?",
              plus="Najbliżej filmu z linku i Twojego pierwszego pomysłu. Nasze gotowe ujęcie wchodzi bez zmian. Licznik i kurczące się drzwi trzymają napięcie przez cały film.",
              minus="Miesza zmyślenie z faktami, więc pieczątka TRUE musi być żelaznie pilnowana.",
              makro=("pytanie", "reynolds", "Czy najtańsza rzecz, jaką masz, zrobi z ciebie milionera (i co wtedy)?"), obietnica="polowa", proby=["pietnascie", "smiech", "kusi", "bombowiec"], dowod="reynolds",
              petle=[("zasada", "hifish", "Jaki trik sprzeda zwykły długopis?"), ("evers", "zamowienie", "Czy olbrzym go pozwie?"), ("cena", "dziesiec", "Czy zdąży w 23 dni?"),
                     ("dziesiec", "milion", "Czy dobije do miliona?"), ("milion", "stop", "Czy przejdzie przez drzwi EXIT?"), ("bank", "prezydent", "Czy rozgłos uratuje kiepski długopis?"), ("gora", "rzut", "Czy wyjdzie z tego żywy?")]),
    "C": dict(tekst=C, tytul="Three Men, One Pen. Who Got Rich?", podt="Pojedynek jak film o napadzie: ten, który wymyślił, ten, który kupił, i ten, który tylko zobaczył",
              idea="Świat nie płaci temu, kto pierwszy miał rację, tylko temu, kto pierwszy się zjawił.",
              streszcz="Trzech ludzi chce tego samego długopisu. Wynalazca László Bíró ucieka z Węgier i traci prawa po kawałku. Prezes Eversharp robi wszystko porządnie i za wolno. Twój bohater jako Milton "
              "Reynolds tylko zobaczył go w sklepie, ale zdążył przed świętami. Najpierw kibicujesz cwaniakowi, a na końcu okazuje się, że pieniądze wziął jeden, a imię zostało innemu.",
              plus="Najmocniejsze zakończenie i najwięcej emocji, jasne pytanie do tytułu i miniatury.", minus="Twój bohater jest jednym z trzech, a nie zawsze w centrum. Najwięcej nowych lalek i miejsc.",
              makro=("pytanie", "odpowiedz", "Który z trzech się wzbogaci?"), obietnica="polowa", proby=["grawitacja", "siedemdziesiat", "wybuch"], dowod="koniec",
              petle=[("udzialy", "co_z_biro", "Co zostanie wynalazcy?"), ("porzadnie", "strata", "Czy porządna firma wygra?"), ("milton", "tlum", "Czy cwaniak zdąży przed świętami?"),
                     ("wyscig", "premiera", "Kiedy ruszy olbrzym?"), ("polowa", "wyjscie", "Kto zapłaci rachunek?"), ("cena", "imie", "Czyj to w końcu długopis?")]),
}


class Rozpiska:
    """Scenariusz w postaci, którą czyta scripts/kontrola_retencji.py (długości z liczby słów, 2,6 słowa/s)."""
    HAK = ()

    def __init__(self, f):
        self.f, self.w, akt = f, [], ""
        for ln in f["tekst"].strip().splitlines():
            if ln.startswith("#"):
                akt = ln[1:].strip()
                continue
            p = [x.strip() for x in ln.split("|")]
            assert len(p) == 5, ln
            self.w.append((akt, *p))
        self.txt = {r[1]: r[5] for r in self.w}
        assert len(self.txt) == len(self.w), "powtórzony klucz"
        self.RETENCJA = dict(idea=dict(zdanie=f["idea"], proby=f["proby"], dowod=f["dowod"], otwarcie="zap_idea", en=self.txt["zap_idea"]), makro=f["makro"], petle=f["petle"], obietnica=f["obietnica"],
                             lacznik={r[1]: {"A": "ale", "D": "dlatego"}[r[2]] for r in self.w if r[2]}, stawka=[r[1] for r in self.w if "!" in r[3]],
                             puenta={r[1] for r in self.w if "p" in r[3]}, cisza={r[1] for r in self.w if "c" in r[3]})

    def _mowa(self, k):
        return len(re.findall(r"[\w'’-]+", self.txt[k])) / 2.6

    def ujecia(self):
        return [(a, "", k, "", "", self._mowa(k) + (1.8 if "c" in fl else 1.0 if "p" in fl else 0.65), "", k) for a, k, _l, fl, _o, _t in self.w]

    def kwestia(self, k):
        return self.txt[k]

    def okno_kwestii(self, k, _hak=False):
        return 0.0, self._mowa(k)


def main():
    import kontrola_retencji as KR
    mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    md, tab, zle = [], [], 0
    for lit, f in FILMY.items():
        D = Rozpiska(f)
        os_, bl, uw, info = KR.kontrola(D)
        zle += len(bl)
        T = os_[-1][2]
        print(lit, mm(T), "scen", len(os_), "słów", sum(len(x.split()) for x in D.txt.values()), "błędy", len(bl), "uwagi", len(uw))
        for x in bl + uw:
            print("   ", x)
        tab.append(f"| **{lit}** | {f['tytul']} | {f['podt']} | ok. {mm(T)} | {len(bl)} |")
        md += [f"\n---\n\n# {lit}. {f['tytul']}", "", f"*{f['podt']}*", "", f["streszcz"], "", f"- **Idea:** {f['idea']}", f"- **Pytanie, które trzyma widza:** {f['makro'][2]}", f"- **Mocna strona:** {f['plus']}",
               f"- **Słaba strona:** {f['minus']}", f"- **Długość samej narracji:** ok. {mm(T)}, {len(os_)} scen"]
        akt = None
        for (a, k, l, fl, ob, en), x in zip(D.w, os_):
            if a != akt:
                md += ["", f"## {a}", ""]
                akt = a
            md += [f"**{mm(x[1])}** · {ob}{' *(zmyślone)*' if 'f' in fl else ''}  ", f"> {en}", ""]
    (HERE / "SCENARIUSZE.md").write_text("\n".join([
        "# Trzy scenariusze: „The Weirdest Way to Get Rich in 1945”", "",
        "Ta sama prawdziwa historia o długopisie, który „pisze pod wodą”, opowiedziana na trzy sposoby. Pod czasem jest obraz, w ramce kwestia lektora po angielsku. Każda scena wynika z poprzedniej "
        "(„ale” albo „dlatego”), zgodnie z naszym rozdziałem o retencji.", "",
        "| | Tytuł roboczy | Pomysł | Narracja | Błędy kontroli retencji |", "|---|---|---|---|---|", *tab, "",
        "**Polecam B.** Jest najbliżej filmu z linku i Twojego pierwszego pomysłu, Twój bohater jest w każdej scenie, a gotowe ujęcie z rybką wchodzi bez zmian.", "",
        "Czas to sama narracja z pauzami. Sceny bez słów (gagi, pościgi, tłum) dodadzą ok. minuty, więc gotowy film będzie bliżej naszego celu 7:30.", *md,
        "\n---\n\n# Skąd fakty", "",
        "- [The New Yorker, 17.02.1951, T. Whiteside, „The Amphibious Pen”](https://archive.org/download/466SheafferCatalogOfDeskSets1970s39Pages_201410/239-ballpoint-history-new-yorker-1951-10-pages_text.pdf): "
        "Reynolds, Gimbels, Eversharp, ceny, zwroty, bombowiec, Chiny, wyjście z interesu.",
        "- [Niemiecki Urząd Patentowy](https://www.dpma.de/en/explore/milestones/inventions-that-made-history/ballpoint-pen): Bíró prawie nie zarobił na długopisie.",
        "- [Smithsonian](https://www.smithsonianmag.com/smart-news/the-story-of-laszlo-biro-the-man-who-invented-the-ballpoint-pen-30631082/), [Wikipedia: László Bíró](https://en.wikipedia.org/wiki/L%C3%A1szl%C3%B3_B%C3%ADr%C3%B3): "
        "ucieczka z Węgier, Dzień Wynalazcy 29 września.",
        "- [Wikipedia: Bic Cristal](https://en.wikipedia.org/wiki/Bic_Cristal): ponad 100 miliardów sztuk.", "",
        "**Do sprawdzenia przed nagraniem:** sprzedaż pierwszego dnia (źródła podają 8–10 tysięcy sztuk), dzisiejsza wartość 12,50 dolara („ponad 200 dolarów” to mój szacunek z inflacji), "
        "rozmowa w klubie nocnym (znana tylko z relacji Reynoldsa, dlatego lektor mówi „the way Reynolds told it”) i ulica z kulką jako natchnienie Bíró w scenariuszu C (anegdota, tylko w obrazie)."]) + "\n")
    return zle


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
