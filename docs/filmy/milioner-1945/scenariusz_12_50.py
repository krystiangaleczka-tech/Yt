"""Krótki scenariusz „You Wake Up in 1945 With $12.50” (ok. 3:30).

python3 scenariusz_12_50.py → kontrola retencji i plik SCENARIUSZ_12_50.md. Format wiersza jak w scenariusze.py;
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
zap_idea | | ! | Bohater dumnie podnosi telefon z martwym ekranem jak skarb. Przechodzień wrzuca mu monetę, bo myśli, że żebrze. | Knowing the future won't make you rich. Knowing when to leave will.
budzisz | | f | Kanapa składa się jak książka pop-up i zostaje ławka. W rogu kadru wyskakuje portfel z licznikiem $12.50. | You wake up on a bench in New York. It's 1945, and you have twelve dollars and fifty cents in your pocket.
latwe | A | !f | Bohater rysuje na murze plan: DZIŚ ławka, PIĄTEK jacht. Mur się przewraca. | Everyone thinks this is easy. You know the future, so you'll be a millionaire by Friday.
pytanie | D | !p | Licznik zjeżdża na środek. Obok zapala się napis EXIT nad małymi papierowymi drzwiami. | So let's see. Can you turn twelve fifty into a million, and get out before you lose it?
# 1. Zwrot: przyszłość jest bezużyteczna
telefon | A | !f | Bohater sprzedaje ideę telefonu inżynierom. Rysuje prostokąt. Koniec wiedzy. | But you can't build a smartphone. You don't even know how a toaster works.
akcje | A | !f | Bohater z kwitem akcji siwieje, brodą zamiata ławkę. W brzuchu mu burczy. | You could buy stocks and wait. But you'd wait for decades, and you're hungry tonight.
mikrofala | D | ! | Pieczątka TRUE. Percy Spencer patrzy na roztopiony batonik w kieszeni. Dostaje kopertę, wypadają dwa dolary. | So you invent the microwave? A man named Percy Spencer does that this year. His company pays him a two-dollar bonus.
kieszen | A | pf | Z bluzy wypada darmowy długopis z banku. Gazeciarz odskakuje jak od bomby. | But there's something else in your pocket. A free pen from your bank. Almost nobody here has seen one.
# 2. Piętnaście długopisów
reynolds | D | ! | Pieczątka TRUE. Portrecik Miltona Reynoldsa, za nim cień olbrzyma z umową w ręku. | So you copy Milton Reynolds. That summer he brings a pen like yours from Buenos Aires, and he has no right to make it.
osiemdziesiat | D | ! | Jabłko spada na głowę. Licznik portfela: 12.50 → 0. Na ławce leży piętnaście długopisów. | So he leaves out the patented part, and lets gravity push the ink. Each pen costs about eighty cents. Your whole fortune buys fifteen.
woda | A | ! | Trzynasty robi kleks na suficie. Ręka z długopisem ląduje w kuli z wodą: HI FISH. | But they leak. So he needs a story, and he picks a ridiculous one. It writes under water.
cena | A | p | Gwiazda z ceną $12.50 ląduje na długopisie. Bohater zagląda do portfela, potem na cenę. | But the price is even more ridiculous. Twelve dollars and fifty cents. For one pen. Everything you own.
# 3. Zwrot: udało się za szybko
fabryka | A | ! | Pusta hala, trzysta osób, stosik wielkości kanapki. | But a store wants fifty thousand. On the first day of work, three hundred people make seventy.
drzwi | A | ! | Świt, tysiące twarzy za szybą. Drzwi pękają, cylinder spada na głowę. | But on opening day, five thousand people are waiting outside. By the evening, about ten thousand pens are gone.
polowa | D | p | Fanfara, licznik przebija 1 558 607. Drzwi EXIT otwierają się same i wpada przez nie ciepłe światło. | After a month, you've made half a million dollars. By February, a million and a half. You did it. There's the door.
# 4. Zwrot: nikt nie wychodzi
klamka | A | !p | Dłoń na klamce. Dłoń puszcza klamkę. Drzwi robią się o połowę mniejsze. | But nobody walks out at a million and a half.
wybuch | D | ! | Kieszenie w teatrze: plop, plop, plop. Drzwi maleją z każdym plop. | So you're still there when the ink warms up in people's pockets, and explodes. A hundred thousand pens come back.
osiemdziesiat4 | D | ! | Sto stoisk, sto kul, sto rybek. Gwiazda z ceną topnieje. Drzwi sięgają bohaterowi do kolan. | You're still there when a hundred other companies start making them. In one price war, a pen drops to eighty-four cents.
bombowiec | D | ! | Bohater wciska się tyłem do bombowca, potem ściska dłoń w Białym Domu. Konfetti opada na wyprzedaż. | So you do something huge. You fly around the world in a bomber, and shake the President's hand. The pen stays cheap.
wyjscie | A | !p | Drzwi wielkości dziurki od klucza. Bohater zdejmuje cylinder, kładzie się na brzuchu i się przeciska. | But Reynolds has been here before. He'd already made three fortunes, and lost all three. This time, he leaves.
# Odpowiedź
odpowiedz | D | p | Warsztat w Buenos Aires: László Bíró nad pustą szufladą. Bez gagu. | So it wasn't the future that made him rich. The inventor behind that pen, László Bíró, hardly earned a thing. Reynolds came at the right minute, and left at the right minute.
slabosc | A | | Rząd przezroczystych długopisów owija się wokół globu. | But leaving isn't always right. A Frenchman named Marcel Bich came later, made the pen cheap and good, and his company sold more than a hundred billion.
# Klamra
kanapa | A | f | Ławka rozkłada się w kanapę. Portfel wraca: $12.50. Na wystawie obok: długopis, 39 centów. | But you wake up on your couch, with twelve fifty in your pocket. By the end, his newest pen cost thirty-nine cents.
klamra | D | cf | Bohater bierze ze stołu darmowy długopis z banku. Pisze idealnie. Rybka ziewa. | You pick up the free one from your bank. It writes perfectly. And it isn't worth a thing.
"""

FILM = dict(
    tekst=TEKST, idea="Bogaty nie jest ten, kto zna przyszłość, ale ten, kto wie, kiedy wyjść.", makro=("pytanie", "odpowiedz", "Czy zamieni 12,50 w milion i wyjdzie, zanim go straci?"),
    obietnica="polowa", proby=["mikrofala", "klamka", "bombowiec"], dowod="odpowiedz",
    petle=[("telefon", "kieszen", "Co z przyszłości da się sprzedać?"), ("mikrofala", "odpowiedz", "Kto zarabia, skoro nie wynalazca?"), ("cena", "kanapa", "Ile naprawdę wart jest długopis za wszystko, co masz?"), ("reynolds", "drzwi", "Czy zdąży z czymś, do czego nie ma prawa?"), ("polowa", "wyjscie", "Czy przejdzie przez kurczące się drzwi?")])


def main():
    D = S.Rozpiska(FILM)
    os_, bl, uw, info = KR.kontrola(D)
    mm = lambda t: f"{int(t // 60)}:{int(t % 60):02d}"
    T = os_[-1][2]
    print(f"{mm(T)}, scen {len(os_)}, słów {sum(len(x.split()) for x in D.txt.values())}", *info, *["BŁĄD " + b for b in bl], *["UWAGA " + u for u in uw], sep="\n  ")
    md = ["# Budzisz się w 1945 roku z 12,50 $ w kieszeni", "", f"**Tytuł:** You Wake Up in 1945 With $12.50 · **Narracja z pauzami:** {mm(T)}, z gagami ok. 3:30", "",
          "- **Wszyscy myślą:** gdybym cofnął się w czasie, byłbym bogaty, bo znam przyszłość.", "- **Naprawdę:** wynalazcy mikrofalówki i długopisu prawie nic nie zarobili. Zarobił ten, kto przyszedł i wyszedł w dobrej chwili.", f"- **Idea:** {FILM['idea']}", ""]
    akt = None
    for (a, k, l, fl, ob, en), x in zip(D.w, os_):
        if a != akt:
            md += [f"## {a}", ""]
            akt = a
        md += [f"**{mm(x[1])}** · {ob}{' *(zmyślone)*' if 'f' in fl else ''}  ", f"> {en}", ""]
    md += ["## Źródła i ostrożność", "",
           "- [The New Yorker, 17.02.1951, „The Amphibious Pen”](https://archive.org/download/466SheafferCatalogOfDeskSets1970s39Pages_201410/239-ballpoint-history-new-yorker-1951-10-pages_text.pdf): "
           "wszystko o Reynoldsie.",
           "- [American Physical Society](https://www.aps.org/apsnews/2015/10/first-patent-for-microwave): Percy Spencer i dwa dolary premii; wniosek patentowy z 8 października 1945.",
           "- [Niemiecki Urząd Patentowy](https://www.dpma.de/en/explore/milestones/inventions-that-made-history/ballpoint-pen): Bíró prawie nie zarobił. [Wikipedia: Bic Cristal](https://en.wikipedia.org/wiki/Bic_Cristal): ponad 100 miliardów sztuk.",
           "- Zmyślone są: pobudka, plan na murze, telefon, akcje, długopis z banku i klamra.",
           "- Dłuższa wersja tej historii (narracja 6:20) to scenariusz B w SCENARIUSZE.md."]
    (HERE / "SCENARIUSZ_12_50.md").write_text("\n".join(md) + "\n")
    return len(bl)


if __name__ == "__main__":
    sys.exit(1 if main() else 0)
