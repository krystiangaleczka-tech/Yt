"""Scenariusz „You Wake Up in 1822 and Sell a Country That Doesn't Exist” (ok. 3:30).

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
zap_idea | | ! | Stoisko z szyldem COUNTRY FOR SALE. Bohater w bluzie wskazuje mapę z pałacem. W mapie jest dziura, a przez nią widać samą dżunglę. | People check small lies. The big ones, they pay for.
budzisz | | ! | Kanapa składa się jak książka pop-up i zostaje mokry londyński bruk. Z kieszeni wypadają moneta i zwinięta mapa. | You wake up in London, in 1822, with no money and a map of a place that isn't there.
stawka | D | ! | Lewa połowa: worki funtów. Prawa: ludzie z walizkami schodzą ze statku w mgłę. | By October, you'll borrow two hundred thousand pounds in its name. By spring, real people will step off a real ship to look for it.
pytanie | D | p | Mapa zwija się i zakrywa kadr jak kurtyna. | So how do you sell a country that doesn't exist? And what happens when the buyers arrive?
# 1. Zbuduj kraj z papieru
glupcy | A | ! | Bohater mija kolejkę błaznów i puka do drzwi z tabliczką BANK. | But everyone thinks only a fool would buy it. So you don't look for fools. You look for bankers.
krol | D | | Pieczątka TRUE. Portrecik Gregora MacGregora. Król podpisuje, bohater podaje beczkę rumu. | And you copy a real man. Gregor MacGregor, a Scottish soldier, got eight million acres from a king on the Mosquito Coast. He paid in rum and jewellery.
przewodnik | A | | Komar siada na mapie i ją przebija. Bohater zakleja dziurę rysunkiem opery. | But it's jungle. So he sells a guidebook instead, three hundred and fifty-five pages long.
opera | D | p | Z książki wyskakują pop-upy: opera, katedra, złota rzeka. Każdy podparty patykiem. | Now there's a capital with an opera house. Three harvests a year. Gold in the rivers.
szewc | D | | Prasa pluje banknotami. Szewc dostaje order większy od siebie. | Then he prints the money, and gives a cobbler from Edinburgh a grand title. Official Shoemaker to the Princess.
# 2. Działa za dobrze
bank | D | ! | Panowie w cylindrach biją się o ostatnie krzesło. Licznik pędzi do 200 000. | And it works. The land gets more expensive, and a real London bank launches the loan. Two hundred thousand pounds, at six percent.
polowa | D | p | Mapa Ameryki: nowe flagi wyskakują jak grzyby, jedna krzywo przyklejona taśmą. | Here's half the trick. That year, new countries are appearing all over South America. Yours looks no stranger than the rest.
mieszkac | A | ! | Rodzina z walizkami puka w stoisko. Uśmiech bohatera gaśnie. | But there's one problem with selling land. People want to live on it.
statki | D | ! | Statek na papierowych falach. Bohater na nabrzeżu macha, żeby zawrócili. Nikt nie patrzy. | So two ships leave, with about two hundred and fifty people. A banker, doctors, the shoemaker. They've swapped their savings for your money.
# 3. Kupujący dopływają (bez gagów)
brzeg | A | !p | Kadr z pierwszej sekundy odwrócony: ta sama dziura w mapie, tylko teraz stoją w niej ludzie. | But there's no harbour. No opera house. Only a few old ruins, and trees.
goraczka | D | ! | Deszcz. Banknoty z drukarni rozmiękają na ziemi. Świece gasną po kolei. | They wait for the capital to send someone. The rain comes instead, and then the fever.
prawda | D | ! | Urzędnik z Belize składa mapę na pół. Opera znika w zgięciu. | At last a ship from Belize finds them. An official tells them the one thing nobody had checked. There is no such country.
ofiary | D | !c | Puste walizki na plaży. Cisza, tylko fale. | Of those two hundred and fifty people, at least a hundred and eighty died.
# 4. Najdziwniejszy zwrot
bronia | A | ! | Londyn. Ocalali stają przed MacGregorem i zasłaniają go przed gazetami. | But when the survivors get home, some of them defend him. They blame his helpers.
wstyd | D | p | Mężczyzna patrzy na bezwartościowy banknot i chowa go do kieszeni przy sercu. | Maybe because it hurts less to be unlucky than to be fooled.
paryz | D | ! | To samo stoisko, nowy szyld po francusku. Krata opada i zaraz się podnosi. | So he goes to Paris, and sells the same country again. He's arrested, put on trial, and acquitted.
odpowiedz | D | p | Kupcy z lupami oglądają cenę, pieczęć, umowę. Mapa leży pod ich łokciami. | So who buys a country that isn't there? Careful people. They checked the price, the bank and the contract, and thought someone else had checked the map.
slabosc | A | | Kolejne stoisko, tym razem puste. Kurz. | But a lie that big has one weakness. Sooner or later, somebody goes to look. His next big loan failed.
# Klamra
kanapa | D | f | Bruk rozkłada się z powrotem w kanapę. Telefon świeci: palmy, pałac, SALE. | You wake up on your couch. Your phone is showing you an ad. A piece of paradise, at a great price.
klamra | A | cf | Zbliżenie: w reklamie jest mała dziura. Kciuk wisi nad przyciskiem BUY. | It has beautiful drawings. But no photographs.
"""

FILM = dict(
    tekst=TEKST, idea="Małe kłamstwa ludzie sprawdzają, ale za wielkie płacą.", makro=("pytanie", "odpowiedz", "Jak sprzedać kraj, którego nie ma, i co będzie, gdy kupujący dopłyną?"),
    obietnica="polowa", proby=["przewodnik", "mieszkac", "prawda"], dowod="odpowiedz",
    petle=[("szewc", "ofiary", "Co stanie się z szewcem i resztą?"), ("mieszkac", "prawda", "Co znajdą na miejscu?"), ("prawda", "slabosc", "Czy oszust za to zapłaci?")])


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
    md = ["# Budzisz się w 1822 i sprzedajesz kraj, który nie istnieje", "", f"**Tytuł:** You Wake Up in 1822 and Sell a Country That Doesn't Exist · **Narracja z pauzami:** {mm(T)}, z gagami ok. 3:30", "",
          "- **Wszyscy myślą:** nieistniejący kraj kupi tylko głupiec.", "- **Naprawdę:** pożyczkę wypuścił prawdziwy londyński bank, a na statki wsiedli bankier i lekarze.", f"- **Idea:** {FILM['idea']}", ""]
    akt = None
    for (a, k, l, fl, ob, en), x in zip(D.w, os_):
        if a != akt:
            md += [f"## {a}", ""]
            akt = a
        md += [f"**{mm(x[1])}** · {ob}{' *(zmyślone)*' if 'f' in fl else ''}  ", f"> {en}", ""]
    md += ["## Źródła i ostrożność", "",
           "- [Wikipedia: Gregor MacGregor](https://en.wikipedia.org/wiki/Gregor_MacGregor), [Historic UK](https://www.historic-uk.com/HistoryUK/HistoryofScotland/Gregor-MacGregor-Prince-of-Poyais/), "
           "[praca D. Clavela, University of Pennsylvania](https://www.history.upenn.edu/sites/default/files/PEHF_Clavel.pdf) (pożyczka: 200 000 funtów, 6 %).",
           "- Zmyślone są pobudka, klamra i zachowanie bohatera. „Maybe because it hurts less…” to nasza interpretacja, dlatego lektor mówi „maybe”.",
           "- Szewc według źródeł odebrał sobie życie. Nie mówimy tego i nie robimy z tego żartu.",
           "- Do sprawdzenia przed nagraniem w drugim źródle: tytuł szewca, liczba stron przewodnika i zapłata rumem."]
    (HERE / "SCENARIUSZ.md").write_text("\n".join(md) + "\n")
    return len(bl)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
