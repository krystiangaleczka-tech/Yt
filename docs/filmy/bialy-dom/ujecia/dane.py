"""Rozpiska Shortsa „USA vs Great Britain — When the White House Burned” (teatr papierowy w pionie 9:16, EN, ≤ 60 s).

Reżyser 29.11.2026: „zrób mi shorts tak jak robiliśmy w Grunwald, ale teraz dla USA vs Great Britain, jak chcieli podpalić
White House”. Z trzech kątów wybrał 1 („Zemsta za Toronto”): w 1813 r. Amerykanie palą parlament w Yorku (dziś Toronto),
w 1814 r. Brytyjczycy idą na Waszyngton — milicja ucieka spod Bladensburga, Dolley Madison nie wychodzi bez portretu
Washingtona, oficerowie zjadają obiad z prezydenckiego stołu i palą Biały Dom i Kapitol, nazajutrz tornado ich wygania,
a nad Fort McHenry flaga przetrwała 25 godzin ostrzału i powstał hymn (księga: decyzje B1–B4).

Przepis Shortsa jak w „Grunwaldzie” (Podręcznik → Publikacja, „Shorts rysowany od zera w pionie”):
- **najwyżej 60 s**, pętla: kurtyna rozsuwa się na starcie i zasuwa na końcu; lektor wchodzi po szeleście kurtyny (0,95 s);
- **lektor prawie bez przerw**: oddech 0,2 s, pauza po kwestii 0,25–0,6 s, gag na słowie, które obraz bierze dosłownie,
  albo w krótkiej pauzie (WYDLUZ);
- obraz pionowy 9:16: scena w otworze ramy (y 118–1000 kadru 720 × 1280), u góry zaczepka na lambrekinie, pod lampkami rampy
  duże napisy, napisy w kadrze grube i duże (pod telefon).

ujęcie: (klucz, kadr, ruch, sekundy, opis wydarzenia, dźwięk)
- klucz — funkcja ujęcia `s_<klucz>` w output/bialy-dom/ujecia.py;
- kadr: PO plan ogólny, PP plan pełny, PŚ plan średni, Z zbliżenie, D detal; ruch: stat, naj, odj, pan, jaz;
- sekundy None: z kwestii (oddech + nagranie lektora albo słowa / TEMPO_EN + pauza + WYDLUZ);
- dźwięk zaczynający się od „L:” to kwestia lektora po angielsku; sekundy w opisie liczone od początku ujęcia z tempa
  lektora — w rysunku wydarzenia stoją na słowach prawdziwego nagrania (`<klucz>.slowa.json`, scena_bd.sl).
"""
import json
from pathlib import Path

N = None
AKTY = [
 (1, "Biały Dom w ogniu",
  "Wojna 1812 r.: USA najeżdżają Kanadę, w 1813 r. palą parlament w Yorku (Toronto); w sierpniu 1814 r. Brytyjczycy oddają "
  "„przysługę”: milicja ucieka spod Bladensburga, Dolley Madison ratuje portret Washingtona, oficerowie zjadają obiad "
  "z prezydenckiego stołu i palą Biały Dom i Kapitol, nazajutrz tornado przegania ich z miasta, a we wrześniu flaga nad "
  "Fort McHenry przetrwała 25 godzin ostrzału i adwokat napisał wiersz, który stał się hymnem USA.",
  [("Wojna o Kanadę", "Papierowa mapa Wielkich Jezior i wybrzeża Atlantyku (USA, Kanada Brytyjska, jeziora, Chesapeake)", [
     ("Najazd i York", [
      ("kanada", "PO", "jaz", N,
       "Kurtyna rozsuwa się (0–0,9 s) na papierową mapę: Stany Zjednoczone granatowe na południu, Kanada Brytyjska czerwona "
       "na północy, Wielkie Jeziora i Atlantyk jasne, wysuwają się chorągiewki USA i Wielkiej Brytanii, na dole gwiazdka Waszyngtonu. 1,1 s „1812”: zawieszka „1812” "
       "zjeżdża na nitce. 1,8 s „declared war”: zza lasu w Stanach wysuwa się trzech żołnierzy USA (granatowe kurtki, czarne "
       "czaka, muszkiety), nad nimi tabliczka „WAR!”. 3,6 s „invaded Canada”: żołnierze maszerują na północ przez rzekę "
       "Niagara na czerwoną Kanadę. GAG 4,4 s: zza sosen w Kanadzie wyskakują kanadyjski milicjant w czerwonej czapce (tuque) "
       "z tabliczką „SORRY!” i redcoat; Amerykanie zawracają i uciekają na południe w kłębach kurzu.",
       "L: In 1812, America declared war on Britain and invaded Canada."),
      ("york", "PO", "naj", N,
       "Kamera najeżdża na północny brzeg jeziora Ontario: miasteczko York, dwa ceglane budynki parlamentu Górnej Kanady. "
       "0,4 s „1813”: zawieszka „1813”. 1,2 s „Americans”: przez jezioro przypływa łódź z żołnierzami USA, wyskakują "
       "z pochodniami. 1,8 s „burned the parliament”: budynki parlamentu zajmują się ogniem, płomienie rosną, dym. 2,8 s "
       "„today's Toronto”: tabliczka „YORK” obraca się na nitce i zostaje „TORONTO”. GAG 3,8 s: zza lasu wysuwa się "
       "brytyjski oficer w czerwonym mundurze z notesem, zapisuje piórem, tabliczka „NOTED.”.",
       "L: In 1813, the Americans burned the parliament in York, today's Toronto."),
      ("zemsta", "PO", "jaz", N,
       "Kamera jedzie po mapie na południe, do Zatoki Chesapeake: Maryland, Wirginia, Waszyngton nad Potomakiem, Baltimore. "
       "0,5 s „1814”: zawieszka „AUGUST 1814”. 1,3 s „British”: z Atlantyku do zatoki wpływają trzy brytyjskie okręty "
       "z banderami, fale. 2,4 s „Washington”: nad Waszyngtonem wyrasta mały Biały Dom z tabliczką „WASHINGTON”. 3,4 s "
       "„return the favour”: na pierwszym okręcie redcoat unosi ogromną zapałkę; GAG 4,4 s: zapałka trze o burtę "
       "i zapala się (FWOOSH), tabliczka „PAYBACK!”; nad zatoką przelatuje mewa.",
       "L: So in 1814, the British came to Washington to return the favour."),
     ]),
   ]),
   ("Bladensburg, 24 sierpnia 1814", "Pole nad rzeką z mostem, domy Bladensburga, letnie niebo", [
     ("Wyścigi", [
      ("bladensburg", "PO", "pan", N,
       "Mapa schodzi w dół, z dołu wyrastają pole, rzeka z mostem i domy Bladensburga (0–0,8 s); zawieszka "
       "„BLADENSBURG · 24 AUG 1814”. 0,6 s: z lewej redcoaci odpalają rakiety Congreve’a — rakiety lecą łukiem nad rzeką "
       "z dymem i iskrami. 1,6 s „militia”: na prawym brzegu milicjanci USA w cywilnych ubraniach i okrągłych kapeluszach "
       "z muszkietami; 2,4 s „ran so fast”: rakieta pęka nad nimi, milicjanci zawracają i biegną w prawo, kapelusze lecą "
       "w górę. 4,0 s „Bladensburg Races”: z góry zjeżdża meta wyścigu — szarfa „BLADENSBURG RACES” na dwóch słupkach; "
       "GAG 5,0 s: pierwszy milicjant zrywa taśmę mety, zjeżdża flaga w szachownicę, tabliczka „NEW RECORD!”.",
       "L: At Bladensburg, the American militia ran so fast it was called the Bladensburg Races."),
     ]),
   ]),
   ("Dom Prezydenta", "Salon i jadalnia Białego Domu (pierwsze podejście do domu: wnętrza, dzień i wieczór)", [
     ("Portret i obiad", [
      ("portret", "PŚ", "jaz", N,
       "Salon Białego Domu: kremowe ściany z pilastrami, wysokie okno z czerwonymi zasłonami, za oknem dym; na ścianie "
       "w złotej ramie wielki portret George’a Washingtona. 0,3 s „Dolley Madison”: z prawej wchodzi Dolley Madison w turbanie "
       "z piórem i sukni z wysokim stanem (podpis „DOLLEY MADISON”). 1,2 s „wouldn't leave”: z lewej wbiega żołnierz USA "
       "z tabliczką „RUN!”; Dolley kręci głową i wskazuje portret, tabliczka „NOT WITHOUT GEORGE!”. 3,2 s „portrait”: "
       "odźwierny w liberii rozbija ramę młotkiem (TRZASK), płótno wypada z ramy. GAG 4,4 s: Dolley porywa płótno i wybiega "
       "w lewo, Washington na płótnie przewraca oczami, pusta rama przekrzywia się na ścianie, tabliczka „PHEW!”.",
       "L: Dolley Madison wouldn't leave the White House without George Washington's portrait."),
      ("obiad", "PŚ", "naj", N,
       "Jadalnia Białego Domu wieczorem: długi stół z białym obrusem, pieczony indyk, szynka, chleb, wino, świeczniki, "
       "żyrandol; przy nakryciu karteczka „MR. PRESIDENT”. 0,6 s „British”: z lewej wchodzą admirał Cockburn (granatowy "
       "mundur, złote epolety, bikorn; podpis „ADMIRAL COCKBURN”) i dwóch oficerów w czerwonych mundurach. 2,0 s „dinner”: "
       "z indyka unosi się para. 3,2 s „ate it”: oficerowie siadają za stołem i jedzą — indyk w trzech kęsach zostaje "
       "kośćmi, chleb znika (MLASK). 4,2 s „toasted him”: unoszą kieliszki, BRZDĘK, tabliczka „TO THE PRESIDENT!”. GAG "
       "5,2 s: najgrubszy oficer czka (tabliczka „HIC!”), podskakuje i odchyla się do tyłu.",
       "L: The British found the dinner still on the President's table, ate it, and toasted him."),
     ]),
   ]),
   ("Waszyngton w ogniu i w burzy", "Biały Dom i Kapitol z zewnątrz (drugie podejście: noc i pożar; trzecie: burza nazajutrz)", [
     ("Pożar", [
      ("pozar", "PO", "odj", N,
       "Noc nad Waszyngtonem: księżyc i gwiazdy na nitkach; pośrodku Biały Dom z piaskowca (bez portyków, jak w 1814 r.), "
       "po prawej na wzgórzu Kapitol — dwa skrzydła z niskimi kopułami i drewniany łącznik. 0,3 s „Then”: z lewej "
       "wbiegają redcoaci z pochodniami. 1,0 s „burned the White House”: w oknach Białego Domu zapala się blask ognia, "
       "z dachu buchają płomienie. 2,4 s „the Capitol”: kamera odjeżdża, płonie też Kapitol; ogień rośnie do końca ujęcia, "
       "iskry i dym, kamera drży. GAG 3,6 s: jeden redcoat wynosi kapelusz prezydenta i wkłada go na głowę, tabliczka "
       "„SOUVENIR!”.",
       "L: Then they burned the White House and the Capitol."),
     ]),
     ("Tornado", [
      ("tornado", "PO", "pan", N,
       "Następny dzień, zielonkawe burzowe niebo; Biały Dom osmalony, bez dachu, z resztkami płomieni. 0,4 s „next day”: "
       "zawieszka „25 AUGUST”. 1,2 s „tornado”: z góry zjeżdża papierowa trąba powietrzna i wiruje przez scenę, leje deszcz, "
       "płomienie syczą i gasną. 2,6 s „hit the city”: trąba porywa dwóch redcoatów i armatę, kręcą się w powietrzu. 3,6 s "
       "„British left”: pozostali redcoaci uciekają w lewo, trzymając czaka. GAG 4,6 s: porwany redcoat spada z nieba na "
       "uciekających i biegnie z nimi, tabliczka „TIME TO GO!”.",
       "L: The next day, a tornado hit the city, and the British left."),
     ]),
   ]),
   ("Baltimore, wrzesień 1814", "Port w Baltimore: Fort McHenry na cyplu, woda, okręty (noc → świt) i pokład statku", [
     ("Flaga", [
      ("mchenry", "PO", "naj", N,
       "Port w Baltimore nocą: na cyplu gwiaździsty Fort McHenry z ceglanych wałów, przed nim woda, z lewej brytyjskie okręty; "
       "księżyc i gwiazdy. 0,4 s: zawieszka „BALTIMORE · SEPTEMBER 1814”, 0,7 s i 1,5 s: nad wodą lecą rakiety z czerwoną smugą. 2,2 s „shelled Fort McHenry”: okręty strzelają, bomby lecą łukiem "
       "i pękają nad fortem w gwiazdy, czerwone smugi rakiet. 3,4 s „25 hours”: księżyc odjeżdża na nitce w lewo, z prawej "
       "zjeżdża słońce, niebo jaśnieje (świt). 5,0 s „the flag was still there”: nad fortem wjeżdża w górę ogromna flaga USA "
       "(15 gwiazd, 15 pasów) i łopocze. GAG 6,4 s: brytyjski marynarz na okręcie patrzy przez lunetę, tabliczka "
       "„STILL THERE?!”, luneta mu opada.",
       "L: Three weeks later, they shelled Fort McHenry for 25 hours, but at dawn, the flag was still there."),
      ("hymn", "PŚ", "odj", N,
       "Pokład małego amerykańskiego statku rozejmowego o poranku, za relingiem woda, w tle fort z wielką flagą. 0,4 s "
       "„lawyer”: Francis Scott Key w czarnym fraku wysuwa się przy relingu (podpis „FRANCIS SCOTT KEY, LAWYER”), patrzy na "
       "flagę. 1,4 s „wrote a poem”: pisze piórem na kartce, z kartki wylatują nuty. 3,2 s „national anthem”: nuty krążą, "
       "nad fortem wybuchają fajerwerki, z góry zjeżdża tabliczka „THE STAR-SPANGLED BANNER”. GAG 4,8 s: brytyjski marynarz "
       "obok zaczyna nucić melodię (nuty z ust), łapie się na tym, milknie i rozgląda się, tabliczka „OOPS.”. 6,2 s kurtyna się zasuwa (pętla Shortsa).",
       "L: A lawyer watching it wrote a poem that became America's national anthem."),
     ]),
   ]),
  ]),
]

# Ujęcia akcji (konflikt na scenie) — mapa tempa (Podręcznik → Metoda filmu, 3); w Shortsie pierwsza w ok. 2 s (żołnierze USA
# ruszają na Kanadę), potem pożar Yorku, flota, ucieczka spod Bladensburga, pożar, tornado i ostrzał fortu
AKCJA = ["kanada", "york", "zemsta", "bladensburg", "portret", "pozar", "tornado", "mchenry"]
HAK = []
JEZYK = "en"
TEMPO_EN = 3.05  # angielski klon w tempie Shortsa (Grunwald 29.11: 136 słów w 43,8 s nagrań po TEATR_TEMPO=1.08)
SLOWNIE = {"1812": "eighteen twelve", "1813": "eighteen thirteen", "1814": "eighteen fourteen", "25": "twenty-five"}
# Shorts: gag na słowie albo w krótkiej pauzie — sekundy ponad pauzę po kwestii
WYDLUZ = {"kanada": 0.8, "york": 0.4, "zemsta": 0.8, "bladensburg": 0.8, "portret": 1.1, "obiad": 0.6, "pozar": 1.3,
          "tornado": 0.6, "mchenry": 0.9, "hymn": 1.6}
PAUZA_PO = {"ujecie": 0.25, "beat": 0.3, "scena": 0.35, "akt": 0.6}
HAK_PAUZA = 1.0
ODDECH_ZWYKLY = 0.2
ODDECH = {"kanada": 0.95}  # szelest rozsuwanej kurtyny zagłusza słowo przed ok. 0,9 s (Publikacja, „Shortsy”)
MAKS_S = 60.0


def kwestia(dzwiek):
    return dzwiek[2:].strip() if dzwiek.startswith("L:") else ""


def slownie(txt):
    import re
    for k, v in sorted(SLOWNIE.items(), key=lambda kv: -len(kv[0])):
        txt = re.sub(rf"(?<![\w-]){re.escape(k)}(?![\w-])", v, txt)
    return txt


LEKTOR = Path(__file__).resolve().parents[4] / "output/bialy-dom/lektor_en"  # klon głosu autora (lektor_en.py), poza repo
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
