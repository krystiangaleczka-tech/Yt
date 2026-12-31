"""Scenariusz „You Wake Up in 1806 and Sell Ice to the Tropics” (ok. 3:30).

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
zap_idea | | ! | Plaża, żar, palmy. Bohater w bluzie dumnie stoi za ladą ICE, a na ladzie jest już tylko kałuża, w której pływa cena. Ludzie mijają go bez słowa. | Nobody wants what they've never tasted. But give them one sip, and they can't go back.
budzisz | | !f | Kanapa składa się jak książka pop-up i zostaje zamarznięty staw. Bohater siedzi na nim w samej bluzie. | You wake up in Boston, in 1806. You own a frozen pond. And you decide to sell it in the Caribbean.
gazeta | D | ! | Gazeta spada na kadr. Cała ulica trzyma się za brzuchy. | The newspaper has to tell its readers this is no joke. It only hopes it won't be a slippery speculation.
pytanie | D | !p | Trzy obrazki spadają jak karty: kałuża, krata, sakiewka. | You'll lose your money. Then you'll lose your freedom. So how does this end with a fortune?
# 1. Statek pełen stawu
odmowa | A | ! | Kapitanowie po kolei zatrzaskują bohaterowi drzwi. Za ostatnimi ktoś się jeszcze śmieje. | But first you need a ship, and nobody in Boston will carry your cargo.
tudor | D | | Pieczątka TRUE. Portrecik Frederica Tudora. Bohater kupuje statek większy od swojego domu. | So you do what Frederic Tudor did. You spend nearly five thousand dollars on a ship of your own.
rejs | D | ! | Statek z górą lodu płynie prosto w ogromne papierowe słońce. Z burt kapie. | And you load it with eighty tons of pond, and sail straight at the sun.
# 2. Zwrot: to nie topnienie
topnieje | A | ! | Bohater wachluje lód kapeluszem. Woda sięga mu do kolan. | Everyone thinks the problem is the melting. And yes, a lot of it melts. But not all of it.
doki | A | !p | Martynika. Klapa ładowni się otwiera, bucha zimna mgła. Ludzie patrzą na lód, potem na siebie i odchodzą. | But when you open the hold in Martinique, you meet the real problem. Nobody wants ice.
poco | D | | Kobieta dotyka kostki palcem, cofa rękę i oddaje kostkę. | Why would they? You can't miss a cold drink if you've never had one.
strata | D | ! | Ulica z hooka śmieje się jeszcze głośniej. Kartka MINUS $4,500 przykleja się bohaterowi do pleców. | So the trip loses four and a half thousand dollars, and Boston has its joke after all.
polowa | A | p | Bohater wyjmuje z kieszeni jedną ocalałą kostkę i patrzy przez nią na pełną tawernę. | But here's half the answer. Tudor stops thinking about the ice. He starts thinking about the glass.
# 3. Najgorszy moment
embargo | A | ! | Łańcuch przecina morze i statek odbija się od niego jak piłka. | But the next ships lose money too. Then a trade embargo shuts most of the Caribbean for two years.
wiezienie | D | ! | Krata opada, podnosi się i znowu opada, trzy razy. Szeryf zagląda pod łóżko. | The debts catch up with him. He's thrown into debtors' prison, three times. In between, he hides from the sheriff.
pogon | A | ! | Pościg po nabrzeżu: bohater z blokiem lodu pod pachą, za nim szeryf ślizga się na kałuży. Skok na odpływający statek. | But in 1815 he borrows even more, and sails for Havana with the sheriff's men behind him, right up to the dock.
# 4. Pierwszy gratis
gratis | D | p | Tawerna. Bohater stawia szklankę i odsuwa monety. Szron rośnie na szkle. | And now he uses the trick. The first one is free.
bary | D | | Szklanki jadą po barze jak na taśmie. Lody w pucharku, okład na czoło chorego. | He gets barkeepers to serve cold drinks at the price of warm ones. He teaches restaurants to make ice cream. He goes to the hospitals.
lyk | D | | Klient pije łyk, oczy rosną. Potem próbuje ciepłego napoju i wypluwa go na doniczkę. | And one sip ruins every warm drink that comes after it.
trociny | A | | Tartak sypie trocinami, blok lodu dostaje kołdrę i poduszkę. | But it still melts. So he tucks it into sawdust, which the sawmills are happy to give away.
kalkuta | D | ! | Mapa: maleńki statek okrąża pół świata, a kalendarz gubi kartki. | Then he bets on the craziest trip of all. Calcutta. A hundred and eighty tons of ice, sixteen thousand miles, four months.
ladownia | A | !p | Tłum nad Gangesem już się śmieje. Klapa się otwiera, bucha mgła i śmiech zamarza w powietrzu. | People there think it's a joke, too. But they open the hold, and a hundred tons are still ice.
# Odpowiedź
odpowiedz | D | p | Kolejka do lady ICE po horyzont. Ta sama lada co w pierwszej sekundzie, tylko bez kałuży. | So that's how you sell ice in the tropics. Keeping it cold was the easy half. He had to make people miss something they'd never had. He died a rich man.
slabosc | A | ! | Bohater w cylindrze stawia wszystko na worek kawy. Worek pęka. | But a free sip only works when it's really better. When he gambled on coffee instead, he ended up a quarter of a million dollars in debt.
# Klamra
kanapa | D | f | Kanapa, upał, bluza mokra. Bohater otwiera zamrażarkę i dwie kostki wpadają do szklanki. | You wake up on your couch. It's hot. You drop two cubes into a glass without thinking about it.
klamra | D | cf | Zbliżenie: obok stoi druga szklanka, bez lodu. Bohater na nią patrzy i bardzo powoli ją odsuwa. | Now try going back.
"""

FILM = dict(
    tekst=TEKST, idea="Nikt nie chce rzeczy, której nie próbował, ale po pierwszym łyku nie umie bez niej żyć.", makro=("pytanie", "odpowiedz", "Jak coś, co kończy się więzieniem, ma dać fortunę?"),
    obietnica="polowa", proby=["odmowa", "strata", "wiezienie"], dowod="odpowiedz",
    petle=[("rejs", "doki", "Czy lód dopłynie?"), ("doki", "lyk", "Jak sprzedać coś, czego nikt nie chce?"), ("embargo", "slabosc", "Czy długi go dopadną?"), ("kalkuta", "ladownia", "Czy lód przetrwa cztery miesiące?")])


def main():
    D = S.Rozpiska(FILM)
    os_, bl, uw, info = KR.kontrola(D)
    mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    T = os_[-1][2]
    print(f"{mm(T)}, scen {len(os_)}, słów {sum(len(x.split()) for x in D.txt.values())}", *info, *["BŁĄD " + b for b in bl], *["UWAGA " + u for u in uw], sep="\n  ")
    md = ["# Budzisz się w 1806 i sprzedajesz lód na tropikalnej wyspie", "", f"**Tytuł:** You Wake Up in 1806 and Sell Ice to the Tropics · **Narracja z pauzami:** {mm(T)}, z gagami ok. 3:30", "",
          "- **Wszyscy myślą:** interes padnie, bo lód się stopi.", "- **Naprawdę:** część lodu dopłynęła, ale nikt go nie chciał. Trzeba było najpierw nauczyć ludzi zimnych napojów.", f"- **Idea:** {FILM['idea']}", ""]
    akt = None
    for (a, k, l, fl, ob, en), x in zip(D.w, os_):
        if a != akt:
            md += [f"## {a}", ""]
            akt = a
        md += [f"**{mm(x[1])}** · {ob}{' *(zmyślone)*' if 'f' in fl else ''}  ", f"> {en}", ""]
    md += ["## Źródła i ostrożność", "",
           "- [Wikipedia: Frederic Tudor](https://en.wikipedia.org/wiki/Frederic_Tudor), [Mental Floss](https://www.mentalfloss.com/history/surprisingly-cool-history-ice), "
           "[Smithsonian](https://www.smithsonianmag.com/arts-culture/the-ice-king-cometh-frederic-tudor-father-of-the-ice-industry-29955743/), [Amusing Planet](https://www.amusingplanet.com/2026/02/frederic-tudor-ice-king-of-boston.html).",
           "- Źródła różnią się co do pierwszego rejsu: jedno pisze, że lód dopłynął w świetnym stanie, inne, że w dużej części stopniał. Kwestia mówi ostrożnie: „a lot of it melts, but not all of it”.",
           "- Do sprawdzenia przed nagraniem w drugim źródle: trzy pobyty w więzieniu (Mental Floss; Wikipedia podaje części 1812 i 1813 roku), cena statku i 80 ton ładunku.",
           "- „A free sip only works when it's really better” to nasz wniosek, nie cytat.",
           "- Martynika i Hawana były wtedy koloniami z niewolnictwem. Tłumu w porcie nie rysujemy jako beztroskiej pocztówki."]
    (HERE / "SCENARIUSZ.md").write_text("\n".join(md) + "\n")
    return len(bl)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
