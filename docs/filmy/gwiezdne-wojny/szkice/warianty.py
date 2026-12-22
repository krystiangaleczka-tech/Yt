"""Szkice ujęć filmu o początkach „Gwiezdnych wojen”: trzy różne kąty tej samej prawdziwej historii (pula ujęć: pula.py).

A · Everyone Said No to Star Wars        — drabina odmów; 4-5-6 powstały pod naciskiem „nie”, 1-2-3, gdy nikt już nie odmawiał
B · Star Wars Was Episode One. Then It Wasn't. — śledztwo w sprawie numeru; trzech podejrzanych i cyfra, która ucieka
C · Star Wars Is Made of Junk             — proces o kradzież; dowody to cudze skrawki, a z resztek powstaje początek

Każdy szkic ma własną ideę (pole idea_en: pierwsze zdanie filmu) i każdy odpowiada na pytanie reżysera: dlaczego 4-5-6 przed 1-2-3.
"""
from pula import PULA


def w(k, **zmiany):
    """Ujęcie z puli ze zmienioną kwestią, opisem albo łącznikiem."""
    assert k in PULA, k
    return {**PULA[k], **zmiany}


def n(k, m, kadr, ruch, kw, opis, lacz="", *, st=0, ak=0, gag=0, pow_=0, pu=0, ci=0, p="u", sec=None):
    """Ujęcie nowe, tylko w tym szkicu."""
    assert k not in PULA, k
    return dict(k=k, m=m, kadr=kadr, ruch=ruch, kw=kw, opis=opis, lacz=lacz, st=st, ak=ak, gag=gag, pow=pow_, pu=pu, ci=ci,
                p=p, sec=sec, bt=k)


def pula(*klucze):
    return [w(k) for k in klucze]


def zapowiedz(idea, *kolejnosc):
    """Pięć skrótów w podanej kolejności; ideę szkicu mówi pierwszy, długości 0,9/1,3/0,9/1,3/1,7 zostają na miejscach."""
    return [w(f"zap_{nr}", kw=idea if i == 0 else "", sec=sec)
            for i, (nr, sec) in enumerate(zip(kolejnosc, (0.9, 1.3, 0.9, 1.3, 1.7)))]


# ───────────────────────────── A · Everyone Said No to Star Wars ─────────────────────────────
A_EN = "New worlds don't come from inspiration. They come from somebody telling you no."
A = dict(
    kod="a", tytul="A · Everyone Said No to Star Wars",
    idea_en=A_EN, idea_pl="Nowego świata nie rodzi natchnienie, tylko odmowa.",
    podejscie="Drabina odmów. Każde „nie” to papierowe drzwi, które zatrzaskują się Lucasowi przed nosem, i każde zmienia film: brak praw do "
              "Flasha Gordona daje własny świat, brak działu efektów daje własny warsztat, a sprzeciw Foxa zdejmuje numer. Części 4-5-6 "
              "powstają pod naciskiem ciągłych odmów. Na części 1-2-3 trzeba czekać 16 lat, a gdy powstają, nikt już nie potrafi odmówić.",
    mocne="najwięcej akcji i ryzyka, najprostszy bohater do kibicowania, mocny odwrócony finał (wolność okazuje się kłopotem)",
    slabe="wątek numerów wchodzi na dobre dopiero w drugiej połowie; opowieść o wytrwałości jest na YouTube częsta",
    akty=[
        (0, "Zapowiedź", zapowiedz(A_EN, 5, 4, 1, 3, 2)),
        (0, "Aleja zatrzaśniętych bram", [
            n("a_brama", "brama", "PO", "jaz", "George Lucas is walking around Hollywood with a movie nobody can follow.",
              "Zawieszka „1973”: aleja wytwórni w ostrym słońcu; Lucas (podpis) idzie z plikiem kartek, a bramy zatrzaskują się przed nim "
              "falą, zanim zdąży zapukać.", st=1, ak=1, gag=1),
            n("a_odmowy", "brama", "Z", "naj", "His agent doesn't get it, and two studios have already turned him down.",
              "Zbliżenie: Lucas odkleja z nosa odcisk klamki i zapisuje w notesie kolejną kreskę; notes jest z samych kresek.", "dlatego",
              st=1, gag=1),
            n("a_numer", "tablica", "PP", "naj", "But those slammed doors will shape everything, even why the story starts with Episode Four.",
              "Drzwi na nitkach, na każdych numer: 1, 2 i 3 są zabite deskami, a przez czwarte ktoś próbuje wejść razem z walizką.", "ale",
              gag=1),
            n("a_pytanie", "brama", "PŚ", "naj", "So how does the film everyone refused become the film everyone lined up for?",
              "Lucas stoi pod ostatnią bramą; z dziurki od klucza wychodzi kolejka maleńkich widzów i ustawia się za nim.", "dlatego",
              ci=1, gag=1),
            n("a_tytul", "prawa", "TYT", "stat", "It starts with a refusal that had nothing to do with Star Wars.",
              "Karta tytułowa własnym krojem na skrzydle ogromnych drzwi; drzwi się zatrzaskują i tytuł spada na podłogę.", "dlatego",
              ak=1),
        ]),
        (1, "Cudzy bohater", [w("flash_chce")] + pula("flash_odmowa", "flash_dlaczego", "flash_wlasny", "whills_dwie", "whills_agent",
                                                      "forteca", "roboty", "studia_nie", "ladd_tak") + [
            n("a_ladd", "brama", "PŚ", "odj", "So the first yes went to the man, because nobody understood the movie.",
              "Aleja wytwórni: jedna brama uchyla się na szerokość kartki; Lucas wchodzi bokiem, wciągając brzuch, i zostawia w szparze but.",
              "dlatego", pu=1, gag=1)]),
        (2, "Nikt tego nie umie", pula("szkice_krew", "szkic_general", "szkic_syn", "szkic_dziewczyna", "fox_efekty", "ilm_magazyn",
                                       "wojna_film", "fox_stop") + [
            n("a_budzet", "fox", "D", "naj", "When the board finally gave in, he got eight and a half million dollars.",
              "Detal: pieczątka YES rozbija bryłę lodu, z odłamków zostaje jeden mały banknot; Lucas ogląda, czy z drugiej strony nie ma "
              "drugiego.", "ale", st=1, ak=1, gag=1), w("prawa_zabawki")]),
        (3, "Pustynia też mówi nie", pula("pustynia_deszcz", "pustynia_wiatr", "hala_smiech") + [
            n("a_lepiej", "hala_uk", "Z", "naj", "He gave his actors one famous note: do it again, only better.",
              "Zbliżenie: Lucas szepcze przez za wielką tubę, aktorzy kiwają głowami, po czym patrzą po sobie i rozkładają ręce.", "dlatego",
              gag=1)] + pula("ilm_garstka", "szpital") + [
            n("a_przysiega", "szpital", "D", "stat", "He promised himself he would never direct another film.",
              "Scena poważna: detal, dłoń z opaską szpitalną odkłada na szafkę mały wizjer reżyserski.", "dlatego", st=1, pow_=1)]),
        (4, "Pierwsi widzowie", pula("montaz_kosz", "montaz_troje", "pokaz_cisza", "pokaz_depalma", "pokaz_nowy", "kurtz_pomysl",
                                     "kurtz_srodek", "fox_nie", "fox_racja") + [
            n("a_kina", "kino77", "Z", "szarp", "Theaters didn't want it either, so Fox tied it to a movie they did want.",
              "Zbliżenie: właściciel kina ciągnie na sznurku wielką rolkę w kokardzie, a na drugim końcu sznurka, za rogiem, jedzie po bruku "
              "mała, niechciana.", "ale", st=1, gag=1),
            w("kina32")] + pula("premiera_zapomnial", "premiera_kolejka")),
        (5, "Nikt już nie śmie odmówić", pula("fox_drugi", "prawa_splata", "finansuje", "brackett_wejscie", "brackett_duch",
                                               "brackett_smierc", "lucas_sam", "lucas_ojciec") + [
            w("numer_piec", kw="Suddenly the villain needed a past, and the sequel jumped from Episode Two to Episode Five.", lacz="dlatego"),
        ] + pula("liczenie", "trzy_puste", "snieg79", "plan_falsz", "kino_1980", "dopis")),
        (6, "Ostatnie nie", pula("czekanie", "czekanie_dzieci", "tanie", "wielkie") + [
            n("a_sam_sobie", "ranczo", "Z", "naj", "So this time, the man refusing Star Wars was George Lucas.",
              "Zbliżenie: Lucas z ranczem za plecami zatrzaskuje furtkę przed trzema pustymi ramkami; drzwi uderzają go w nos z drugiej "
              "strony.", "dlatego", st=1, gag=1, pu=1)] + pula("dinozaury", "siada", "zna_koniec") + [
            n("a_nikt", "bank", "PP", "odj", "He paid for this one himself, with no shareholders and no studio bosses above him.",
              "Bank: Lucas po obu stronach lady; sam sobie podaje walizkę, sam sobie ściska dłoń i sam otwiera sobie drzwi.", "dlatego",
              gag=1, st=1),
            w("burza97", lacz="ale"),
            n("a_za_daleko", "pokaz99", "PŚ", "naj", "After an early screening, he said he may have gone too far in a few places.",
              "Rząd foteli, cisza, blask gasnącego ekranu; Lucas pośrodku, współpracownicy po bokach bardzo uważnie oglądają własne buty.",
              "ale", st=1, gag=1),
            n("a_cisza", "pokaz99", "Z", "odj", "But who in that room was going to tell him no?",
              "Zbliżenie na puste drzwi na końcu sali: pierwszy raz w filmie stoją otwarte na oścież, a przeciąg porusza papierową klamką.",
              "ale", ci=1, st=1, p="b")] + pula("zwiastun", "jeden_1999") + [
            n("a_rekord", "kino99", "PP", "jaz", "It took twenty-eight million dollars in a single day, and plenty of kids adored it.",
              "Majowa noc: kasjerka zagarnia monety łopatą do śniegu; dzieci w pelerynach z ręczników wybiegają z kina i wbiegają z powrotem.",
              "ale", ak=1, gag=1),
            n("a_bilans", "tablica", "PO", "odj", "The first three had to get past everyone; the next three only had to get past him.",
              "Ściana drzwi na nitkach: z lewej kilkanaście, obitych i popękanych, z prawej jedne, nowe, bez zamka.", "ale", pu=1, st=1),
            n("a_koniec", "brama", "PŚ", "odj", "So if a door slams in your face tonight, listen closely: that's where his galaxy came from.",
              "Pusta aleja o zmierzchu: Lucas przykłada ucho do zatrzaśniętej bramy; z dziurki od klucza sypie się światło gwiazd, światła "
              "rampy gasną.", "dlatego", pu=1, p="a")]),
    ],
    makro=("a_pytanie", "a_bilans", "How does the film everyone refused become the film everyone lined up for?"),
    petle=[
        ("a_numer", "dopis", "Why does the story start with Episode Four?"),
        ("flash_odmowa", "flash_wlasny", "What does he do without Flash Gordon?"),
        ("whills_agent", "ladd_tak", "Will anyone say yes to something nobody understands?"),
        ("szkice_krew", "fox_stop", "Will he ever finish the script?"),
        ("fox_efekty", "a_budzet", "Can he make the movie without an effects department?"),
        ("pustynia_deszcz", "premiera_kolejka", "Will the movie survive its own shoot?"),
        ("ilm_garstka", "montaz_troje", "Can anyone save the footage?"),
        ("kurtz_srodek", "fox_nie", "Will the number make it onto the screen?"),
        ("a_kina", "premiera_kolejka", "Will any theater show it?"),
        ("finansuje", "kino_1980", "Will the sequel ruin him?"),
        ("trzy_puste", "jeden_1999", "Will the three empty places ever be filled?"),
        ("plan_falsz", "kino_1980", "Will the secret hold?"),
        ("a_nikt", "a_bilans", "What happens when nobody can say no?"),
        ("a_cisza", "a_koniec", "Who will tell him no?"),
    ],
    obietnica="kurtz_srodek", proby=["szkice_krew", "szpital", "czekanie", "a_za_daleko"], dowod="a_koniec",
)

# ───────────────────────────── B · Star Wars Was Episode One. Then It Wasn't. ─────────────────────────────
B_EN = "The beginning of a great story is the last thing its author finds."
B = dict(
    kod="b", tytul="B · Star Wars Was Episode One. Then It Wasn't.",
    idea_en=B_EN, idea_pl="Początek wielkiej historii to ostatnia rzecz, jaką znajduje jej autor.",
    podejscie="Śledztwo w sprawie numeru. Ten sam film był w scenariuszu z 1975 r. „Episode One”, w kinie w 1977 r. nie miał numeru, a w 1981 r. "
              "wrócił jako „Episode Four”. Archiwistka z lupą ma trzech podejrzanych: za długi scenariusz, dziecięcy zwyczaj z seriali "
              "i ojca. Papierowa cyfra ucieka jej przez cały film. Winny znajduje się dopiero przy pisaniu dalszego ciągu.",
    mocne="wprost odpowiada na pytanie reżysera i trzyma je od 0:10 do ostatniego zdania; papiery przeczą znanej opowieści; najwięcej faktów, "
          "których widz nie zna",
    slabe="mniej kibicowania bohaterowi, więcej myślenia; o numerach są już filmy na YouTube, więc wygrywamy tylko dowodami i formą",
    akty=[
        (0, "Zapowiedź", zapowiedz(B_EN, 1, 2, 3, 4, 5)),
        (0, "Ten sam film, trzy numery", [
            n("b_premiera", "kino77", "PO", "naj", "The biggest movie of 1977 opens without a number anywhere on the screen.",
              "Zawieszka „1977”: upalny wieczór, kolejka owija kino dwa razy i wchodzi sama za siebie; bileter liczy ludzi na liczydle, aż "
              "liczydło się kończy.", ak=1, gag=1),
            n("b_cztery", "kino81", "PP", "szarp", "But four years later the same movie returns, and now it's Episode Four.",
              "Sala, 1981: z góry spada na linie ogromna papierowa IV i zatrzymuje się nad głowami; widzowie liczą na palcach, komuś wychodzi "
              "cztery dopiero z dłonią sąsiada.", "ale", st=1, ak=1, gag=1),
            n("b_gdzie", "kino81", "Z", "naj", "So where are One, Two and Three? Nobody has seen them, because they don't exist.",
              "Zbliżenie: widz zagląda pod fotel, potem pod sąsiada i wyciąga cudzy kapelusz; w kapeluszu też nie ma.", "dlatego", st=1,
              gag=1),
            n("b_folder", "archiwum", "D", "naj", "And then there's an old script, in a folder with gold letters.",
              "Detal: zielona lampa, teczka ze złotym tłoczeniem sama wysuwa się z szuflady; dłoń archiwistki w białej rękawiczce łapie ją "
              "za róg.", "ale", ak=1),
            n("b_jeden", "archiwum", "Z", "szarp", "It's for this very movie, two years before the premiere, and it says Episode One.",
              "Zbliżenie: strona tytułowa; papierowa I wstaje z kartki, widzi lupę, chwyta kapelusz i ucieka ze stołu.", "ale", st=1, ak=1,
              gag=1, pu=1),
            n("b_pytanie", "tablica", "PP", "naj", "So how does one movie go from One, to nothing, to Four?",
              "Ściana z korkiem: na nitkach wiszą I, puste miejsce i IV; archiwistka odwraca się z lupą, a cyfry za jej plecami zamieniają się "
              "miejscami.", "dlatego", ci=1, gag=1),
            n("b_podejrzani", "tablica", "PŚ", "pan", "There are three suspects: an oversized script, an old TV habit, and a father.",
              "Trzy zakryte portrety na sznurkach: pierwszy wybrzusza się od papieru, drugi śnieży, trzeci stoi tyłem i ciężko oddycha "
              "przez zasłonę.", "dlatego", st=1, gag=1),
            n("b_tytul", "regaly", "TYT", "stat", "The trail begins with a slammed door.",
              "Karta tytułowa własnym krojem na grzbietach teczek; na uderzenie drzwi teczki spadają z półki i zostaje jedna.", "dlatego",
              ak=1),
        ]),
        (1, "Drzwi i dwie strony", [w("flash_chce", kw="George Lucas had loved Flash Gordon serials as a boy, and he wanted to remake them.")] + pula(
            "serial_srodek", "flash_odmowa", "flash_dlaczego", "flash_wlasny", "whills_dwie", "whills_agent",
            "whills_zasiew", "forteca", "roboty", "studia_nie", "ladd_tak", "prawa_zabawki")),
        (2, "Podejrzany pierwszy: za długi scenariusz", [
            w("lucas_wersja", kw="Suspect one: Lucas says he wrote one enormous script, cut it up, and filmed the middle.", lacz="dlatego"),
            n("b_regal", "regaly", "PP", "jaz", "If that's true, the old drafts should fit together like slices of one cake.",
              "Archiwistka zjeżdża na drabinie wzdłuż regałów i zbiera teczki; stawia je na stole jak kawałki tortu, z widelczykiem.",
              "dlatego", st=1, gag=1),
            w("szkic_general", lacz="ale")] + pula("szkic_syn", "szkic_dziewczyna") + [
            n("b_rozne", "archiwum", "PŚ", "naj", "Those aren't slices of one story; they're three different stories.",
              "Archiwistka składa trzy kawałki tortu w całość: jeden jest z kremem, drugi z rybą, trzeci to cegła; odkłada widelczyk.",
              "dlatego", pu=1, gag=1),
            n("b_dwa", "archiwum", "D", "naj", "And the one marked Episode One ends by promising Episode Two, The Princess of Ondos.",
              "Detal: ostatnia strona szkicu z 1975 r.; spod akapitu wychodzi papierowa II, kłania się i biegnie w prawo, naprzód.", "ale",
              ak=1),
            n("b_naprzod", "tablica", "PO", "odj", "So in that script the numbers run forward, and nothing's missing behind them.",
              "Czerwony sznurek na korku biegnie od I do II i dalej w prawo; archiwistka zagląda za lewą krawędź sceny, tam jest tylko "
              "maszynista z kanapką.", "dlatego", st=1, gag=1)] + [
            w("kurtz_nieprawda", kw="And his own producer, Gary Kurtz, said there was never enough material for other movies.",
              lacz="dlatego")] + pula("uczciwie") + [
            n("b_szesc", "regaly", "Z", "naj", "And one undated outline even calls this same movie Episode Six.",
              "Zbliżenie: z cienkiej teczki wychodzi zdyszana VI z walizką i biletem na zły pociąg; archiwistka patrzy na nią, na lupę i znowu "
              "na nią.", "ale", gag=1, st=1),
            n("b_trop1", "tablica", "Z", "szarp", "But notes aren't three finished stories, so the oversized script walks free.",
              "Zbliżenie: archiwistka otwiera drzwiczki klatki z papieru; gruby maszynopis wychodzi, przeciskając się bokiem, i oddaje numer "
              "więzienny.", "ale", st=1, ak=1, gag=1, p="s")]),
        (3, "Podejrzany drugi: zwyczaj z seriali", pula("pustynia_deszcz", "hala_smiech", "ilm_garstka", "szpital", "pokaz_cisza",
                                                       "pokaz_depalma", "pokaz_nowy") + [
            n("b_slowa", "kino77", "D", "naj", "So the opening words you read were among the last ones written.",
              "Detal: pasek z trzema akapitami wjeżdża na szyld kina jak na dach; farba jeszcze kapie bileterowi na czapkę.", "dlatego",
              pu=1, gag=1),
            w("kurtz_pomysl", kw="But Lucas and Kurtz had been playing with a mischievous idea about the title."),
        ] + pula("kurtz_srodek", "kurtz_serial", "fox_nie", "fox_racja") + [
            n("b_zart", "tablica", "PP", "naj", "So suspect two confesses: the middle number was a love letter to walking in late.",
              "Drugi zakryty portret opada: pod nim śnieżący telewizor i chłopiec z płatkami; archiwistka zdejmuje mu kajdanki z papieru "
              "i dosypuje mleka.", "dlatego", st=1, pu=1, gag=1)] + pula("kina32", "premiera_zapomnial", "premiera_kolejka", "fox_drugi")),
        (4, "Podejrzany trzeci: ojciec", pula("finansuje", "brackett_wejscie", "brackett_duch", "brackett_smierc", "lucas_sam",
                                             "lucas_ojciec", "lucas_znika") + [
            n("b_dwojka", "archiwum", "Z", "naj", "The number gave him away, though: early copies still call the sequel Episode Two.",
              "Zbliżenie: archiwistka kładzie obok siebie strony tytułowe; II siedzi spokojnie na swojej linii i je kanapkę.", "ale", st=1,
              gag=1),
            w("numer_piec"),
            n("b_weto", "fox", "PŚ", "szarp", "And this time Fox couldn't object, because the sequel belonged to Lucas.",
              "Ten sam stół: V wchodzi po nim dumnie, zarząd chwyta za krawędź, żeby go przechylić, a stół jest przybity do podłogi; Lucas "
              "chowa młotek za plecy.", "dlatego", st=1, ak=1, gag=1)] + pula("liczenie", "trzy_puste") + [
            n("b_sens", "tablica", "Z", "naj", "Suspect three, then: the beginning wasn't lost, it had only just become necessary.",
              "Trzeci portret: zasłona opada, czarny manekin odwraca się i wyciąga ręce po kajdanki; archiwistka, zamiast go skuć, poprawia mu "
              "kołnierz.", "dlatego", st=1, pu=1, gag=1)] + pula("plan_falsz", "plan_hamill", "kino_1980", "dopis")),
        (5, "Początek na końcu", pula("czekanie", "czekanie_dzieci", "tanie", "wielkie", "dinozaury", "siada", "zna_koniec", "burza97",
                                     "zwiastun", "jeden_1999", "windu", "windu_lata", "luty_2027") + [
            n("b_teczka", "archiwum", "D", "naj", "Lucas had put Episode One on a script back in 1975.",
              "Detal: zielona lampa, ta sama teczka ze złotym tłoczeniem; papierowa I wraca po dachach, wskakuje na stół i zdejmuje kapelusz.",
              "ale", st=1, ak=1),
            n("b_koniec", "archiwum", "Z", "odj", "It took him twenty-four years to find out what was in it.",
              "Zbliżenie: archiwistka zamyka teczkę, gasi lampę; w ciemności przez szparę w teczce świeci jeszcze mała rakieta na drucie.",
              "dlatego", pu=1, p="a")]),
    ],
    makro=("b_pytanie", "dopis", "How does one movie go from One, to nothing, to Four?"),
    petle=[
        ("b_gdzie", "jeden_1999", "Where are One, Two and Three?"),
        ("b_podejrzani", "b_sens", "Which of the three suspects did it?"),
        ("serial_srodek", "kurtz_serial", "What does walking in late have to do with it?"),
        ("flash_odmowa", "flash_wlasny", "What does he do without Flash Gordon?"),
        ("whills_zasiew", "windu", "Why does the name Mace Windy matter?"),
        ("studia_nie", "ladd_tak", "Will anyone say yes?"),
        ("lucas_wersja", "b_trop1", "Is Lucas's own explanation true?"),
        ("pustynia_deszcz", "premiera_kolejka", "Will the movie survive its own shoot?"),
        ("kurtz_srodek", "fox_nie", "Will the number make it onto the screen?"),
        ("fox_drugi", "trzy_puste", "Where will the extra story come from?"),
        ("brackett_duch", "lucas_ojciec", "If he isn't the father, who is the villain?"),
        ("plan_falsz", "kino_1980", "Will the secret hold?"),
        ("czekanie", "siada", "Why did it take sixteen years?"),
        ("zna_koniec", "b_koniec", "Can you write a beginning when everyone knows the end?"),
    ],
    obietnica="b_zart", proby=["b_dwa", "uczciwie", "brackett_smierc", "czekanie"], dowod="b_koniec",
)

# ───────────────────────────── C · Star Wars Is Made of Junk ─────────────────────────────
C_EN = "Nothing new comes from nothing. It comes from scraps nobody thought to put together."
C = dict(
    kod="c", tytul="C · Star Wars Is Made of Junk",
    idea_en=C_EN, idea_pl="Nic nowego nie powstaje z niczego — powstaje ze skrawków, których nikt nie pomyślał połączyć.",
    podejscie="Proces o kradzież. Na stole dowodowym lądują uchwyt lampy błyskowej, złom lotniczy, psia obroża, japoński film i stary serial, "
              "a sąd z powagą bada, czy to jeszcze pożyczka. Najdziwniejszy dowód to cyfra. Numer też był pożyczony, a z resztek pierwszego "
              "filmu powstały kiedyś części 1-2-3.",
    mocne="najładniejszy dla teatru papierowego: każdy dowód to przedmiot, który na naszych oczach zmienia się w coś innego; najwięcej "
          "gagów z rekwizytem",
    slabe="lista dowodów może się rozsypać w ciekawostki; najwięcej ryzyka, że widz zna część z nich; wątek 4-5-6 i 1-2-3 jest jednym z dowodów",
    akty=[
        (0, "Zapowiedź", zapowiedz(C_EN, 6, 4, 3, 1, 5)),
        (0, "Akt oskarżenia", [
            n("c_lampa", "dowody", "D", "naj", "This is an old camera flash handle, and it's about to become a legendary weapon.",
              "Detal: na stół dowodowy spada metalowy uchwyt lampy błyskowej z numerkiem 1; błyska i wszyscy na sali mają w oczach gwiazdki.",
              ak=1, gag=1),
            n("c_zlom", "zlomowisko", "PO", "odj", "This is airplane scrap, and it'll be the cockpit of the fastest ship in the galaxy.",
              "Brzask, cmentarzysko samolotów: dźwig podnosi skrzydło, pod nim śpi stróż; budzi się i podpisuje kwit na wagę.", "dlatego",
              ak=1, gag=1),
            n("c_pies", "ulica_pies", "PP", "jaz", "And this is a dog in a passenger seat, who'll end up as a co-pilot.",
              "Kabriolet na słonecznej ulicy: wielki kudłaty pies siedzi prosto jak człowiek, w pasach, i wystawia łapę przy skręcie.",
              "dlatego", gag=1, ak=1),
            n("c_zarzut", "sala", "PP", "naj", "So here's the charge: George Lucas stole Star Wars, one piece at a time.",
              "Sala sądowa z desek po scenografii: Lucas (podpis) na ławie oskarżonych, kieszenie wypchane, z rękawa wypada mu śrubka.",
              "dlatego", st=1, gag=1),
            n("c_numer", "dowody", "Z", "szarp", "But the strangest exhibit is a number, because his first movie ended up as the fourth.",
              "Zbliżenie: numerek dowodowy 4 leży tam, gdzie powinien 1; woźny przestawia go, numerek wraca na miejsce.", "ale", st=1, gag=1),
            n("c_pytanie", "sala", "PŚ", "naj", "So is it still stealing, if nobody else had ever thought of joining the pieces?",
              "Ława przysięgłych: dwunastu papierowych sędziów przechyla głowy w tę samą stronę, ława przechyla się z nimi.", "dlatego",
              ci=1, gag=1),
            n("c_tytul", "sala", "TYT", "stat", "Exhibit one is a hero who belonged to somebody else.",
              "Karta tytułowa własnym krojem, złożona ze ścinków różnych papierów; młotek sędziego uderza i jedna litera spada.", "dlatego",
              ak=1),
        ]),
        (1, "Dowody: cudza opowieść", [w("flash_chce")] + pula("serial_srodek", "flash_odmowa", "flash_wlasny") + [
            n("c_napis", "telewizor", "D", "naj", "So he kept the best part, the rolling text that told latecomers what they'd missed.",
              "Detal: z telewizora wyjeżdża po podłodze pasek tekstu (litery zatarte); Lucas zwija go w rulon i chowa pod sweter, sweter "
              "zaczyna świecić.", "dlatego", ak=1, gag=1)] + pula("whills_dwie", "whills_agent", "whills_zasiew", "forteca", "roboty",
                                                                 "studia_nie", "ladd_tak", "prawa_zabawki")),
        (2, "Dowody: złom", [w("fox_efekty")] + pula("ilm_magazyn", "wojna_film") + [
            n("c_sklep", "sklep_foto", "PP", "pan", "In London, set decorator Roger Christian found those camera handles in a dusty box.",
              "Sklep fotograficzny: Christian (podpis) zanurza się w pudle po pas; z kurzu wystaje jego dłoń z uchwytem jak z peryskopem.",
              "dlatego", ak=1, gag=1),
            n("c_kokpit", "zlomowisko", "PŚ", "naj", "He filled the cockpit with jet engine parts, because scrap was all they could afford.",
              "Złomowisko: Christian wiezie w taczce pół silnika; pilot starej maszyny siedzi jeszcze w kabinie i uprzejmie podaje mu zegary.",
              "dlatego", st=1, ak=1, gag=1),
            n("c_modele", "sklep_modele", "D", "naj", "Back in California, the spaceships were growing scales made from model tank kits.",
              "Detal: pęseta przykleja do kadłuba lufę, gąsienicę i maleńkiego czołgistę; czołgista salutuje i zostaje.", "dlatego", gag=1),
            n("c_dzwiek", "studio_dzwieku", "PP", "naj", "The hum of that famous weapon is an old projector motor, mixed with a television.",
              "Dźwiękowiec Ben Burtt (podpis) macha mikrofonem przed telewizorem; projektor mruczy jak kot i wchodzi mu na kolana.",
              "dlatego", ak=1, gag=1),
            n("c_maszt", "maszt", "PO", "szarp", "The laser blast is a hammer hitting the steel cable of a radio tower.",
              "Wzgórze o zmierzchu: Burtt uderza młotkiem w odciąg; maszt drży, w całej dolinie gasną i zapalają się okna.", "dlatego",
              ak=1, gag=1),
            n("c_oddech", "studio_dzwieku", "Z", "naj", "And that terrifying breathing is just scuba gear.",
              "Zbliżenie: Burtt z automatem nurkowym w ustach groźnie dyszy do mikrofonu; obok w szklance pływa złota rybka, zachwycona.",
              "dlatego", gag=1),
            n("c_obroza", "ulica_pies", "PŚ", "naj", "Even the dog paid twice: his name was Indiana, and another hero took it.",
              "Kabriolet: pies dostaje od Lucasa kapelusz podróżnika, przymierza go przed bocznym lusterkiem i podnosi brew.", "dlatego",
              gag=1, pu=1),
            n("c_stawka", "sala", "PP", "odj", "But a pile of clever junk isn't a story, and the story refused to come.",
              "Sala sądowa: dowody piętrzą się pod sufit i chwieją; pod stertą Lucas trzyma jedną pustą kartkę.", "ale", st=1, ak=1),
        ]),
        (3, "Skrawki, które nie pasują", [w("szkice_krew", lacz="dlatego", kw="He hated writing; he said that whenever he sat down, he bled on the page.")]
         + pula("szkic_general", "szkic_syn", "szkic_dziewczyna", "ilm_garstka", "szpital", "montaz_kosz", "montaz_troje",
                "pokaz_cisza", "pokaz_depalma", "pokaz_nowy")),
        (4, "Pożyczona cyfra", pula("kurtz_pomysl", "kurtz_srodek", "kurtz_serial", "fox_nie", "fox_racja", "kina32",
                                    "premiera_zapomnial", "premiera_kolejka", "fox_drugi", "prawa_splata")),
        (5, "Ojciec z dwóch skrawków", pula("brackett_wejscie", "brackett_duch", "brackett_smierc", "lucas_sam", "lucas_ojciec") + [
            n("c_sklejone", "dowody", "D", "naj", "He'd glued two old characters together: the dead father, and the man who killed him.",
              "Detal: na stole dwa papierowe cienie; pędzelek kleju, dłoń dociska jeden do drugiego, szew znika.", "dlatego", pu=1, st=1),
            w("numer_piec", kw="So the sequel's title page jumped from Episode Two to Episode Five.", lacz="dlatego")]
         + pula("liczenie", "trzy_puste", "plan_falsz", "kino_1980", "dopis")),
        (6, "Resztki stają się początkiem", pula("lucas_wersja", "kurtz_nieprawda", "czekanie") + [
            w("uczciwie", kw="But what did he have for the beginning? Around fifteen pages of old notes.", lacz="ale", st=1)]
         + pula("wielkie", "dinozaury", "siada", "zna_koniec") + [
            n("c_szuflada", "regaly", "D", "naj", "So he went back to his own leftovers, all the way down to the bottom drawer.",
              "Detal: Lucas po pas w szufladzie, spod niego wylatują ścinki, broda generała, beret i peruka.", "dlatego", ak=1, gag=1)]
         + pula("jeden_1999", "windu", "windu_lata", "luty_2027") + [
            n("c_wyrok", "sala", "PO", "naj", "The verdict, then: every single piece came from somewhere else.",
              "Sala sądowa: przysięgli wstają, dowody na stole świecą; właściciele ustawiają się w kolejce po swoje, ale nikt nie potrafi "
              "wyjąć swojego kawałka.", "dlatego", st=1, gag=1),
            n("c_ale", "dowody", "Z", "odj", "But pull one out, and it goes back to being junk.",
              "Zbliżenie: woźny wyjmuje z układanki uchwyt lampy; blask gaśnie, na dłoni zostaje zwykły kawałek metalu.", "ale", ak=1, pu=1,
              st=1),
            n("c_koniec", "sklep_modele", "PŚ", "odj", "And somewhere there's a drawer full of scraps that nobody has joined yet.",
              "Ciemny stół modelarski: szuflada uchyla się sama, w środku coś świeci; światła rampy gasną, szuflada gaśnie ostatnia.",
              "dlatego", pu=1, p="a")]),
    ],
    makro=("c_pytanie", "c_wyrok", "Is it still stealing if nobody else thought of joining the pieces?"),
    petle=[
        ("c_numer", "dopis", "Why did his first movie end up as the fourth?"),
        ("serial_srodek", "kurtz_serial", "What does walking in late have to do with it?"),
        ("flash_odmowa", "flash_wlasny", "What does he do without Flash Gordon?"),
        ("whills_zasiew", "windu", "Why does the name Mace Windy matter?"),
        ("studia_nie", "ladd_tak", "Will anyone say yes?"),
        ("fox_efekty", "ilm_garstka", "Can junk replace an effects department?"),
        ("c_stawka", "montaz_troje", "Will the pile of junk ever become a story?"),
        ("ilm_garstka", "premiera_kolejka", "Will the movie be finished at all?"),
        ("kurtz_srodek", "fox_nie", "Will the number make it onto the screen?"),
        ("fox_drugi", "lucas_ojciec", "Where will the extra story come from?"),
        ("brackett_duch", "lucas_ojciec", "If he isn't the father, who is the villain?"),
        ("trzy_puste", "jeden_1999", "What will fill the three empty places?"),
        ("uczciwie", "c_szuflada", "Can fifteen pages become three films?"),
        ("c_wyrok", "c_koniec", "Guilty or not?"),
    ],
    obietnica="kurtz_pomysl", proby=["whills_agent", "c_stawka", "szkic_dziewczyna", "uczciwie"], dowod="c_ale",
)

WARIANTY = {"b": B, "a": A, "c": C}
