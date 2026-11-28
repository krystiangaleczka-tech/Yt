"""Rozpiska Shortsa „Poland & Lithuania vs the Teutonic Knights — Grunwald 1410” (teatr papierowy w pionie 9:16, EN, ≤ 60 s).

Reżyser 28.11.2026 przysłał Shorts GeoGlobeTales „France vs England — The Hundred Years' War, Joan of Arc” (16,4 mln
wyświetleń) i zapytał: „czy jesteś w stanie robić takie shortsy? (z inną szatą graficzną czy podejściem) jeśli tak, chciałbym,
abyś zrobił o Polsce i Niemcach o wojnie grunwaldzkiej”. Z trzech kątów wybrał 1 („Goście, którzy nie wyszli”: 1226 →
Grunwald 1410 → hołd pruski 1525). To nie „Niemcy”, tylko Zakon Krzyżacki (zakon rycerzy niemieckich), a po naszej stronie
Polska razem z Litwą (decyzja K1 w księdze).

Czym Shorts różni się od filmu (Podręcznik → Publikacja, „Shortsy”; decyzja K3):
- **najwyżej 60 s** (reżyser 24.11: „skróć do minuty, przecież to na YT”), pętla bez szwu: kurtyna rozsuwa się na starcie
  i zasuwa na końcu; lektor wchodzi po szeleście kurtyny (ok. 0,95 s);
- **lektor prawie bez przerw** jak we wzorcu: oddech 0,2 s, pauza po kwestii 0,25–0,6 s, a gag stoi na słowie, które obraz
  bierze dosłownie, albo w krótkiej pauzie (WYDLUZ); pauza filmu (≥ 1 s po kwestii) dałaby ok. 70 s;
- obraz pionowy 9:16: scena w otworze ramy (y 118–862 kadru 720 × 1280), u góry zaczepka na lambrekinie, pod rampą duże
  napisy (Shorts ogląda się bez dźwięku), niżej przód sceny z rampą świateł — tam leży interfejs YouTube.

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — funkcja ujęcia `s_<klucz>` w output/grunwald/ujecia.py;
- kadr: PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal; ruch: stat, naj, odj, pan, jaz;
- sekundy None: z kwestii (oddech + słowa / TEMPO_EN albo nagranie + pauza + WYDLUZ);
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku; sekundy w opisie liczone od początku ujęcia z tempa
  lektora — w rysunku wydarzenia stoją na słowach prawdziwego nagrania (`slowa.json`, render.sl).
"""
import json
from pathlib import Path

N = None
AKTY = [
 (1, "Grunwald",
  "Zakon Krzyżacki zaproszony w 1226 r. do walki z Prusami zostaje i buduje państwo; Polska i Litwa łączą się małżeństwem; "
  "pod Grunwaldem 15 lipca 1410 r. Wielki Mistrz przysyła królowi dwa miecze, rycerze czekają w upale, Litwini uciekają "
  "i wracają, sekretarz króla zrzuca rycerza z konia, Wielki Mistrz ginie; w 1525 r. ostatni Wielki Mistrz w Prusach klęka "
  "przed królem Polski.",
  [("Goście, którzy nie wyszli", "Mapa wybrzeża Bałtyku z papieru (Mazowsze, Prusy, Pomorze, Litwa)", [
     ("Zaproszenie", [
      ("zaproszenie", "PO", "jaz", N,
       "Kurtyna rozsuwa się (0–0,9 s) na papierową mapę: Mazowsze czerwone, Prusy zielone z lasami, Bałtyk na górze. "
       "2,4 s „Polish prince”: zza mapy na Mazowszu wysuwa się książę Konrad w czapce książęcej, macha ręką na zachód; "
       "zawieszka „1226” zjeżdża na nitce. 3,4 s „German knights”: z lewej na nitce zjeżdża trzech rycerzy w białych "
       "płaszczach z czarnym krzyżem, lądują na ziemi chełmińskiej. 5,2 s „pagan neighbours”: w Prusach wyskakują dwaj "
       "Prusowie w futrach z maczugami, rycerze dobywają mieczy, Prusowie chowają się za lasem. GAG 6,6 s „never left”: "
       "rycerz otwiera kufer, z kufra na sprężynie wyskakuje mały zamek z czarną flagą (BOING), Konrad zastyga, tabliczka „?!”. Gagi dodane 29.11 (reżyser: „dodaj więcej gagów”): na „invited” Konrad wita gości tabliczką „WELCOME!”, rycerze lądują w kłębach kurzu, nad Bałtykiem przelatuje mewa.",
       "L: In 1226, a Polish prince invited German knights to fight his pagan neighbours, but they never left."),
      ("panstwo", "PO", "odj", N,
       "Kamera odjeżdża nad całe Prusy. 0,7 s „built a state”: biały arkusz z czarnymi krzyżami rozpełza się po zielonych "
       "Prusach (kawałek po kawałku, szelest papieru). 2,4 s „largest castle”: nad Nogatem wyrasta Malbork z czerwonej cegły, "
       "rośnie i rośnie, GAG: wieża uderza o lambrekin ramy (BONK), wierzchołek się przekrzywia i tak zostaje. 4,5 s „grabbed "
       "Gdańsk”: rycerz zarzuca linę na miasteczko Gdańsk przy ujściu Wisły i ciągnie je w biały arkusz (zgrzyt); GAG: Gdańsk woła „HEY!”.",
       "L: They built a state and the largest castle in the world, then grabbed Gdańsk."),
      ("slub", "PO", "odj", N,
       "Kamera odjeżdża na całą mapę: Polska czerwona, Litwa (ogromna, na wschodzie) i białe Prusy między nimi. 1,0 s "
       "„queen”: na Polsce wysuwa się królowa Jadwiga w koronie (podpis „JADWIGA”); 2,1 s „ruler of Lithuania”: na Litwie "
       "wysuwa się Jagiełło (podpis „JOGAILA OF LITHUANIA”). GAG 3,3 s: oba arkusze zsuwają się i sklejają, z góry zjeżdża "
       "wstęga „JUST MARRIED”; 3,9 s krzyżak w Prusach ściśnięty między nimi przełyka ślinę, kropla potu, tabliczka „UH-OH”; nad Jadwigą i Jagiełłą unoszą się serca.",
       "L: So Poland's queen married the ruler of Lithuania."),
     ]),
   ]),
   ("Grunwald, 15 lipca 1410", "Pole między wsiami Grunwald i Stębark: lasy, wzgórza, upał", [
     ("Dwie armie", [
      ("grunwald", "PO", "odj", N,
       "Mapa składa się w dół, z dołu wyrastają wzgórza, las i pole (0–0,8 s). 0,9 s „1410”: zawieszka „GRUNWALD · 15 JULY "
       "1410” zjeżdża na nitkach. 1,6 s „lined up”: zza lewego wzgórza wyłaniają się rzędy krzyżaków (białe płaszcze, "
       "czarne krzyże, wielka chorągiew Zakonu), 2,2 s zza prawego rzędy Polaków i Litwinów (czerwona chorągiew z białym "
       "orłem, Pogoń). 4,6 s „biggest battles”: kamera odjeżdża na potęgę: rzędy za rzędami, chorągwie łopoczą; w tle jeden "
       "spóźniony krzyżak biegnie dogonić swoich z tabliczką „WAIT!” (dzwoni zbroją).",
       "L: In 1410, everyone lined up at Grunwald for one of medieval Europe's biggest battles."),
      ("miecze", "PŚ", "jaz", N,
       "Wzgórze z namiotem króla (biało-czerwony namiot, chorągiew z orłem). Król Jagiełło w zbroi i koronie, obok sekretarz "
       "Oleśnicki w czarnej sutannie z piórem. 1,4 s „sent”: z lewej wchodzi dwóch heroldów krzyżackich; 2,4 s „two swords”: "
       "unoszą dwa nagie miecze, błysk na ostrzach; 3,2 s „insult”: heroldowie zadzierają nosy, tabliczka „HMPH!”. 4,9 s „said thanks”: król "
       "bierze miecze, tabliczka „THANKS!”. GAG 6,0 s: król podaje oba miecze sekretarzowi, ten ugina się pod ciężarem i "
       "zatacza, tabliczka „OOF”.",
       "L: The Grand Master sent the Polish king two swords as an insult, and the king said thanks."),
      ("upal", "PŚ", "pan", N,
       "Rzędy krzyżaków w hełmach garnczkowych na polu. 0,3–1,2 s słońce na nitce zjeżdża niżej i rośnie, niebo żółknie. "
       "2,1 s „full armour”: z hełmów unosi się para; 4,2 s „for hours”: z góry zjeżdża klepsydra i się przewraca. GAG 4,9 s: "
       "jednemu rycerzowi odskakuje przyłbica (PSST, kłąb pary), rycerz sztywno przewraca się do tyłu (CLONK), tabliczka „HOT!”. GAG 2,2 s „sun”: na hełm lewego rycerza spada jajko i smaży się (skwierczenie).",
       "L: His knights had waited in full armour under the July sun for hours."),
     ]),
     ("Bitwa", [
      ("pogon", "PO", "jaz", N,
       "Pole w pełnym słońcu, kurz. 1,0 s „fled”: jeźdźcy litewscy z Pogonią zawracają i galopują w prawo za kadr (tabliczka „BYE!”); 2,1 s "
       "„chased them”: krzyżacy na koniach gonią ich, jeden unosi tabliczkę „WE WON!”. 4,5 s „came back”: Litwini wpadają "
       "z powrotem z prawej, za nimi polskie chorągwie; krzyżacy hamują, GAG 5,2 s: tabliczka obraca się na nitce na „UH-OH”.",
       "L: The Lithuanians fled, the knights chased them, and then the Lithuanians came back."),
     ]),
   ]),
   ("Wzgórze króla", "Wzgórze z namiotem króla w dymie bitwy (drugie podejście: bliżej, z boku, dym)", [
     ("Szarża na króla", [
      ("sekretarz", "PŚ", "jaz", N,
       "Król stoi na wzgórzu, w tle dym bitwy. 1,0 s „charged”: z lewej szarżuje rycerz Zakonu na koniu, kopia w przód "
       "(tętent). 3,8 s „secretary”: przed króla wyskakuje sekretarz z ułamaną kopią; 4,5 s „knocked him off”: uderza, rycerz "
       "wylatuje z siodła do tyłu z gwiazdkami, koń ucieka za kadr (tabliczka „NOPE.”). GAG 6,1 s: król klepie sekretarza po ramieniu, tabliczka "
       "„PROMOTED!” (Oleśnicki został potem biskupem i kardynałem).",
       "L: One knight charged at the king himself, but the king's secretary knocked him off his horse."),
     ]),
   ]),
   ("Koniec Zakonu", "Pole o zmierzchu (trzecie podejście: wieczór, czerwone niebo, teatr cieni) i Rynek w Krakowie w 1525", [
     ("Wieczór", [
      ("mistrz", "PO", "naj", N,
       "Pole o zachodzie, czerwone niebo, wszystko w cieniu. 1,5 s „Grand Master”: na wzgórzu sylwetka Wielkiego Mistrza "
       "na koniu z chorągwią; 2,5 s „dead”: sylwetka osuwa się z konia (teatr cieni, bez gagu); 3,0 s wielka chorągiew Zakonu "
       "przechyla się i powoli pada, za nią po kolei padają mniejsze chorągwie. Cisza, muzyka milknie.",
       "L: By evening, the Grand Master was dead."),
     ]),
     ("Hołd", [
      ("hold", "PO", "naj", N,
       "Kurtyna-ściemnienie, z dołu wyrastają Sukiennice i kamienice Rynku, tłum; 0,7 s „1525”: zawieszka „KRAKÓW · 1525”. "
       "1,0 s na podwyższeniu z baldachimem król Zygmunt Stary na tronie. 2,8 s „last Grand Master”: z lewej wchodzi Albrecht "
       "w czarnym płaszczu z krzyżem; 4,2 s „knelt”: klęka przed królem, król wyciąga do niego rękę; obok tronu "
       "stoi chorągiew z czarnym orłem (lenno pruskie), straż podrzuca włócznie; GAG 5,4 s „king”: z góry zjeżdża na nitce tabliczka „FINALLY.” i sypie się konfetti; 7,0 s kurtyna się zasuwa "
       "(pętla Shortsa).",
       "L: In 1525, the Order's last Grand Master in Prussia knelt before the Polish king."),
     ]),
   ]),
  ]),
]

# Ujęcia akcji (konflikt na scenie) — mapa tempa (Podręcznik → Metoda filmu, 3); w Shortsie pierwsza w 5 s (rycerze dobywają
# mieczy na Prusów), potem zabór Gdańska, bitwa, pościg i szarża
AKCJA = ["zaproszenie", "panstwo", "grunwald", "pogon", "sekretarz"]
HAK = []
JEZYK = "en"
TEMPO_EN = 2.84  # angielski klon (TEATR): „Pierwszy cesarz” EN, 1233 słowa w 434 s nagrań
SLOWNIE = {"1226": "twelve twenty-six", "1410": "fourteen ten", "1525": "fifteen twenty-five"}
# Shorts: gag na słowie albo w krótkiej pauzie (decyzja K3) — sekundy ponad pauzę po kwestii
WYDLUZ = {"zaproszenie": 0.7, "panstwo": 0.0, "slub": 0.8, "grunwald": 0.2, "miecze": 0.8, "upal": 0.5, "pogon": 0.4,
          "sekretarz": 0.7, "mistrz": 0.9, "hold": 1.8}
PAUZA_PO = {"ujecie": 0.25, "beat": 0.3, "scena": 0.35, "akt": 0.6}
HAK_PAUZA = 1.0
ODDECH_ZWYKLY = 0.2
ODDECH = {"zaproszenie": 0.95}  # szelest rozsuwanej kurtyny zagłusza słowo przed ok. 0,9 s (Publikacja, „Shortsy”)
MAKS_S = 60.0


def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = txt.replace(k, v)
    return txt


LEKTOR = Path(__file__).resolve().parents[4] / "output/grunwald/lektor_en"  # klon głosu autora (lektor_en.py), poza repo
BEZ_NAGRAN = [False]


def nagranie(dzwiek):
    """Długość nagranej kwestii (lektor_en/<klucz>.json) albo None, gdy jeszcze jej nie ma albo tekst się zmienił."""
    txt = kwestia(dzwiek)
    for f in LEKTOR.glob("*.json") if txt and LEKTOR.exists() and not BEZ_NAGRAN[0] else ():
        if f.name.endswith(".slowa.json"):
            continue
        try:
            meta = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            continue
        if meta.get("text") == txt and "duration" in meta:
            return meta["duration"]
    return None


KLUCZ_KWESTII = {}


def okno_tempa(dzwiek, hak=False):
    """(start, długość) kwestii według tempa lektora."""
    txt = kwestia(dzwiek)
    if not txt:
        return (0.0, 0.0)
    if not KLUCZ_KWESTII:
        KLUCZ_KWESTII.update({kwestia(x[5]): x[0] for _n, _t, _o, sc in AKTY for _s, _p, bt in sc for _b, sh in bt for x in sh})
    return (ODDECH.get(KLUCZ_KWESTII.get(txt), ODDECH_ZWYKLY), len(slownie(txt).split()) / TEMPO_EN)


def okno_kwestii(dzwiek, hak=False):
    """(start, długość) kwestii w ujęciu: oddech, potem nagranie lektora — a zanim powstanie, tempo lektora."""
    start, dl = okno_tempa(dzwiek, hak)
    real = nagranie(dzwiek) if dl else None
    return (start, real if real else dl)


def ujecia(akt=None):
    """Płaska lista ujęć: (akt, nr w akcie, klucz, kadr, ruch, sekundy, opis, dźwięk). Sąsiednie ujęcia różnią się co
    najmniej o ¼ s (Podręcznik, „Rytm” 2)."""
    out, prev = [], None
    for n, _, _, sceny in AKTY:
        k = 0
        for si, (_, _, beaty) in enumerate(sceny):
            for bi, (_, shots) in enumerate(beaty):
                for ui, (klucz, kadr, ruch, sec, opis, dzwiek) in enumerate(shots):
                    k += 1
                    if sec is None:
                        granica = ("ujecie" if ui < len(shots) - 1 else "beat" if bi < len(beaty) - 1
                                   else "scena" if si < len(sceny) - 1 else "akt")
                        start, mowa = okno_kwestii(dzwiek)
                        sec = round(start + mowa + PAUZA_PO[granica] + WYDLUZ.get(klucz, 0.0), 1)
                        if prev is not None and abs(sec - prev) < 0.25:
                            sec = round(prev + 0.3, 1)
                    prev = sec
                    if akt is None or akt == n:
                        out.append((n, k, klucz, kadr, ruch, sec, opis, dzwiek))
    return out


def kontrola_rytmu(rows=None):
    """Uwagi o rytmie: (1) samotne krótkie ujęcie (< 3 s) między dwoma długimi; (2) trzy ujęcia z rzędu o długościach
    w przedziale 0,6 s; (3) ujęcie z kwestią bez co najmniej dwóch chwil wydarzeń w sekundach; (4) Shorts dłuższy niż 60 s."""
    import re
    rows = rows or ujecia()
    uw = []
    for i, r in enumerate(rows):
        if 0 < i < len(rows) - 1 and r[5] < 3.0 and rows[i - 1][5] > 6.0 and rows[i + 1][5] > 6.0:
            uw.append(f"{r[2]}: samotne krótkie ujęcie {r[5]} s między {rows[i - 1][5]} a {rows[i + 1][5]} s")
        if i >= 2 and max(x[5] for x in rows[i - 2:i + 1]) - min(x[5] for x in rows[i - 2:i + 1]) < 0.6:
            uw.append(f"{r[2]}: trzy ujęcia z rzędu tej samej długości ({', '.join(str(x[5]) for x in rows[i - 2:i + 1])})")
        if kwestia(r[7]) and len(re.findall(r"\d+(?:,\d+)? s\b", r[6])) < 2:
            uw.append(f"{r[2]}: kwestia bez co najmniej dwóch wydarzeń w opisie")
    total = sum(r[5] for r in rows)
    if total > MAKS_S:
        uw.append(f"Shorts trwa {total:.1f} s — więcej niż {MAKS_S:.0f} s")
    return uw


if __name__ == "__main__":
    rows = ujecia()
    total = sum(r[5] for r in rows)
    mowa = sum(okno_kwestii(r[7])[1] for r in rows)
    t = 0.0
    for r in rows:
        print(f"{r[1]:2d} {r[2]:12s} {r[5]:5.1f} s  od {t:5.1f}  {kwestia(r[7])}")
        t += r[5]
    print(f"razem {len(rows)} ujęć, {total:.1f} s, lektor {mowa:.0f} s ({mowa / total:.0%}), "
          f"słów {sum(len(slownie(kwestia(r[7])).split()) for r in rows)}")
    uw = kontrola_rytmu(rows)
    print(f"kontrola rytmu: {len(uw)} uwag")
    for u in uw:
        print("  -", u)
