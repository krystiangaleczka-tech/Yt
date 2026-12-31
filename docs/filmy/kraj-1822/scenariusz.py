"""Scenariusz „You Wake Up in 1822 and Sell a Country That Doesn't Exist” (narracja 3:44).

python3 scenariusz.py → kontrola retencji i plik SCENARIUSZ.md. Format wiersza jak w docs/filmy/milioner-1945/scenariusze.py,
lektor mówi po angielsku, obraz jest opisany po polsku.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE.parent / "milioner-1945"), str(HERE.parents[2] / "scripts")]
import kontrola_retencji as KR  # noqa: E402
import scenariusze as S  # noqa: E402

TEKST = """
# Hak
zap_idea | | ! | Stoisko COUNTRY FOR SALE. Bohater szarpie sznurek i rozwija mapę z pałacem. Klient sprawdza lupą cenę akra. Wszyscy podnoszą pieniądze, a pałac odkleja się i zwisa: w mapie jest dziura, za nią sama dżungla. Bohater zatrzaskuje go krzywo z powrotem. Nikt nic nie zauważył. | People check the small lies. The big ones, they pay for.
budzisz | | ! | Kanapa składa się jak książka pop-up i zostaje mokry londyński bruk. Z kieszeni wypadają guzik i zwinięta mapa. | You wake up in London, in 1822. You have no money, and a map of a country that isn't there.
stawka | D | ! | Lewa połowa: bank z workami. Prawa: rodzina z walizkami schodzi ze statku we mgłę. | By October, a bank will sell two hundred thousand pounds of its debt. By spring, real families will step off a ship to look for it.
pytanie | D | p | Mapa zwija się i zakrywa kadr jak kurtyna. | So how do you sell a country that doesn't exist? And what happens when the buyers arrive?
# 1. Zbuduj kraj z papieru
glupcy | A | ! | Bohater mija kolejkę błaznów z pustymi kieszeniami i puka do drzwi z tabliczką BANK. | But you don't look for fools. Fools have no money. You look for careful people, because they love paperwork.
krol | D | | Król w cieniu palm podpisuje, bohater podaje beczkę rumu i naszyjnik. Papier ma pieczęć większą niż tekst. | And you have a paper. On the Mosquito Coast, a king signed you eight million acres, for some rum and jewellery.
dzungla | A | ! | Bohater siada na swojej ziemi. Ziemia robi „plusk”. Komar przebija dokument na wylot. | But it's jungle, and nobody invests in mosquitoes.
przewodnik | D | p | Z książki wyskakują pop-upy: opera, katedra, złota rzeka. Każdy podparty patykiem. | So you publish a guidebook instead. Three hundred and fifty-five pages, with an opera house, a cathedral, and gold in the rivers.
szewc | A | | Prasa pluje banknotami, nad drzwiami wjeżdża godło z jednorożcem. Szewc dostaje order większy od siebie. | But an opera house needs a country. You print the money, open an embassy, and make a cobbler from Edinburgh Official Shoemaker to the Princess.
# 2. Działa za dobrze
drozej | D | ! | Bohater dopisuje na szyldzie wyższą cenę. Kolejka robi się dłuższa. Dopisuje jeszcze raz, znowu dłuższa. Patrzy w kamerę. | And it works. You raise the price, and they keep buying.
bank | D | ! | Drzwi banku otwierają się same. Panowie w cylindrach biją się o ostatnie krzesło. Licznik pędzi do 200 000. | So a respected London bank puts your country on the market. Two hundred thousand pounds, at six percent.
polowa | D | p | Mapa Ameryki: nowe flagi wyskakują jak grzyby. Jedna krzywa, przyklejona taśmą. | Here's half the trick. New countries are appearing all over South America. Yours is one more flag.
mieszkac | A | ! | Rodzina z walizkami puka w stoisko. Uśmiech bohatera gaśnie. | But there's one problem with selling land. Some people want to live on it.
zamiana | D | ! | Nabrzeże. Złote monety spadają na jedną szalę, papierowe dolary Poyais na drugą. Waga ani drgnie. | So they line up at the ship with their life savings. And they swap real gold for the money you printed.
# 3. Tu byś przestał
macgregor | A | !p | Bohater zdejmuje kapelusz z piórami i kładzie go na pachołku. Bierze go czyjaś dłoń w białej rękawiczce: prawdziwy MacGregor wkłada kapelusz i kłania się pasażerom. | But this is where you'd stop. The real man didn't. His name was Gregor MacGregor, and he wished them all good luck.
# 4. Kupujący dopływają (bez gagów)
brzeg | A | !p | Kadr z pierwszej sekundy odwrócony: ta sama dziura w mapie, tylko teraz patrzymy z dżungli, a w dziurze stoją ludzie z walizkami. | But when they land, there's no city. No opera house. Only trees, and the rubble of an old settlement.
czekaja | D | ! | Deszcz. Banknoty z drukarni rozmiękają na piasku. Świece w namiotach gasną po kolei. | They think it's a mistake, so they camp on the shore and wait for the government. The rain finds them first. Then the fever.
prawda | D | ! | Urzędnik z Belize składa mapę na pół. Opera znika w zgięciu. | At last a ship finds them. An official from Belize has to tell them there is no such country.
ofiary | D | !c | Puste walizki na plaży i jeden niedokończony pantofelek. Cisza, tylko fale. | About two hundred and fifty people sailed on those two ships. At least a hundred and eighty died.
flota | A | ! | Pięć papierowych statków płynie w stronę dziury w mapie. Okręt staje im w poprzek. | But five more ships are already on their way. The navy has to stop them.
# 5. Najdziwniejszy zwrot
bronia | A | ! | Londyn. Sześcioro ocalałych podpisuje kartkę i zasłania nią portret MacGregora przed gazetami. | But when the survivors get home, six of them sign a statement. It says MacGregor was the one who'd been cheated.
wstyd | D | p | Mężczyzna patrzy na bezwartościowy banknot i chowa go do kieszeni przy sercu. | Maybe because it hurts less to be unlucky than to be fooled.
paryz | D | ! | To samo stoisko, nowy szyld po francusku. Kolejka do okienka PASSEPORTS rośnie. | So he goes to Paris, and sells the same country again. It goes well, until his customers ask for passports.
urzednik | A | ! | Urzędnik kręci globusem raz, drugi, trzeci. Wbija pieczątkę NON. Łańcuch opada przed statkiem. | But the officials have never heard of the place. So they do what the bank never did. They get suspicious.
odpowiedz | D | p | Londyn, klatka z początku. Panowie w cylindrach oglądają przez lupy cenę, pieczęć, umowę. Mapa z dziurą leży pod ich łokciami. | That's who buys a country that isn't there. Careful people. They checked the price, the bank and the contract. Each of them thought someone else had checked the map.
pogrzeb | A | ! | Sędzia rozkłada ręce. Kondukt z generalskim kapeluszem na trumnie wchodzi do prawdziwej katedry. | But the court lets him go. And in the end, Venezuela gives the old soldier a general's pension, and buries him in a cathedral. A real one.
# Klamra
kanapa | D | f | Bruk rozkłada się z powrotem w kanapę. Telefon świeci: palmy, pałac, SALE. | You wake up on your couch. Your phone is showing you an ad. A piece of paradise, at a great price.
klamra | A | cf | Zbliżenie: w reklamie jest mała dziura. Kciuk wisi nad przyciskiem BUY. | It has beautiful drawings. But no photographs.
"""

FILM = dict(
    tekst=TEKST, idea="Małe kłamstwa ludzie sprawdzają, ale za wielkie płacą.", makro=("pytanie", "odpowiedz", "Jak sprzedać kraj, którego nie ma, i co będzie, gdy kupujący dopłyną?"),
    obietnica="macgregor", proby=["dzungla", "mieszkac", "urzednik"], dowod="odpowiedz",
    petle=[("szewc", "ofiary", "Co stanie się z szewcem i resztą?"), ("mieszkac", "prawda", "Co znajdą na miejscu?"), ("macgregor", "pogrzeb", "Czy oszust za to zapłaci?")])


class Film(S.Rozpiska):
    def ujecia(self):
        r = super().ujecia()
        self.RETENCJA["cisza"] = {"ofiary", "klamra"}
        self.RETENCJA["kurtyny"] = set()
        return r


def main():
    D = Film(FILM)
    os_, bl, uw, info = KR.kontrola(D)
    mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    T = os_[-1][2]
    print(mm(T), "scen", len(os_), "słów", sum(len(x.split()) for x in D.txt.values()), *info, *["BŁĄD " + b for b in bl], *["UWAGA " + u for u in uw], sep="\n  ")
    md = ["# Budzisz się w 1822 i sprzedajesz kraj, który nie istnieje", "", f"**Tytuł:** You Wake Up in 1822 and Sell a Country That Doesn't Exist · **Narracja z pauzami:** {mm(T)}, z gagami ok. 3:50", "",
          "- **Wszyscy myślą:** nieistniejący kraj kupi tylko głupiec.", "- **Naprawdę:** pożyczkę wypuścił prawdziwy londyński bank, a na statki wsiedli bankier i lekarze.", f"- **Idea:** {FILM['idea']}", ""]
    akt = None
    for (a, k, l, fl, ob, en), x in zip(D.w, os_):
        if a != akt:
            md += [f"## {a}", ""]
            akt = a
        md += [f"**{mm(x[1])}** · {ob}{' *(zmyślone)*' if 'f' in fl else ''}  ", f"> {en}", ""]
    md += ["## Fakty i ostrożność", "",
           "| Co mówi lektor | Co mówią źródła |", "|---|---|",
           "| 8 mln akrów za rum i biżuterię | Nadanie z 29 kwietnia 1820 r. od króla George'a Frederica Augustusa [1] |",
           "| przewodnik: 355 stron, opera, katedra, złoto w rzekach | „Sketch of the Mosquito Shore”, połowa 1822 r., podpisany przez „kapitana Strangewaysa” [1] |",
           "| pieniądze, ambasada, szewc księżniczki | Dolary Banku Poyais, poselstwo przy Dowgate Hill, „Official Shoemaker to the Princess of Poyais” [1] |",
           "| cena ziemi rośnie, a ludzie kupują | Z 2 szylingów i 3 pensów do 4 szylingów za akr „bez spadku sprzedaży” [1] |",
           "| bank wystawia 200 000 funtów na 6 % | Sir John Perring, Shaw, Barber & Co., 23 października 1822 r. To wartość wystawionych obligacji, nie zebranych pieniędzy: większość kupujących nie wpłaciła następnej raty [1] |",
           "| zamiana złota na wydrukowane pieniądze | Przy odpłynięciu „Honduras Packet”, 10 września 1822 r. [1][2] |",
           "| życzył im powodzenia | „MacGregor spoke briefly to each of the settlers to wish them luck” [1] |",
           "| brak miasta, ruiny, obóz, deszcz, gorączka | Pierwszy statek dopłynął w listopadzie 1822 r., drugi w marcu 1823 r. [1] |",
           "| urzędnik z Belize | Marshal Bennet na szkunerze „Mexican Eagle”, początek maja 1823 r. [1] |",
           "| ok. 250 osób, co najmniej 180 zmarło | [1]; popularny [2] pisze „prawie 200” |",
           "| pięć następnych statków | Zatrzymała je Royal Navy [1] |",
           "| sześcioro ocalałych broni MacGregora | Oświadczenie z 22 października 1823 r.: winni są Hall i inni agenci [1] |",
           "| paszporty w Paryżu | Urzędnicy nie słyszeli o takim kraju i zatrzymali statek w porcie, 1825 r. [1][3] |",
           "| sąd go puszcza | Uniewinniony w lipcu 1826 r., skazano wspólnika [1][2] |",
           "| generał i katedra | Stopień i emerytura w 1839 r. za udział w wojnie o niepodległość, pogrzeb w katedrze w Caracas w 1845 r. [1][2] |", "",
           "**Źródła:** [1] [Wikipedia: Gregor MacGregor](https://en.wikipedia.org/wiki/Gregor_MacGregor) (głównie za biografią Davida Sinclaira), "
           "[2] [Historic UK](https://www.historic-uk.com/HistoryUK/HistoryofScotland/Gregor-MacGregor-Prince-of-Poyais/), "
           "[3] [Amusing Planet](https://www.amusingplanet.com/2025/05/the-poyais-scam-nation-that-never-was.html), tylko z wyników wyszukiwarki. "
           "Hak i puenta nie mają jeszcze niezależnego źródła spoza Wikipedii, a tego wymaga Podręcznik (Oryginalność 3).", "",
           "- **Zmyślone:** pobudka, klamra, zachowanie bohatera i gagi. „Maybe because it hurts less…” i „each of them thought someone else had checked the map” to nasza interpretacja.",
           "- **Szewc** odebrał sobie życie na miejscu. Nie mówimy tego i nie robimy z tego żartu; zostaje niedokończony pantofelek.",
           "- **Mosquito Coast** to nazwa ludu Miskito, nie od komarów. Żart o komarach dotyczy dżungli, a król jest władcą, nie gagiem: bez egzotycznych przebrań."]
    (HERE / "SCENARIUSZ.md").write_text("\n".join(md) + "\n")
    return len(bl)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
