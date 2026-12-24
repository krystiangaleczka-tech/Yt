"""Fakty i źródła filmu o Jobsie i Gatesie (stąd biorą je FAKTY.md i projekt w Studio).

Status: VERIFIED — co najmniej dwa niezależne źródła albo słowa samego uczestnika u wydawcy; UNVERIFIED — jedno źródło albo źródła wtórne;
DISPUTED — źródła się różnią, lektor mówi to z zastrzeżeniem.
Sprawdzone 24.12.2026 wyszukiwarką: znam treść, którą podała z tych stron, samych stron nie otwierałem (sieć tej sesji ich nie wpuszcza).
"""

ZRODLA = {  # id: (tytuł, autor albo wydawca, rodzaj, adres)
    "s_fortune_wizyta": ("When Steve met Bill: It was a kind of weird seduction visit", "Fortune, 2011; fragment biografii W. Isaacsona", "książka przez magazyn", "https://fortune.com/2011/10/24/when-steve-met-bill-it-was-a-kind-of-weird-seduction-visit/"),
    "s_folklore_xerox": ("A Rich Neighbor Named Xerox", "Andy Hertzfeld, Folklore.org", "relacja świadka", "https://folklore.org/A_Rich_Neighbor_Named_Xerox.html"),
    "s_applesoft": ("Applesoft BASIC", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/Applesoft_BASIC"),
    "s_ms_founded": ("Microsoft founded", "History.com", "prasa popularna", "https://www.history.com/this-day-in-history/april-4/microsoft-founded"),
    "s_apple_founded": ("Jobs and Wozniak Found Apple Computer", "EBSCO Research Starters", "opracowanie", "https://ebsco.com/research-starters/computer-science/jobs-and-wozniak-found-apple-computer"),
    "s_randka": ("Found Footage: The Macintosh Software Dating Game (1983)", "Engadget; nagranie w Internet Archive", "nagranie z epoki", "https://archive.org/details/macintosh-dating-game"),
    "s_machistory_ms": ("Microsoft's mixed Relationship with Apple", "Mac History", "opracowanie", "https://mac-history.net/microsofts-relationship-with-apple/"),
    "s_chm_parc": ("Xerox PARC", "Computer History Museum", "muzeum", "https://www.computerhistory.org/revolution/input-output/14/348"),
    "s_stanford_parc": ("The Xerox PARC Visit", "Stanford University, Making the Macintosh", "uczelnia", "https://web.stanford.edu/dept/SUL/sites/mac/parc.html"),
    "s_cw_mac": ("Apple's Macintosh: 30 years doomed", "Computerworld", "prasa", "https://www.computerworld.com/article/1491733/apple-s-macintosh-30-years-doomed.html"),
    "s_time_mac": ("Too Many Apples on the Shelf", "TIME, 1985", "magazyn z epoki", "https://time.com/archive/6708201/computers-too-many-apples-on-the-shelf"),
    "s_abc_fired": ("When Steve Jobs Got Fired By Apple", "ABC News", "prasa", "https://abcnews.com/Technology/steve-jobs-fire-company/story?id=14683754"),
    "s_showdown": ("Showdown at Apple: John Sculley vs. Steve Jobs", "Mac History", "opracowanie", "https://mac-history.net/showdown-at-apple-john-sculley-vs-steve-jobs/"),
    "s_newsweek85": ("Jobs Talks About His Rise and Fall", "Newsweek, 29.09.1985; wywiad z Jobsem", "relacja człowieka, z epoki", "https://www.newsweek.com/jobs-talks-about-his-rise-and-fall-207016"),
    "s_licencja": ("Apple-Microsoft deal to use Mac's UI", "Cult of Mac", "opracowanie", "https://www.cultofmac.com/apple-history/apple-microsoft-deal"),
    "s_reuters": ("Apple's lawsuit against Microsoft in 1988", "Thomson Reuters, blog prawniczy", "opracowanie prawnicze", "https://legal.thomsonreuters.com/blog/1988-apple-sues-microsoft/"),
    "s_wiki_proces": ("Apple Computer, Inc. v. Microsoft Corp.", "Wikipedia (mapa do źródeł)", "encyklopedia", "https://en.wikipedia.org/wiki/Apple_Computer,_Inc._v._Microsoft_Corp."),
    "s_hol": ("Bill Gates waited for an hour in Steve Jobs' office lobby", "Luxury Launches; słowa inżyniera NeXT Randy'ego Adamsa", "relacja świadka, wtórnie", "https://luxurylaunches.com/celebrities/bill-gates-waited-for-an-hour-in-steve-jobs-office-11022025.php"),
    "s_next_nie": ("Steve Jobs and NeXT: Genesis of the new Apple", "MacDailyNews; za biografią W. Isaacsona i InfoWorld", "książka przez prasę", "https://macdailynews.com/2011/11/07/steve-jobs-and-next-genesis-of-the-new-apple/"),
    "s_1991": ("Steve Jobs and Bill Gates' first joint interview", "Cult of Mac; za Fortune, sierpień 1991", "opracowanie", "https://www.cultofmac.com/apple-history/steve-jobs-bill-gates-first-interview"),
    "s_w95": ("Windows 95 launch", "Microsoft, oś czasu; Computer History Museum", "dokument spółki, muzeum", "https://news.microsoft.com/announcement/launch-of-windows-95/"),
    "s_next93": ("NeXT quits making computers", "Cult of Mac", "opracowanie", "https://www.cultofmac.com/apple-history/next-inc-quits-making-computers"),
    "s_pbs": ("Triumph of the Nerds, part III (zapis)", "PBS, 1996", "zapis programu", "https://www.pbs.org/nerds/part3.html"),
    "s_cbs": ("Steve Jobs and Bill Gates: It's complicated", "CBS News, 2015", "prasa, wywiad z Gatesem", "https://www.cbsnews.com/news/steve-jobs-and-bill-gates-its-complicated/"),
    "s_wynik97": ("Apple Reports Fourth Fiscal Quarter Results", "Apple, 1997; kopia MacTech", "dokument spółki", "https://preserve.mactech.com/content/md1-apple-reports-fourth-fiscal-quarter-results-0"),
    "s_chm_next": ("NeXT: Steve Jobs' dot com IPO that never happened", "Computer History Museum", "muzeum", "https://computerhistory.org/blog/next-steve-jobs-dot-com-ipo-that-never-happened/"),
    "s_boston": ("Steve Jobs: My worst and stupidest staging event", "Fortune, 2011; fragment biografii W. Isaacsona", "książka przez magazyn", "https://fortune.com/2011/10/24/steve-jobs-my-worst-and-stupidest-staging-event/"),
    "s_ms97": ("Komunikat Microsoftu o umowie z Apple", "Microsoft, 6.08.1997", "dokument spółki", "https://news.microsoft.com/1997/08/06/"),
    "s_getamac": ("The story of the Get a Mac ads", "Fortune, 2016", "magazyn", "https://fortune.com/2016/12/09/apple-get-a-mac-ads/"),
    "s_d5": ("The Steve Jobs I Knew", "Walt Mossberg, AllThingsD", "relacja świadka", "https://allthingsd.com/20121005/the-steve-jobs-i-knew/"),
    "s_abc_wizyta": ("Relacja z ostatniej wizyty Gatesa u Jobsa", "ABC News; za biografią W. Isaacsona", "książka przez prasę", "https://abcnews.com/Technology/story?id=14797701"),
    "s_list": ("Dying Jobs kept letter from Gates at bedside", "CBS News, 2012; za The Telegraph", "prasa, słowa Gatesa", "https://www.cbsnews.com/news/dying-jobs-kept-letter-from-gates-at-bedside/"),
}

V, U, D = "VERIFIED", "UNVERIFIED", "DISPUTED"
FAKTY = [  # (id, ujęcia, twierdzenie, źródła, status, uwaga i jak mówi to lektor)
    ("dzwonili", "hak_nigdy", "Jobs i Gates nie zamilkli po awanturach: Jobs dzwonił z przeprosinami w 1996 r. i z propozycją zgody w 1997 r., a w 2011 r. rozmawiali u niego w domu.", ["s_cbs", "s_boston", "s_abc_wizyta"], V, "Założenie z pomysłu („ze sobą nie rozmawiali”) źródła obalają. Film prostuje je w haku i pyta, dlaczego szło tak trudno."),
    ("basic", "bas_fix, bas_kupno", "BASIC Wozniaka w Apple II nie liczył ułamków, więc Apple kupiło licencję na BASIC Microsoftu.", ["s_applesoft"], V, "Lektor mówi „the fix”. Kwoty 31 000 USD nie podaje, bo źródło pisze „podobno”."),
    ("wiek_firm", "bas_kupno", "Microsoft powstał 4.04.1975, Apple 1.04.1976.", ["s_ms_founded", "s_apple_founded"], V, "Odpowiedź na pytanie reżysera: Microsoft nie powstał po Jobsie, był starszy."),
    ("wizyta", "sea_lot, sea_pokaz, sea_potrzeba", "Jobs przyjechał do Microsoftu pokazać Maca; Gates nazwał to „weird seduction visit” i streścił ton: nie potrzebuję cię, ale może pozwolę ci wziąć udział.", ["s_fortune_wizyta"], V, "Słowa Gatesa w biografii Isaacsona. Lektor streszcza je z „Gates remembered”."),
    ("ludzie", "sea_ludzie", "Microsoft miał przy Macu więcej ludzi niż Apple.", ["s_fortune_wizyta"], V, "Tak mówił Gates."),
    ("randka", "haw_randka", "Na zjeździe sprzedawców na Hawajach w październiku 1983 r. Jobs poprowadził „Macintosh Software Dating Game”, a jednym z trzech kawalerów był Gates.", ["s_randka"], V, "Jest nagranie."),
    ("pytania", "pyt_pytania", "Człowiek Microsoftu wypytywał o wnętrze Maca, a Hertzfeld ostrzegł Jobsa, że szykują podróbkę.", ["s_folklore_xerox", "s_machistory_ms"], V, "Relacja jednego świadka, powtórzona w opracowaniach."),
    ("windows83", "win_pokaz", "Microsoft zapowiedział Windows w listopadzie 1983 r., ok. dwa miesiące przed premierą Maca.", ["s_folklore_xerox", "s_machistory_ms"], V, "Miejsce zapowiedzi źródła podają różnie, więc lektor go nie podaje."),
    ("awantura", "hak_krzyk, wez_krzyk, sas_sam", "Jobs kazał ściągnąć Gatesa „immediately” i krzyczał na niego przy ok. dziesięciu ludziach Apple.", ["s_folklore_xerox", "s_fortune_wizyta"], V, "Liczba dziesięciu z biografii Isaacsona."),
    ("sasiad", "sas_zdanie, sas_telewizor", "Gates odpowiedział, że obaj mieli bogatego sąsiada Xeroksa, a gdy się włamał po telewizor, okazało się, że Jobs już go ukradł.", ["s_folklore_xerox"], D, "Świadek zaznaczył później, że mógł pomylić dwa spotkania. Lektor mówi „the story goes”."),
    ("parc", "par_bilet, par_mysz, par_pol", "Xerox pokazał Apple swoje laboratorium w grudniu 1979 r. w zamian za prawo kupna 100 000 akcji Apple; inżynierowie Apple sporo dodali od siebie, a Lisa i Mac ruszyły wcześniej.", ["s_chm_parc", "s_stanford_parc"], V, "Cena akcji w źródłach: 1–1,05 mln USD, więc bez kwoty."),
    ("spadek", "mac_spadek", "Mac zaczął dobrze (ok. 70 000 sztuk do końca kwietnia 1984 r.), potem sprzedaż mocno spadła.", ["s_cw_mac", "s_time_mac"], V, "O „owacji na stojąco” nie ma tu słowa: nie znalazłem potwierdzenia."),
    ("sculley", "syb_winny, syb_glosowanie", "Jobs próbował odsunąć Sculleya, zarząd poparł Sculleya i odebrał Jobsowi kierowanie Makiem (kwiecień–maj 1985).", ["s_abc_fired", "s_showdown"], V, "Że Jobs sam ściągnął Sculleya do Apple: wiedza ogólna, powtarzana w opracowaniach."),
    ("syberia", "syb_budynek, syb_telefon", "Jobs dostał biuro w prawie pustym budynku po drugiej stronie ulicy i nazwał je „Siberia”; miał jeden, dwa telefony dziennie i po kilku godzinach wracał do domu przygnębiony.", ["s_newsweek85", "s_showdown"], V, "Jego własne słowa z września 1985 r. Sculley temu zaprzeczał: mówił, że proponował mu projekty."),
    ("odejscie", "syb_odejscie", "Jobs odszedł z Apple 16 albo 17 września 1985 r.", ["s_abc_fired", "s_showdown"], V, "Lektor mówi „in September 1985”."),
    ("grozba", "pod_grozba", "Gdy prawnicy Apple zagrozili pozwem, Gates zapowiedział Sculleyowi, że Microsoft przestanie robić programy na Maca.", ["s_licencja", "s_machistory_ms"], V, "Dwa opracowania, dokumentu nie widziałem. „With Jobs gone” to nasze zestawienie dat."),
    ("licencja", "pod_podpis", "W listopadzie 1985 r. (21 albo 22) Apple podpisało licencję na elementy wyglądu Maca w Windows; Windows 1.0 trafiło do sprzedaży 20 listopada.", ["s_licencja", "s_reuters", "s_wiki_proces"], V, "Stąd „that same week”."),
    ("wyrok", "sad_pozew, sad_kat", "Apple pozwało Microsoft w 1988 r.; w lipcu 1989 r. sędzia uznał, że licencja obejmuje 179 ze 189 spornych elementów, a w 1994 r. apelacja to utrzymała.", ["s_reuters", "s_wiki_proces"], V, "Pozostałych dziesięciu nie dało się chronić prawem autorskim."),
    ("hol", "next_hol, next_zajety", "Jobs trzymał Gatesa w holu NeXT ok. godziny, choć nie był zajęty.", ["s_hol"], U, "Słowa inżyniera NeXT podane wtórnie; biografia podobno mówi o pół godzinie. Lektor: „up to an hour”."),
    ("odmowa", "next_odmowa", "Gates odmówił pisania programów na NeXT wulgarnym zdaniem dla prasy.", ["s_next_nie"], V, "Za kurtynką, bez cytatu."),
    ("wywiad91", "sal_kanapa, d5_dwoje", "Wspólne wywiady dali tylko dwa: w 1991 r. dla Fortune, w domu Jobsa, i w 2007 r. na konferencji D5.", ["s_1991", "s_d5"], V, ""),
    ("w95", "w95_kolejka", "Sklepy otwierały się o północy 24.08.1995, a przed nimi stały kolejki po Windows 95.", ["s_w95"], V, ""),
    ("next93", "next_koniec", "NeXT przestało robić komputery w lutym 1993 r.", ["s_next93"], V, "W filmie po 1995 r., dlatego lektor mówi „had given up”."),
    ("gust", "sma_tv", "W programie PBS z 1996 r. Jobs powiedział, że jedyny problem Microsoftu to brak gustu.", ["s_pbs", "s_cbs"], V, ""),
    ("przeprosiny", "sma_telefon, sma_powod", "Potem zadzwonił do Gatesa przeprosić, ale tylko za to, że powiedział to publicznie.", ["s_cbs"], V, "Słowa Jobsa i Gatesa."),
    ("strata", "app_tonie", "Apple straciło w roku obrotowym 1997 ok. 1 mld USD.", ["s_wynik97"], V, "W tym jednorazowe odpisy, także za zakup NeXT."),
    ("next_kupno", "app_powrot", "Apple kupiło NeXT (ogłoszenie 20.12.1996) i Jobs wrócił.", ["s_chm_next", "s_next93"], V, ""),
    ("umowa97", "app_wojna, app_telefon, app_umowa", "W 1997 r. Jobs zadzwonił do Gatesa; umowa zamknęła spór o patenty, Microsoft dał 150 mln USD i pięć lat Office na Maca.", ["s_boston", "s_ms97"], V, "„Too weak to win” to nasz skrót stanu firmy."),
    ("boston", "bos_twarz, bos_buczenie, bos_zero", "Na Macworld w Bostonie Gates pojawił się na ogromnym ekranie, sala buczała, a Jobs prosił, żeby porzucić myśl, że Apple wygra tylko wtedy, gdy Microsoft przegra. Sam nazwał to najgorszą inscenizacją w życiu.", ["s_boston"], V, "Pomidor i kubki to nasz żart, nie zdarzenie."),
    ("reklamy", "rek_pc", "Od 2006 r. reklamy Apple pokazywały peceta jako niezgrabnego pana w garniturze.", ["s_getamac"], V, ""),
    ("pieklo", "pie_woda, pie_rep, pie_butelka", "W 2007 r. Jobs powiedział, że iTunes na Windows to jak szklanka lodowatej wody dla kogoś w piekle; Gates za kulisami przedstawił się jako przedstawiciel piekła, a Jobs podał mu zimną wodę.", ["s_d5"], V, "Relacja gospodarza konferencji."),
    ("beatles", "d5_piosenka", "Zapytany o ich znajomość, Jobs przywołał piosenkę Beatlesów o wspomnieniach dłuższych niż droga przed nami.", ["s_d5"], V, "Tekstu piosenki nie cytujemy."),
    ("wizyta11", "k_furtka, k_drzwi, k_trzy", "Wiosną 2011 r. Gates przyszedł tylną furtką i otwartymi drzwiami kuchni; rozmawiali ponad trzy godziny.", ["s_abc_wizyta", "s_cbs"], V, ""),
    ("przyznania", "k_gates, k_jobs, k_ale", "Gates przyznał, że model „cała maszyna z jednej firmy” też może działać, Jobs odpowiedział, że model Gatesa też zadziałał. Potem każdy dodał biografowi swoje zastrzeżenie.", ["s_abc_wizyta"], V, ""),
    ("list", "hak_list, k_list, k_koniec", "Gates napisał do Jobsa list o tym, że powinien być dumny z tego, co zrobił, i z dzieci; żona Jobsa powiedziała mu, że Jobs trzymał go przy łóżku.", ["s_list", "s_cbs"], V, "Wiemy to od Gatesa. „No record that he argued” znaczy tylko tyle, że nikt o sporze nie wspomina."),
]


def tabela():
    st = {V: "potwierdzone", U: "niepewne", D: "sporne"}
    L = ["# Fakty filmu o Jobsie i Gatesie", "", "Plik tworzy `python3 docs/filmy/jobs-gates/fakty.py`; poprawki wpisuj w `fakty.py`.", "",
         "Sprawdzone 24.12.2026 wyszukiwarką. Samych stron nie otwierałem, bo sieć tej sesji ich nie wpuszcza: znam z nich to, co podała "
         "wyszukiwarka. Przed nagraniem lektora warto przeczytać u źródła fakty „niepewne” i „sporne”.", "",
         "| Fakt | Status | Źródła | Uwagi i jak mówi to lektor | Ujęcia |", "|---|---|---|---|---|"]
    for _i, uj, tw, zr, s, uw in FAKTY:
        L.append(f"| {tw} | {st[s]} | {', '.join(f'[{ZRODLA[z][1].split(';')[0].split(',')[0]}]({ZRODLA[z][3]})' for z in zr)} | {uw} | `{uj}` |")
    L += ["", "## Wymyślone przez nas", "",
          "Telefon ze sznurka, włamywacze pod willą Xeroksa, kartki lecące na głowę, peryskop z okularami, popcorn, roślina rosnąca w holu, kurtynka na "
          "twarzy Gatesa, tonący budynek, pomidor, szklanka podawana w zapadnię, tabliczki BUT… i kostka z dyskietką na stole w kuchni. To obrazy, nie "
          "zdarzenia. Żadna postać nie dostaje zmyślonego cytatu."]
    return "\n".join(L) + "\n"


if __name__ == "__main__":
    from pathlib import Path
    Path(__file__).with_name("FAKTY.md").write_text(tabela(), encoding="utf-8")
    print({s: sum(f[4] == s for f in FAKTY) for s in (V, U, D)}, len(ZRODLA), "źródeł")
