"""Szkice ujęć filmu o początkach „Gwiezdnych wojen”: trzy różne kąty tej samej prawdziwej historii i hybryda D (pula ujęć: pula.py).

A · Everyone Said No to Star Wars        — drabina odmów; 4-5-6 powstały pod naciskiem „nie”, 1-2-3, gdy nikt już nie odmawiał
B · Star Wars Was Episode One. Then It Wasn't. — śledztwo w sprawie numeru; trzech podejrzanych i cyfra, która ucieka
C · Star Wars Is Made of Junk             — proces o kradzież; dowody to cudze skrawki, a z resztek powstaje początek
D · Star Wars Was Never Planned. The Numbers Prove It. — hybryda reżysera: odmowy z A, numery z B, złom z C, finał o sprzedaży i 7-8-9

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

# ───────────────────────────── D · Star Wars Was Never Planned (hybryda reżysera, 22.12.2026) ─────────────────────────────
# Baza A (odmowy), numeracja z B bez archiwistki, dwa dowody ze złomu z C, nowy akt: 7-8-9, sprzedaż i seriale.
# W kadrze okładki, pieczątki REJECTED, kalendarze i maszynopisy; żadnych statków, logo ani wiernych postaci z filmu.
# Reżyser 25.12.2026: otwarcie teatrem cieni z własnymi sylwetkami i świetlnymi mieczami („ZROB TO OTWARCIE”), prośba o subskrypcję po 1:30 i pod koniec.
D_EN = "You know the secret of Star Wars: the villain is the hero's father."
D = dict(
    kod="d", tytul="D · Star Wars Was Never Planned. The Numbers Prove It.", znaczniki=True, min=500, maks=525,
    idea_en=D_EN, idea_pl="Sekret tej sagi zna każdy, ale nawet on nie był zaplanowany: wielką sagę improwizowano, a dowodem są jej numery.",
    podejscie="Hybryda A + B wskazana przez reżysera. Zaczynamy od maszynopisu z 1975 r. z napisem „Episode One”, a potem idziemy drabiną odmów: "
              "każda pieczątka REJECTED zmienia film i każda zmiana planu zostawia ślad na tej samej okładce. Numer się przekleja, okładka "
              "puchnie, a na końcu odmowę dostaje sam autor. Dwa ostatnie akty odpowiadają, dlaczego Lucas sprzedał firmę i skąd wzięły się części 7-8-9.",
    mocne="jedna oś i jeden rekwizyt od pierwszej do ostatniej klatki; odmowy z A i dowody z B pracują na to samo zdanie; finał domyka początek "
          "(na starcie odsyłają go właściciele cudzego bohatera, na końcu właściciele jego własnego)",
    slabe="bardzo gęsty: ponad 50 lat w ośmiu minutach; dwa ostatnie akty dzieją się głównie przy stołach, więc muszą je nieść rekwizyty: koło sterowe, koperty, nitka i pieczątka",
    akty=[
        (0, "Maszynopis", [
            n("d_sekret", "cienie", "PP", "naj", "You know the secret of Star Wars: the villain is the hero's father.",
              "Teatr cieni od pierwszej klatki: dwie wycięte sylwetki krzyżują świecące miecze na podświetlonym płótnie z gwiazdami; przy „father” "
              "wysoka wyciąga dłoń, a mała cofa się o krok.", ak=1),
            n("d_calosc", "cienie", "PO", "odj", "George Lucas has said the whole story was there from the start.",
              "Kamera odjeżdża i widać, kto trzyma patyki: Lucas przed płótnem macha obiema kukiełkami naraz i jest z siebie bardzo zadowolony.", "dlatego",
              ak=1, gag=1),
            n("d_inny", "cienie", "PP", "szarp", "But in the first script for that movie, the father was somebody else.",
              "Złoczyńca zostaje na patyku z pustą ręką, a z drugiej strony wyskakuje na sprężynie blady duch z tabliczką FATHER; Lucas patrzy to na "
              "jednego, to na drugiego.", "ale", st=1, ak=1, gag=1),
            n("d_cztery", "okienko", "PP", "szarp", "Even the numbers moved: the first movie was Episode One, and now it's Four.",
              "Dłoń Lucasa zrywa z okładki ONE i krzywo przykleja FOUR.", "dlatego", st=1, ak=1, gag=1),
            n("d_pytanie", "okladka", "PP", "odj", "So did Star Wars ever have a plan?",
              "Okładka na całą scenę: spod FOUR wystaje róg ONE; dłoń przygładza go, róg odskakuje z drugiej strony.", "dlatego", ci=1, gag=1),
            n("d_tytul", "prawa", "TYT", "stat", "It starts with a refusal that had nothing to do with Star Wars.",
              "Karta tytułowa własnym krojem na skrzydle ogromnych drzwi; pieczątka REJECTED trafia obok tytułu i tytuł spada na podłogę.",
              "dlatego", ak=1),
        ]),
        (1, "Cudzy bohater", [
            w("flash_chce", kw="George Lucas had loved Flash Gordon serials as a boy, and he wanted to remake them."),
            w("serial_srodek", kw="Back then they came in weekly chapters, so you often walked in halfway through.",
              opis="Zbliżenie: chłopiec zrywa z kalendarza kartkę SATURDAY i biegnie z miską płatków; na ekranie tabliczka CHAPTER 8 i ktoś już "
                   "wisi nad przepaścią; chłopiec wychodzi i sprawdza, czy to na pewno te drzwi."),
            w("flash_odmowa"), w("flash_wlasny"),
            n("d_agent", "pokoj73", "PP", "pan", "But his first attempt was two handwritten pages that his own agent couldn't follow.",
              "Agent czyta kartkę normalnie, bokiem, do góry nogami, w końcu przez lupę od tyłu; oddaje ją dwoma palcami.", "ale", st=1, gag=1),
            w("forteca"),
            w("studia_nie", opis="Aleja wytwórni w ostrym słońcu: z każdej bramy wysuwa się ramię z pieczątką REJECTED; pierwsze dwa stemplują "
                                 "maszynopis, trzecie z rozpędu stempluje Lucasowi kapelusz."),
            w("ladd_tak"), w("prawa_zabawki", kw="Fox even let him keep the sequel rights, because they seemed worthless."),
        ]),
        (2, "Trzy historie i kupa złomu", [
            w("szkice_krew", kw="The trouble was, he hated writing; he said whenever he sat down, he bled on the page."),
            w("szkic_general", m="obsada", opis="Spis ról na całą scenę: przy bohaterze maszyna wybija GENERAL, AGE 60; Lucas dokleja kartce siwą "
                                                "brodę i kartka od razu się garbi."),
            w("szkic_syn", m="obsada", opis="Gruba kreska przekreśla GENERAL, broda spada, wyżej wskakuje ARTIST; kartka dostaje beret i oddaje "
                                            "ołówek, jakby to był miecz."),
            n("d_jeden", "okladka", "Z", "naj", "This is the Star Wars script from January 1975, and it says Episode One.",
              "Zbliżenie: czerwona okładka ze złotym tłoczeniem uchyla się na białą stronę tytułową, w rogu kartka z kalendarza JANUARY 1975; reszta liter zatarta, czytelne "
              "tylko EPISODE ONE.", "dlatego"),
            n("d_dwa", "okladka", "D", "szarp", "Its last page even promises Episode Two.",
              "Detal: strony kartkują się same do końca; na ostatniej wyskakuje EPISODE TWO, a kartka pod nią jest pusta.", "dlatego", ak=1),
            w("szkic_dziewczyna", m="obsada", opis="Zbliżenie: ARTIST przekreślony, HE poprawione na SHE; przekreśleń jest już tyle, że ołówek "
                                                   "szuka wolnego miejsca na odwrocie."),
            n("d_trzy", "okladka", "PO", "odj", "Those aren't slices of one master plan; they're three different stories.",
              "Trzy okładki próbują złożyć się jak puzzle; żaden brzeg nie pasuje, Lucas ukradkiem podpiłowuje jedną pilnikiem do paznokci.",
              "ale", st=1, ak=1, gag=1),
            n("sub_liczba", "widownia", "PO", "naj", "Another number: eighty-eight percent of my last film's watch time came from people who aren't subscribed.",
              "Widownia tego teatru od tyłu, sto krzeseł: dwanaście osób podnosi czerwoną kartkę, osiemdziesiąt osiem siedzi z pustymi rękami; na "
              "kurtynie wielkie 88%.", "dlatego", st=1, gag=1),
            n("sub_prosba", "widownia", "PP", "naj", "So please like, comment and subscribe; it really helps this little theater grow.",
              "Na scenę zjeżdżają na sznurkach serce, dymek i czerwona tabliczka SUBSCRIBE; pieczątka przybija na niej YES, a czerwone kartki podnosi cała "
              "widownia.", "dlatego", ak=1, gag=1),
            w("fox_efekty"), w("ilm_magazyn"), w("fox_stop"),
            n("d_budzet", "fox", "D", "naj", "When the board finally gave in, he got eight and a half million dollars.",
              "Detal: pieczątka YES rozbija bryłę lodu, z odłamków zostaje jeden mały banknot; Lucas ogląda, czy z drugiej strony nie ma "
              "drugiego.", "ale", st=1, ak=1, gag=1),
            n("d_lampa", "sklep_foto", "Z", "naj", "So in London, set decorator Roger Christian turned an old camera flash handle into a legendary weapon.",
              "Zakurzony sklep fotograficzny: z wielkiego pudła wynurza się Christian (podpis) z samym uchwytem lampy; uchwyt błyska, cały sklep "
              "mruży oczy, a metka z ceną dalej wisi.", "dlatego", ak=1, gag=1),
            n("d_kokpit", "zlomowisko", "PO", "jaz", "And the ship's cockpit was filled with jet engine parts, because scrap was all they could afford.",
              "Brzask, cmentarzysko samolotów: Christian pcha taczkę zegarów i rur; spod skrzydła wygląda stróż i dokłada mu własny budzik.",
              "dlatego", st=1, ak=1, gag=1, pu=1),
        ]),
        (3, "Strach Foxa", [
            w("pustynia_deszcz"),
            w("hala_smiech", opis="Hala pod Londynem: technicy z filiżankami czytają scenariusz na głos, po jednej linijce; herbata tryska im "
                                  "nosem, a kartki schną na sznurku."),
            w("ilm_garstka", opis="Magazyn w upale: same otwarte skrzynie i wentylatory; na stole kilka gotowych klatek pod szklanym kloszem, a "
                                  "rachunek rozwija się aż za drzwi."),
            w("szpital"), w("montaz_kosz"), w("montaz_troje"),
            w("kurtz_pomysl", kw="But Lucas and his producer, Gary Kurtz, still had one mischievous idea for the title page.",
              opis="Montażownia: Kurtz (podpis) i Lucas chichoczą nad okładką i zasłaniają ją łokciami, gdy ktoś przechodzi; spod łokcia "
                   "wystaje kawałek cyfry."),
            w("kurtz_srodek", m="okladka", opis="Detal okładki: palce przymierzają wycięte z papieru III, IV i V; każda po kolei odkleja się "
                                                "i zjeżdża na brzeg stołu."),
            w("kurtz_serial", kw="It would feel like those Saturday chapters: you walk in, and you've already missed the start."),
            w("fox_nie", opis="Gabinet: okładka z IV jedzie po długim stole; na jej końcu spada pieczątka REJECTED wielka jak fortepian "
                              "i stempluje cyfrę, stół i krawat prezesa."),
            w("kina32", kw="So in 1977, it opened with no number at all, in just thirty-two theaters."),
            w("premiera_kolejka", kw="Even so, the line went around the block, and Lucas had forgotten it was opening day.", lacz="ale",
              opis="Ulica: kolejka skręca za róg i ustawia się sama za sobą; w barze naprzeciwko Lucas z hamburgerem ogląda się dopiero, gdy "
                   "ktoś zabiera mu krzesło."),
        ]),
        (4, "Z dwójki na piątkę", [
            w("fox_drugi"),
            w("finansuje", kw="But the sequel was his, so he paid for it himself, and a flop could ruin him.", lacz="ale"),
            w("brackett_wejscie"),
            w("brackett_duch", opis="Zbliżenie: z wałka maszyny wysuwa się spis ról; linijka FATHER jest półprzezroczysta i unosi się nad "
                                    "kartką, a VILLAIN stoi kilka wierszy niżej i udaje, że się nie znają."),
            w("brackett_smierc"), w("lucas_sam"),
            w("lucas_ojciec", m="obsada", opis="Detal: ołówek łączy łukiem dwie linijki spisu ról, VILLAIN i FATHER; kartka sama składa się na "
                                               "pół i linijki nachodzą na siebie co do litery."),
            n("d_skok", "okladka", "PP", "szarp", "But two title pages survive from April 1978: one says Episode Two, one Episode Five.",
              "Dwie białe strony tytułowe pod tą samą datownikową pieczątką APRIL 1978, na jednej TWO, na drugiej FIVE; dłoń dociska FIVE pięścią i od "
              "uderzenia THREE i FOUR spadają z półki w tle.", "ale",
              st=1, ak=1, gag=1, pu=1),
            n("d_wniosek", "kalendarz", "Z", "naj", "The dates suggest the father did that, though we found no quote from Lucas saying so.",
              "Kalendarz 1978: nitka łączy kartkę FATHER z kartką FIVE; dłoń otwiera teczkę QUOTES, a w środku siedzi tylko mól i wzrusza "
              "skrzydłami.", "ale", gag=1),
            w("liczenie", m="okladka", opis="Dwie okładki obok siebie: na jednej FIVE, na drugiej puste miejsce po numerze; karteczka FOUR sama "
                                            "sfruwa z góry i przykleja się krzywo."),
            w("trzy_puste", m="kalendarz", opis="Szeroko: na ścianie obok kalendarza wiszą trzy puste okładki, tak wielkie, że Lucas musi się "
                                                "schylić, żeby pod nimi przejść."),
            w("dopis", kw="So in April 1981, the first movie finally had a Four pasted onto it.",
              opis="Detal: kabina projekcyjna; dłoń operatora wkleja w starą taśmę świeży pasek z napisem EPISODE IV, a z projektora wylatuje "
                   "obłoczek kurzu z 1977 r."),
            w("lucas_wersja"),
            w("kurtz_nieprawda", m="polka", opis="Zbliżenie: Kurtz otwiera wielkie pudło po maszynopisie; w środku jedna mała kartka i mól ze "
                                                 "sceny z kalendarzem."),
            n("d_szostka", "polka", "PP", "naj", "And one undated, handwritten outline even calls this same movie Episode Six.",
              "Magazyn scenariuszy: z półki zsuwa się żółty blok w linie, zapisany ręcznie, EPISODE ONE do EPISODE SIX jedno pod drugim; datownik szuka na nim daty i w końcu stempluje znak "
              "zapytania.", "dlatego", st=1, gag=1),
            w("uczciwie", m="polka", opis="Z najwyższej półki zjeżdża na sznurku jedyna cienka teczka; kurz na niej jest grubszy od teczki."),
            n("d_notatki", "okladka", "D", "naj", "But notes aren't finished scripts, so the past still had to be invented.",
              "Detal: cienka teczka wsunięta pod okładkę EPISODE ONE; dłoń otwiera okładkę i strony w środku są białe, jedna po drugiej.", "ale",
              st=1, pu=1),
        ]),
        (5, "Szesnaście lat", [
            w("czekanie", kw="Then, after the third film, he stopped, and the wait lasted sixteen years.",
              opis="Kalifornia: huśtawka na dębie, pory roku przesuwają się na szynach; trzy puste okładki stoją przy skrzynce na "
                               "listy i żółkną."),
            w("czekanie_dzieci", opis="Lucas buja huśtawkę, dziecko w kartonowym pudełku robi „ziuum”; wiatr przerzuca strony pustych okładek "
                                      "przy skrzynce."),
            w("wielkie", kw="The beginning needed enormous cities, and nobody could build models that big."), w("dinozaury"),
            w("jeden_1999", opis="Majowa noc: namioty na chodniku, latarki; z dachu kina zjeżdża na linie pierwsza z trzech okładek, już z "
                                 "napisem EPISODE ONE, i wszyscy podnoszą głowy."),
        ]),
        (6, "Cztery miliardy", [
            n("d_nie2008", "okienko", "PP", "szarp", "With six films done, he ruled out Seven, Eight and Nine: there isn't any story, he said.",
              "Zawieszka „2008”: rząd okienek podawczych, ale teraz za szybą siedzi sam Lucas; stempluje REJECTED na VII, VIII i IX i opuszcza roletę CLOSED.",
              "dlatego", st=1, ak=1, gag=1),
            n("d_dwanascie", "kalendarz", "D", "naj", "Yet he'd once planned twelve movies, and by 1980 he'd cut that to nine.",
              "Detal: kartki kalendarza lecą wstecz do 1980 i 1978; na jednej przekreślone 9, na drugiej przekreślone 12, a ołówek nie ma już gumki.",
              "ale", gag=1),
            n("d_sniadanie", "sniadanie", "PO", "pan", "But when Disney's boss, Bob Iger, asked over breakfast if he'd ever sell, Lucas said not yet.",
              "Zawieszka „MAY 2011”: pusta restauracja, jeden stolik; przed Bobem Igerem (podpis) mały jogurt, przed Lucasem omlet większy od talerza. "
              "Spod serwetki Igera wysuwa się róg umowy, Lucas przykrywa go omletem.", "ale", st=1, ak=1, gag=1),
            n("d_telefon", "ranczo12", "PP", "jaz", "Seven months later, it was Lucas who picked up the phone.",
              "Zima na wzgórzu: siedem kartek z kalendarza odlatuje z dębu; Lucas wyciąga słuchawkę ze skrzynki na listy, a sznur owija się "
              "wokół całej huśtawki.", "ale", ak=1, gag=1),
            n("d_sterowanie", "umowa12", "PŚ", "szarp", "He wanted to sell the company and still steer the story, so talks collapsed twice.",
              "Iger ciągnie okładkę do siebie, a Lucas trzyma przykręcone do niej koło sterowe; obaj lądują na podłodze, siadają i lądują drugi raz.",
              "ale", st=1, ak=1, gag=1),
            n("d_zmiana", "okienko", "PO", "jaz", "By then he'd taken back his no: he'd started a new trilogy and talked to the actors.",
              "Noc przy własnym okienku: Lucas podnosi roletę CLOSED, zdrapuje REJECTED z trzech okładek i chowa je pod sweter; sweter robi się "
              "kwadratowy.", "ale", st=1, ak=1, gag=1),
            n("d_corka", "ranczo12", "PŚ", "naj", "But a trilogy takes ten years, and with a daughter coming, he chose to be a father.",
              "Ta sama huśtawka: Lucas wiesza na niej kartkę RESERVED; kalendarz na dziesięć lat zwija się w rulon i toczy ze wzgórza.", "ale",
              st=1, gag=1, pu=1),
            n("d_sprzedaz", "umowa12", "PO", "odj", "So in 2012 he sold all of Lucasfilm to Disney, for about four billion dollars.",
              "Zawieszka „OCTOBER 2012”: szklany stół nad miastem; Lucas odkręca koło sterowe, kładzie obok klucze i okładkę grubą od naklejek, a z "
              "drugiej strony wjeżdża umowa na wózku widłowym.", "dlatego", st=1, ak=1, gag=1, pu=1),
            n("d_prawa", "umowa12", "D", "naj", "And inside that deal were the sequel rights that had once seemed worthless.",
              "Detal: z podszewki kapelusza wypada na stół ta sama cieniutka kartka, którą kiedyś zmieciono do kosza; szkło pod nią pęka od ciężaru.",
              "dlatego", ak=1, gag=1),
            n("d_ochrona", "umowa12", "Z", "naj", "He wanted a giant to protect it.",
              "Zbliżenie: ogromna dłoń w mankiecie bardzo delikatnie nakrywa okładkę parasolem.", "dlatego"),
            n("d_doradca", "ranczo12", "PP", "naj", "But the giant took the wheel: he could still advise, but nobody had to listen.",
              "Wzgórze: Lucas na huśtawce krzyczy rady do słuchawki ze skrzynki na listy; sznur ciągnie się po trawie i kończy wtyczką, której nikt nie "
              "podłączył.", "ale", st=1, gag=1, pu=1),
            n("d_siodemka", "umowa12", "D", "szarp", "And giants don't buy things to lock them away: Episode Seven was announced that very same day.",
              "Detal: atrament na umowie jeszcze mokry, a na okładce już ląduje SEVEN i odbija podpis w lustrze.", "dlatego", ak=1, gag=1),
        ]),
        (7, "Odmowa dla autora", [
            n("d_koperty", "narada", "PO", "jaz", "Lucas had given Disney his outlines for three new films: exactly three copies.",
              "Długi stół w półmroku: Lucas kładzie trzy koperty z lakiem dokładnie w kręgu lampy, poprawia każdą o milimetr i liczy je jeszcze raz.",
              "dlatego", ak=1, gag=1),
            n("d_konspekty", "umowa12", "PŚ", "pan", "In his memoir, Iger writes that Disney bought them with no duty to use them.",
              "Iger uprzejmie przyjmuje konspekty, oprawia je w piękną ramkę, wiesza i odwraca obrazem do ściany.", "ale", st=1, ak=1, gag=1),
            n("d_akapity", "polka", "Z", "naj", "But Kathleen Kennedy, who ran Lucasfilm next, remembers only a couple of paragraphs.",
              "Magazyn scenariuszy: Kennedy (podpis) otwiera gruby segregator SEVEN, EIGHT, NINE; w środku dwa papierowe akapity i ten sam mól, już "
              "z walizką.", "ale", st=1, gag=1),
            n("d_obietnica", "umowa12", "D", "naj", "Either way, Bob Iger says, Lucas took that purchase as a quiet promise.",
              "Detal: z umowy zwisa luźna nitka; Lucas zawiązuje ją sobie na palcu na pamiątkę, a drugi koniec nie jest do niczego przywiązany.",
              "ale", st=1),
            n("d_spotkanie", "narada", "PP", "odj", "Then, at an early meeting about Seven, he learned the story wasn't his.",
              "Ten sam stół: ktoś rozkłada na nim nową okładkę SEVEN, wielką jak obrus; Lucas podnosi róg i szuka pod spodem swoich trzech kopert.",
              "ale", st=1, ak=1),
            n("d_zdrada", "okienko", "Z", "stat", "The same memoir says Lucas felt betrayed: the last rejection in this story hit its author.",
              "Zbliżenie: okienko podawcze, przy którym w 2008 r. sam stemplował; teraz stoi po drugiej stronie szyby. Nitka zsuwa się z palca, a "
              "pieczątka opada powoli i bez dźwięku.", "dlatego", st=1, pu=1, pow_=1, ci=1),
            n("d_nowego", "pokaz15", "PO", "odj", "And when he finally saw it, in Iger's telling, his verdict was: there's nothing new.",
              "Pusta sala, jeden fotel, snop światła z tyłu. Na kolanach Lucasa leży okładka SEVEN: gładka, bez jednej naklejki i bez jednego "
              "przekreślenia; szuka na niej palcem choć jednego rogu do oderwania.", "dlatego", st=1),
            n("d_trzy2026", "ranczo26", "PO", "jaz", "But ask him today, and he says he had three more movies to make.",
              "Niskie słońce, pusta huśtawka: wiatr wyciąga spod swetra siwego Lucasa trzy puste okładki; goni je po wzgórzu z rolką taśmy.", "ale",
              st=1, ak=1, gag=1),
            n("sub_final", "widownia", "PP", "naj", "Before the final count, please hit like and subscribe, and tell me: plan, or improvisation?",
              "Ta sama widownia: na scenę wjeżdżają dwa pudełka na głosy, PLAN i IMPROVISATION, a nad nimi wisi tabliczka SUBSCRIBE; kartki lecą do obu.",
              "dlatego", st=1, gag=1),
            n("d_bilans", "kalendarz", "PO", "szarp", "One became Four, Two became Five, and twelve became nine, then six, then nine again.",
              "Kalendarz wielki jak kurtyna klapie jak tablica odlotów: przy każdym słowie przeskakuje cyfra; dłonie z klejem i nożyczkami nie "
              "nadążają i na końcu przyklejają się do siebie.", "dlatego", ak=1, gag=1),
            n("d_plan", "okladka", "PO", "odj", "So was there ever a plan? There were several, and every single one got crossed out.",
              "Okładka z 1975 r., gruba jak cegła: naklejki odrywają się jedna po drugiej, FOUR, FIVE, TWELVE, NINE, aż zostaje pierwsze ONE.",
              "dlatego", st=1, ak=1, pu=1),
            n("d_pojedynek", "wulkan", "PO", "jaz", "But one handwritten line survived, and in 2005, Obi-Wan fought Anakin Skywalker.",
              "Kładka na sznurkach nad pasami papierowej lawy: Obi-Wan i Anakin zderzają miecze od pierwszej klatki, Anakin przelatuje saltem nad przeciwnikiem.",
              "ale", st=1, ak=1),
            n("d_ojciec05", "wulkan", "PP", "odj", "The hero's father became the villain, twenty-seven years after Lucas wrote it down.",
              "Miecz Anakina wpada do lawy, a jego cień na skale rośnie i staje się zakapturzonym złoczyńcą z otwarcia; na sznurku zjeżdża odręczna kartka: FATHER, łuk, VILLAIN. Cień przecina mieczem środek kadru, a wypalone połówki rozjeżdżają się i odsłaniają maszynę do pisania.",
              "dlatego", st=1, ak=1, pu=1),
            n("d_koniec", "maszyna75", "D", "naj", "You get told no, cross out the number, and type the next page.",
              "Biurko z maszyną, na której powstał pierwszy scenariusz: dłonie wkręcają czystą kartkę, czcionka wybija EPISODE i staje; kursor światła czeka na "
              "numer, lampa gaśnie.", "dlatego", pu=1, p="a"),
        ]),
    ],
    makro=("d_pytanie", "d_plan", "Did Star Wars ever have a plan?"),
    petle=[
        ("d_inny", "brackett_duch", "If the villain wasn't the father, who was?"),
        ("d_cztery", "dopis", "Who turned One into Four?"),
        ("serial_srodek", "kurtz_serial", "Why do those weekly chapters matter?"),
        ("flash_odmowa", "flash_wlasny", "What does he do without Flash Gordon?"),
        ("d_agent", "ladd_tak", "Will anyone say yes to something nobody understands?"),
        ("prawa_zabawki", "d_prawa", "What will those worthless rights be good for?"),
        ("szkice_krew", "fox_stop", "Will he ever finish the script?"),
        ("fox_efekty", "d_kokpit", "Can he make it without an effects department?"),
        ("pustynia_deszcz", "premiera_kolejka", "Will the movie survive its own shoot?"),
        ("ilm_garstka", "montaz_troje", "Can anyone save the footage?"),
        ("kurtz_srodek", "fox_nie", "Will the number make it onto the screen?"),
        ("finansuje", "d_sprzedaz", "Will owning everything pay off?"),
        ("brackett_duch", "lucas_ojciec", "If he isn't the father, who is the villain?"),
        ("lucas_ojciec", "d_ojciec05", "When do we finally see the father become the villain?"),
        ("trzy_puste", "jeden_1999", "Will the three empty places ever be filled?"),
        ("d_nie2008", "d_siodemka", "Then where did Episode Seven come from?"),
        ("d_sniadanie", "d_sprzedaz", "Will he ever let it go?"),
        ("d_koperty", "d_zdrada", "What will they do with his own ending?"),
    ],
    obietnica="d_skok", proby=["fox_stop", "szpital", "lucas_wersja", "uczciwie"], dowod="d_plan",
)

WARIANTY = {"d": D, "a": A, "b": B, "c": C}
