"""Krótki scenariusz „You Wake Up in 1945 and Sell a Pen That Writes Under Water” (ok. 3:30).

python3 scenariusz_krotki.py → kontrola retencji i plik SCENARIUSZ_KROTKI.md. Format wiersza jak w scenariusze.py;
lektor mówi po angielsku, obraz jest opisany po polsku.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "scripts")]
import kontrola_retencji as KR  # noqa: E402
import scenariusze as S  # noqa: E402

TEKST = """
# Hak
zap_idea | | ! | Nasze ujęcie: ręka w kuli z wodą pisze HI FISH, tłum macha banknotami. Obok na suchej kartce ten sam długopis robi wielki kleks. | People don't buy the best thing. They buy the thing they can't stop talking about.
budzisz | | !f | Kanapa składa się jak książka pop-up i zostaje ławka w Nowym Jorku. Z bluzy wypadają drobne i długopis. | You wake up in New York, in 1945, with twelve dollars and fifty cents, and a pen that writes under water.
kleks | A | ! | Długopis kapie, przerywa, gubi kulkę. Bohater goni kulkę po chodniku. | But on dry paper it leaks. It skips. Sometimes it doesn't write at all.
pytanie | D | p | Zjeżdża szyld PROFIT $0. Kleks ląduje na zerze. | So how does a pen this bad make more than half a million dollars in thirty days?
# 1. Nie twój długopis
reynolds | D | ! | Pieczątka TRUE. Portrecik Miltona Reynoldsa. Trzy cylindry spadają jeden po drugim. | You copy a real man. Milton Reynolds has already made three fortunes, and lost all three.
olbrzym | A | ! | Sklep w Buenos Aires. Bohater sięga po długopis, a na ladzie kładzie się ogromna dłoń EVERSHARP. | But the pen isn't his idea. He saw it in a shop in Buenos Aires, and the American rights belong to a giant called Eversharp.
grawitacja | D | p | Biblioteka patentów. Z półki spada kartka z 1888 roku, a za nią jabłko, prosto na głowę. | So he digs up an expired patent from 1888, and lets gravity push the ink. Nobody owns gravity.
gorszy | A | ! | Dwa długopisy na podium. Jego stoi na trzecim miejscu, choć są tylko dwa. | But that doesn't make it a better pen. Just a legal one.
# 2. Zwrot: najgłupsze zdanie świata
bar | D | | Deszczowy bar, mokra gazeta. Bohater rysuje z nudów rybkę i nagle zamiera. | So he needs something to say about it. And one rainy night, in a bar, he notices he's writing on a soaking wet newspaper.
poco | A | ! | HA! HA! HA! Cały bar leży ze śmiechu. Rybka też. | But everyone thinks that's useless. Who on earth needs to write under water?
dlaczego | D | p | Śmiejący się biegną do telefonów. Plotka idzie przez miasto jak domino. | Nobody. That's why it works. While they're telling each other how ridiculous it is, they're telling each other about the pen.
# 3. Pięć tysięcy ludzi pod drzwiami
gimbels | D | | Gabinet dyrektora. Podpisuje, potem dopisuje zero. | So one New York department store ends up ordering fifty thousand, at twelve fifty each.
siedemdziesiat | A | ! | Pusta hala, trzysta osób, stosik wielkości kanapki. | But he has one pen and no factory. On the first day of work, three hundred people make seventy.
drzwi | A | ! | Świt. Za szybą tysiące twarzy, policjanci trzymają się za ręce jak łańcuch wycinanek. | But when the store opens, five thousand people are pushing at the doors, and fifty extra policemen are pushing back.
polowa | D | p | Banknoty w górę, cylinder na głowę, licznik staje na 541 000. Z kieszeni klienta słychać ciche bulgotanie. | A month later, the profit is five hundred and forty-one thousand dollars. That's half the story. The other half is in people's pockets.
# 4. Zwrot: kieszenie wybuchają
wybuch | A | ! | Teatr, garnitury, plop, plop, plop. | But pockets are warm. The ink rises, makes a bubble, and explodes.
koszule | D | ! | Poplamione koszule przychodzą pocztą i siadają w poczekalni jak klienci. | So the shirts arrive by mail, with the cleaning bills. He pays them, and replaces more than a hundred thousand pens.
bank | A | p | Bankier grozi niebieskim palcem. Za nim kolejka po długopisy robi się dwa razy dłuższa. | But when the banks warn people about the pen, sales go up for a few days. Everybody wants to see what made a bank that angry.
# 5. Zwrot: żart się kończy
ceny | A | ! | Sto stoisk, sto kul, sto rybek. Gwiazda $12.50 topnieje. | But a joke only works once. Soon about a hundred companies are making pens, and in one price war it drops to eighty-four cents.
bombowiec | D | ! | Bohater wciska się tyłem do bombowca, z okna sypią się długopisy. | So he buys a bomber and flies around the world in record time, just to keep people talking.
wyjscie | A | ! | Trzy stare cylindry na wieszaku. Czwarty chwieje mu się na głowie. Zdejmuje go sam. | But he's watched three fortunes disappear. This time he shuts the business down before the fourth one does.
# Odpowiedź
odpowiedz | D | p | Pusta lada. Stoi na niej naprawiony, idealny długopis i nikt na niego nie patrzy. | So how does a pen that bad make a fortune? It never had to be good. It had to be repeated.
slabosc | A | | Klient wraca z drugim banknotem, patrzy na kleks na koszuli i chowa banknot. | But talk only sells the first pen. The second one has to work.
# Klamra
kanapa | D | f | Ławka rozkłada się w kanapę. Na bluzie niebieski kleks. Na stole kula z rybką. | You wake up on your couch, with ink on your hoodie.
klamra | D | cf | Bohater sięga po telefon, żeby komuś to opowiedzieć. Rybka patrzy na widza. | And today, you're going to tell somebody about a pen that writes under water.
"""

FILM = dict(
    tekst=TEKST, idea="Ludzie nie kupują najlepszej rzeczy, tylko tę, o której nie mogą przestać mówić.", makro=("pytanie", "odpowiedz", "Jak tak zły długopis zarobił ponad pół miliona w 30 dni?"),
    obietnica="polowa", proby=["gorszy", "poco", "koszule"], dowod="odpowiedz",
    petle=[("reynolds", "wyjscie", "Czy straci czwarty majątek?"), ("olbrzym", "grawitacja", "Czy ominie olbrzyma?"), ("gimbels", "drzwi", "Czy zdąży zrobić długopisy?"), ("polowa", "bank", "Co dzieje się w kieszeniach?"),
           ("ceny", "wyjscie", "Czy przebije własny żart?")])


def main():
    D = S.Rozpiska(FILM)
    os_, bl, uw, info = KR.kontrola(D)
    mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    T = os_[-1][2]
    print(f"{mm(T)}, scen {len(os_)}, słów {sum(len(x.split()) for x in D.txt.values())}", *info, *["BŁĄD " + b for b in bl], *["UWAGA " + u for u in uw], sep="\n  ")
    md = ["# Budzisz się w 1945 i sprzedajesz długopis, który pisze pod wodą", "", f"**Tytuł:** You Wake Up in 1945 and Sell a Pen That Writes Under Water · **Narracja z pauzami:** {mm(T)}, z gagami ok. 3:30", "",
          "- **Wszyscy myślą:** wygrywa najlepszy produkt.", "- **Naprawdę:** długopis ciekł, a i tak sprzedał się w tysiącach, bo ludzie się z niego śmiali.", f"- **Idea:** {FILM['idea']}", ""]
    akt = None
    for (a, k, l, fl, ob, en), x in zip(D.w, os_):
        if a != akt:
            md += [f"## {a}", ""]
            akt = a
        md += [f"**{mm(x[1])}** · {ob}{' *(zmyślone)*' if 'f' in fl else ''}  ", f"> {en}", ""]
    md += ["## Źródła i ostrożność", "",
           "- [The New Yorker, 17.02.1951, „The Amphibious Pen”](https://archive.org/download/466SheafferCatalogOfDeskSets1970s39Pages_201410/239-ballpoint-history-new-yorker-1951-10-pages_text.pdf): "
           "wszystkie liczby i zdarzenia poza pobudką i klamrą.",
           "- „Talk only sells the first pen” to nasz wniosek, nie cytat.",
           "- Dłuższa wersja tej historii (narracja 6:20) to scenariusz B w SCENARIUSZE.md."]
    (HERE / "SCENARIUSZ_KROTKI.md").write_text("\n".join(md) + "\n")
    return len(bl)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
