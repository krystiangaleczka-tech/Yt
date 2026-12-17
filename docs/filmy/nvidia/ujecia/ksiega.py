"""Story Bible, księga świata i warsztat filmu o firmie NVIDIA (szkic A · „One Free Card”)."""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from dane import ujecia  # noqa: E402

_ROWS = ujecia()
_REF = {u[2]: f"d{u[0]:02d}_{u[1]:02d}" for u in _ROWS}


def ref(klucz):
    return _REF[klucz]


def od(klucz, zapowiedz=False):
    akt, nr = next((u[0], u[1]) for u in _ROWS if u[2] == klucz)
    return ((["d00_*"] if zapowiedz else []) + [_REF[u[2]] for u in _ROWS if u[0] == akt and u[1] >= nr]
            + [f"d{a:02d}_*" for a in sorted({u[0] for u in _ROWS}) if a > akt])


WARSZTAT = json.loads((HERE.parent / "warsztat.json").read_text(encoding="utf-8"))

BIBLIA = {
    "premise": ("Historia tego, jak firma od kart graficznych, która w 2009 r. odmówiła ojcu AI jednej darmowej karty "
                "i trzy razy otarła się o bankructwo, stała się jedynym dostawcą krzemu dla rewolucji AI — bo nigdy nie wyłączyła "
                "swojego 30-dniowego zegara paranoi i odmówiła zabicia „bezużytecznej” platformy CUDA."),
    "tone": ("Satyryczny teatr papierowy o ostrym rytmie i chłodnym humorze fizycznym, z twardą granicą tonu: "
             "sceny zwolnień (1996), szczerości przed szefem Segi (1996) oraz krachu i samotnej obrony CUDA (2008) są całkowicie poważne — bez gagów i puzonu."),
    "style": ("Paper Theatre 2.5D rysowany w 100 % kodem Pythona na najnowszym silniku uklad.py + papier.py. "
              "Paleta własna filmu: chłodny łupkowy granat (#121B2B), szmaragd krzemu (#46B964), bursztynowy neon knajpy lat 90., "
              "mroźny błękit Toronto i ostra czerwień pieczątek oraz krachu. Zero arkuszy z poprzednich filmów."),
    "rules": ("Zasady z 8.12.2026: średnio 5–6,5 s na ujęcie, 1–2 konkretne akcje w ujęciu, 0 cięć w środku ujęcia, "
              "zapowiedź 5 × ~1 s, zbliżenia i detale ≥ 25 %, 100 % zgodność ekran–lektor, brak logo firm trzecich (napisy teatralne), "
              "cztery rodzaje źródeł (książki, podcasty, dokumenty SEC, prasa z epoki)."),
    "characters": ("Jensen Huang (W1 młody 1993–2000 w koszuli i krawacie; W2 dojrzały 2004–2024 w czarnej skórzanej kurtce), "
                   "Chris Malachowsky, Curtis Priem, Don Valentine (Sequoia), Shoichiro Irimajiri (Sega), prezes 3dfx, "
                   "Ian Buck (Stanford), analitycy Wall Street, prof. Geoffrey Hinton, Alex Krizhevsky, Ilya Sutskever, Bill Dally, tatuażysta."),
    "narration": ("Lektor EN (klon głosu autora w przepisie teatru). Jedna oś i wyraźne stanowisko: Nvidia nie przewidziała AI "
                  "w sali konferencyjnej — przetrwała własne katastrofy, zbudowała „bezużyteczną” autostradę CUDA i miała dość obsesji, "
                  "żeby rzucić wszystko, gdy dwaj studenci z sypialni w Toronto wyprzedzili na niej świat."),
    "humor": ("Wiodący silnik humoru (INNY niż w Buffecie): przesada skali i fizyki + teatr świadomy siebie — "
              "stalowy trójkąt DirectX miażdżący kwadraty, ostatnia szafa emulatora kupiona od firmy, która się zamyka, pusta kasa sklepu, sypialnia topiąca śnieg "
              "i wirujący licznik prądu, fontanna łez przy tatuażu za $100, tykający zegar 30 DAYS na nitce."),
}

SWIAT = {
    "version": 1,
    "unitLabel": "Akt",
    "tempo": {"minSeconds": 55, "maxSeconds": 150, "maxVoiceShare": 0.90},  # D10: rozdział-problem 55–150 s
    "places": [
        {"id": "centrum24", "name": "Hala centrum danych AI, 2024", "note": "Paleta: grafit, chłodny błękit, szmaragd diod. Dekoracja: panele z kratkami wentylacji · podłoga techniczna w kratę · rzędy szaf serwerowych. Rekwizyt-bohater: szafa z kartami i mrugającymi diodami.", "connects": ["toronto09"]},
        {"id": "toronto09", "name": "Gabinet prof. Hintona, Toronto 2009, noc", "note": "Paleta: atramentowy granat, tweedowy brąz, ciepła lampka. Dekoracja: boazeria i regały z książkami, okno ze śniegiem · deski · biurko, krzesło, monitor CRT. Rekwizyt-bohater: e-mail „FREE GPU?” (koperta).", "connects": ["hq09", "nips09", "sypialnia12"]},
        {"id": "hq09", "name": "Biuro NVIDII w kryzysie, Santa Clara 2009", "note": "Paleta: zgaszona szałwia, szary beton, czerwień alarmu. Dekoracja: ściana z kafli akustycznych, jarzeniówki · wykładzina · boksy, regał zwrotów. Rekwizyt-bohater: stos zwróconych laptopów, pieczątka NO.", "connects": ["sypialnia12", "toronto09"]},
        {"id": "sypialnia12", "name": "Sypialnia Alexa, Toronto 2012, zima", "note": "Paleta: indygo nocy, musztarda koca, zieleń diod. Dekoracja: tapeta w kratkę, okno ze śniegiem, kaloryfer · deski · łóżko, biurko, otwarty PC. Rekwizyt-bohater: dwie karty GTX 580.", "connects": ["toronto12_zewn", "autostrada"]},
        {"id": "toronto12_zewn", "name": "Dom rodziców Alexa w Toronto z zewnątrz, zimowa noc 2012", "note": "Paleta: granat zimowej nocy, biel śniegu, ciepłe okna parteru, zielona poświata pokoju Alexa. Dekoracja: piętrowy dom z cegły, dach pod śniegiem z mokrą, parującą plamą nad pokojem Alexa · zaśnieżony trawnik · świerki, padający śnieg. Rekwizyt-bohater: licznik prądu na ścianie i rachunek HYDRO.", "connects": ["sypialnia12", "florencja12"]},
        {"id": "florencja12", "name": "Sala warsztatu ECCV, Florencja 2012", "note": "Paleta: terakota, ochra, kamień. Dekoracja: łuki i pilastry, okna łukowe · posadzka kamienna · rzędy krzeseł, sztaluga z tablicą wyników. Rekwizyt-bohater: tablica wyników 15% / 26%.", "connects": ["hq12"]},
        {"id": "hq12", "name": "Gabinet Jensena, Santa Clara 2012–2013", "note": "Paleta: czerń, szmaragd, szkło. Dekoracja: szklana ściana i czarne panele · beton polerowany · biurko, regał z kartami. Rekwizyt-bohater: wydruk wyników ImageNet, kłódka i klucz CUDA.", "connects": ["dennys_zewn93", "lab16"]},
        {"id": "dennys_zewn93", "name": "Denny's przy Berryessa Road, noc 1993", "note": "Paleta: czerwień, bursztyn neonu, granat nieba. Dekoracja: fasada baru z oknami, neon, latarnie · parking · auta z lat 80.. Rekwizyt-bohater: żółty neon baru.", "connects": ["dennys93"]},
        {"id": "dennys93", "name": "Loża w Denny's, noc 1993 (i dzień 2023)", "note": "Paleta: czerwony winyl, krem, bursztyn. Dekoracja: kafle i pas chromu, okno z neonem · szachownica · loża, stolik, lada ze stołkami. Rekwizyt-bohater: serwetka z nazwą, tabliczka 2023.", "connects": ["sequoia93", "centrum24"]},
        {"id": "sequoia93", "name": "Gabinet Dona Valentine'a (z lewej biuro Corrigana w LSI)", "note": "Paleta: mahoń, butelkowa zieleń, mosiądz. Dekoracja: boazeria w płyciny, okno na dęby Menlo Park · dywan · biurko, fotel, telefon. Rekwizyt-bohater: telefon z kablem, czek.", "connects": ["lab95"]},
        {"id": "lab95", "name": "Pierwsze laboratorium NVIDII, Sunnyvale 1995", "note": "Paleta: beż, pomarańcz lat 90., zieleń płytek. Dekoracja: panele i tablica korkowa · linoleum · stół roboczy, PC, monitor. Rekwizyt-bohater: karta NV1 z portami padów, model kwadratów, trójkąt DirectX.", "connects": ["sklep"]},
        {"id": "sklep", "name": "Sklep komputerowy (1995 zwroty, 1997 RIVA 128)", "note": "Paleta: morski błękit, żółć cenówek, beż. Dekoracja: regały z pudełkami, plakaty · kafle · lada z kasą. Rekwizyt-bohater: pudełka NV1 (zwroty) i RIVA 128 (sprzedaż).", "connects": ["biuro96"]},
        {"id": "sklep_zewn97", "name": "Sklep komputerowy z zewnątrz (słoneczny sierpień 1997; pochmurny 2022)", "note": "Paleta: błękit nieba, krem tynku, morski błękit markizy, żółć licznika, zieleń RIVA. Dekoracja: parterowy pawilon z witryną i szklanymi drzwiami, tablica licznika na dachu · chodnik z kolejką klientów · palmy, parking. Rekwizyt-bohater: piramida pudełek RIVA 128 w witrynie; w 2022 (D12) złota moneta CRYPTO na dachu i stos używanych kart górników przed witryną.", "connects": ["sklep", "gielda", "magazyn22"]},
        {"id": "biuro96", "name": "Biuro NVIDII, Santa Clara 1996–1997", "note": "Paleta: szary granat, korek, zieleń. Dekoracja: ścianki boksów, okno na parking · wykładzina · biurka, kartony, emulator. Rekwizyt-bohater: zegar 30 DAYS, taśma z sumatora.", "connects": ["sega", "sklep", "gielda"]},
        {"id": "biuro96_zewn", "name": "Biurowiec NVIDII z zewnątrz, Santa Clara 1996, zmierzch", "note": "Paleta: beż betonu, fiolet i róż zmierzchu, ciepłe okna. Dekoracja: fasada z pasami okien i literami NVIDIA nad szklanymi drzwiami, palmy · parking z latarnią · auta. Rekwizyt-bohater: okna — połowa gaśnie (zwolnienia).", "connects": ["sklep", "biuro96", "sega"]},
        {"id": "sega_zewn96", "name": "Ulica pod siedzibą Segi, Tokio, noc 1996", "note": "Paleta: granat nocy, chłodny błękit neonu SEGA, ciepłe okno na najwyższym piętrze, mokry asfalt. Dekoracja: szklany wieżowiec z siatką ciemnych okien, przeszklone wejście, neon SEGA · mokra jezdnia z pasami · latarnie, przechodnie z parasolami. Rekwizyt-bohater: jedno świecące okno zarządu.", "connects": ["sega"]},
        {"id": "sega", "name": "Sala zarządu Segi (1996 noc, 1999 dzień)", "note": "Paleta: kobalt, biel, jasne drewno. Dekoracja: panele i przesuwane ścianki, okno na miasto · parkiet · długi stół. Rekwizyt-bohater: kontrakt NV2, czek $5M, czek $15M.", "connects": ["likwidacja96", "gracz99"]},
        {"id": "likwidacja96", "name": "Hala firmy, która się zamyka, 1996", "note": "Paleta: rdza, szary, żółte taśmy. Dekoracja: blacha falista, okno w stropie · beton · palety, ostatnia szafa. Rekwizyt-bohater: szafa emulatora.", "connects": ["biuro96"]},
        {"id": "gielda", "name": "Sala maklerów (1999 CRT, 2024 ekrany)", "note": "Paleta: zieleń banknotów, mosiądz, czerń ekranów. Dekoracja: tablica notowań, zegary świata · parkiet · biurka z monitorami. Rekwizyt-bohater: notowanie NVDA $12, wachlarz 480 akcji.", "connects": ["sega", "dennys93"]},
        {"id": "gracz99", "name": "Pokój gracza, 1999", "note": "Paleta: fiolet, pomarańcz, błękit ekranu. Dekoracja: plakaty gier, okno nocą · wykładzina · biurko z CRT, krzesło. Rekwizyt-bohater: karta GeForce 256.", "connects": ["targi99"]},
        {"id": "targi99", "name": "Hala targów gier, 1999–2000", "note": "Paleta: purpura 3dfx, szmaragd NVIDII, złoto. Dekoracja: kotary i kratownice · wykładzina targowa · stoiska, podium z tronem. Rekwizyt-bohater: korona Voodoo.", "connects": ["stanford04"]},
        {"id": "stanford04", "name": "Laboratorium Stanforda, 2004", "note": "Paleta: piaskowiec, czerwień kardynalska, beż. Dekoracja: łuki z piaskowca za oknem, tablica · linoleum · stół z PC i kartami. Rekwizyt-bohater: stos kart GeForce na kablach.", "connects": ["stanford_zewn04"]},
        {"id": "stanford_zewn04", "name": "Dziedziniec Stanforda pod arkadami, dzień 2004", "note": "Paleta: błękit nieba, piaskowiec, czerwień dachówek, zieleń trawnika i palm. Dekoracja: długa arkada z piaskowca z łukami i dachem z czerwonej dachówki, za łukami krużganek ze studentami, wieża z czerwoną kopułą i palmy · ścieżka z płyt i trawnik · krzaki. Rekwizyt-bohater: szkic GPU → SCIENCE.", "connects": ["hq06"]},
        {"id": "hq06", "name": "Laboratorium NVIDII, 2006", "note": "Paleta: srebro, limonka, grafit. Dekoracja: ścianki z tablicami suchościeralnymi · wykładzina · stół z płytą G80. Rekwizyt-bohater: silniczek wkładany w chip.", "connects": ["fab06", "autostrada"]},
        {"id": "fab06", "name": "Hala czysta fabryki chipów, 2006", "note": "Paleta: żółte światło litografii, biel kombinezonów. Dekoracja: panele ze śluzą · podłoga perforowana · maszyny, taśma. Rekwizyt-bohater: wafel krzemowy.", "connects": ["hq06"]},
        {"id": "autostrada", "name": "Dziesięciopasmowa autostrada (pusta o zmierzchu, pełna nocą)", "note": "Paleta: róż zmierzchu, asfalt, światła aut. Dekoracja: pas drogi, bramka poboru, ekrany · asfalt · auta. Rekwizyt-bohater: bramka z napisem CUDA.", "connects": ["kawiarnia08", "florencja12"]},
        {"id": "kawiarnia08", "name": "Kawiarnia z laptopami, 2008", "note": "Paleta: kawowy brąz, kreda tablicy, miedź. Dekoracja: tablica z menu, okno na ulicę · deski · stoliki, lada. Rekwizyt-bohater: dymiące laptopy.", "connects": ["wallstreet08"]},
        {"id": "wallstreet08", "name": "Parkiet maklerski w krachu, 2008", "note": "Paleta: czerwień spadków, granat garniturów. Dekoracja: tablica notowań, ekrany · wykładzina · biurka. Rekwizyt-bohater: wydruk 10-Q z odpisem $196M.", "connects": ["zarzad08"]},
        {"id": "wallstreet08_zewn", "name": "Ulica pod ekranem giełdy NASDAQ, noc jesienią 2008, deszcz", "note": "Paleta: czerń mokrego asfaltu, granat szkła, zieleń → czerwień ekranu, żółta marynarka maklera. Dekoracja: fasada z ciemnych paneli z wielkim ekranem NASDAQ · NVDA, pionowy neon wiadomości (DOW −777) · mokra ulica · przechodnie z parasolami, makler i analitycy. Rekwizyt-bohater: ekran NVDA spadający o ponad 80%.", "connects": ["wallstreet08", "zarzad08"]},
        {"id": "zarzad08", "name": "Sala zarządu NVIDII, 2008", "note": "Paleta: ciemne drewno, zgaszona zieleń, deszcz za oknem. Dekoracja: panele, okno z deszczem · dywan · długi stół, fotele. Rekwizyt-bohater: zegar 30 DAYS, chip na stole.", "connects": ["toronto09"]},
        {"id": "nips09", "name": "Sala konferencji NIPS, Vancouver 2009", "note": "Paleta: stalowy błękit, sosna, biel ekranu. Dekoracja: ekran projekcji, okna na góry · wykładzina · mównica, rzędy słuchaczy. Rekwizyt-bohater: slajd z kartą graficzną.", "connects": ["hq09"]},
        {"id": "lab16", "name": "Laboratorium sprzętu NVIDII (2016; 2022)", "note": "Paleta: antracyt, złoto DGX, biel. Dekoracja: perforowane panele, regały · żywica · stół montażowy pod prasą. Rekwizyt-bohater: DGX-1 (2016), płyta H100 i tablica R&D BUDGET +39% (2022, D12); w 2022 zamiast prasy stół do blackjacka z suknem R & D, żetonami i kartą H100 (D13).", "connects": ["openai16"]},
        {"id": "openai16", "name": "Loft OpenAI, San Francisco (2016; listopad 2022)", "note": "Paleta: cegła, dąb, zieleń roślin. Dekoracja: ceglana ściana, wielkie okna · deski · stoły, tablice. Rekwizyt-bohater: podpisany DGX-1; w 2022 (D12) stoi na półce, a na monitorze startuje okno CHATGPT z licznikiem USERS.", "connects": ["tatuaz", "gtc23"]},
        {"id": "tatuaz", "name": "Salon tatuażu", "note": "Paleta: czerń, neon róż i turkus, wzory na ścianach. Dekoracja: ściana z wzorami tatuaży · szachownica · fotel, lampa. Rekwizyt-bohater: maszynka do tatuażu, logo.", "connects": ["sklep_zewn97"]},
        {"id": "magazyn22", "name": "Magazyn NVIDII, Santa Clara 2022", "note": "Paleta: beton, stal regałów, zieleń pudełek, czerwień alarmu. Dekoracja: ściana z blachy falistej z ekranem NVDA · betonowa posadzka z żółtymi pasami · wysokie regały pełne pudełek GEFORCE, rampa z kratą bramy. Rekwizyt-bohater: skrzynia A100 → CHINA i pieczątka EXPORT BLOCKED (rym z NO z 2009).", "connects": ["lab16"]},
        {"id": "gtc23", "name": "Studio keynote GTC, marzec 2023", "note": "Paleta: czerń sceny, zieleń NVIDII, biel ekranu LED. Dekoracja: wielki ekran LED · czarna scena z zieloną listwą · kamera telewizyjna REC na pierwszym planie (konferencja online, bez widowni). Rekwizyt-bohater: ekran THE iPHONE MOMENT OF AI i stos kartek H100 ORDER.", "connects": ["hq_zewn23"]},
        {"id": "hq_zewn23", "name": "Siedziba NVIDII w Santa Clara z zewnątrz, 2023, dzień", "note": "Paleta: błękit nieba, szkło z trójkątnym wzorem, zieleń NVIDII, beż chodnika. Dekoracja: nowoczesny budynek z trójkątami na fasadzie i zielonym szyldem NVIDIA · chodnik i ulica · palmy. Rekwizyt-bohater: tabliczka H100 WAITLIST i kolejka kupców z teczkami.", "connects": ["gielda"]},
    ],
    "characters": [
        {"name": "Jensen Huang", "aliases": ["Jensen", "Huang"], "role": "Współzałożyciel i prezes NVIDIA",
         "costume": "1993–2000 koszula z krawatem (jensen_mlody); od 2004 czarna skórzana kurtka (jensen)",
         "namedIn": od("dennys_trojka", zapowiedz=True)},
        {"name": "Chris Malachowsky", "aliases": ["Malachowsky", "Chris"], "role": "Współzałożyciel NVIDIA",
         "costume": "jasna koszula inżyniera i okulary", "namedIn": od("dennys_trojka")},
        {"name": "Curtis Priem", "aliases": ["Priem", "Curtis"], "role": "Współzałożyciel i główny architekt NV1",
         "costume": "ciemna kamizelka, kręcone włosy", "namedIn": od("dennys_trojka")},
        {"name": "Don Valentine", "aliases": ["Valentine"], "role": "Założyciel Sequoia Capital",
         "costume": "ciemny garnitur, białe włosy, gruby krawat", "namedIn": od("valentine_pitch")},
        {"name": "Shoichiro Irimajiri", "aliases": ["Irimajiri"], "role": "Szef Segi (1996 prezes Sega of America, od 1998 prezes Segi)",
         "costume": "granatowy garnitur, cienkie okulary", "namedIn": od("tokio_wejscie")},
        {"name": "Prezes 3dfx", "aliases": ["3dfx"], "role": "Rywal — król kart Voodoo",
         "costume": "purpurowy garnitur i złota korona Voodoo", "namedIn": od("dfx_krol", zapowiedz=True)},
        {"name": "Ian Buck", "aliases": ["Buck"], "role": "Doktorant ze Stanforda, twórca BrookGPU i CUDA",
         "costume": "szary sweter uniwersytecki i okulary", "namedIn": od("stanford_buck")},
        {"name": "Geoffrey Hinton", "aliases": ["Hinton"], "role": "Profesor z Toronto, ojciec deep learningu",
         "costume": "tweedowa marynarka i okulary (w haku bez nazwiska jako profesor z Toronto)", "namedIn": od("powrot_2009")},
        {"name": "Alex Krizhevsky", "aliases": ["Krizhevsky"], "role": "Student Hintona, autor AlexNet",
         "costume": "ciemna bluza z kapturem", "namedIn": od("hinton_studenci")},
        {"name": "Ilya Sutskever", "aliases": ["Sutskever"], "role": "Student Hintona i współzałożyciel OpenAI",
         "costume": "granatowa koszula, krótkie włosy", "namedIn": od("hinton_studenci")},
        {"name": "Bill Dally", "aliases": ["Dally"], "role": "Główny naukowiec NVIDIA (od 2009; wcześniej profesor Stanforda)",
         "costume": "ciemna marynarka akademicka", "namedIn": od("dally_cytat")},
        {"name": "Elon Musk", "aliases": ["Musk"], "role": "Kupiec chipów AI; żart o kolejkach po H100 (WSJ CEO Council, 23.05.2023)",
         "costume": "nie gra w kadrze — jego żart niesie nagłówek gazety nad kolejką", "namedIn": od("kolejka_h100")},
    ],
    "props": [
        {"id": "koperta_no", "name": "Koperta FREE GPU i pieczątka DENIED/NO", "owner": "Geoffrey Hinton", "place": "toronto09",
         "seeded": ref("hak_email"), "uses": [ref("hak_dym"), ref("powrot_2009"), ref("odmowa_powod"), ref("hinton_studenci"), ref("klamra_koniec")]},
        {"id": "gtx580", "name": "Dwie karty GeForce GTX 580", "owner": "Alex Krizhevsky", "place": "sypialnia12",
         "seeded": ref("hak_sypialnia"), "uses": [ref("alex_zakup"), ref("alex_prad")]},
        {"id": "serwetka", "name": "Serwetka Denny's", "owner": "Jensen Huang", "place": "dennys93",
         "seeded": ref("dennys_trojka"), "uses": [ref("dennys_tabliczka")]},
        {"id": "nv1", "name": "Karta NV1 z portami Sega Saturn", "owner": "Curtis Priem", "place": "lab95",
         "seeded": ref("nv1_porty"), "uses": [ref("nv1_kwadraty"), ref("nv1_mlot"), ref("nv1_polki")]},
        {"id": "zegar30", "name": "Mechaniczny zegar 30 DAYS", "owner": "Jensen Huang", "place": "biuro96",
         "seeded": ref("nv1_polki"), "uses": [ref("riva_zegar"), ref("samotny_cuda"), ref("klamra_koniec")]},
        {"id": "kontrakt_nv2", "name": "Kontrakt NV2 i koperta $5M", "owner": "Shoichiro Irimajiri", "place": "sega",
         "seeded": ref("tokio_wejscie"), "uses": [ref("tokio_spowiedz"), ref("tokio_ratunek"), ref("sega_sprzedaz")]},
        {"id": "ikos", "name": "Szafa emulatora chipów (kupiona od firmy, która się zamyka)", "owner": "Jensen Huang", "place": "likwidacja96",
         "seeded": ref("ikos_sejf"), "uses": [ref("ikos_wyscig")]},
        {"id": "riva128", "name": "Karta RIVA 128", "owner": "Jensen Huang", "place": "sklep",
         "seeded": ref("riva_premiera"), "uses": [ref("riva_przychod")]},
        {"id": "korona_3dfx", "name": "Złota korona 3dfx Voodoo", "owner": "Prezes 3dfx", "place": "targi99",
         "seeded": ref("dfx_krol"), "uses": [ref("dfx_wyscig"), ref("dfx_korona")]},
        {"id": "cuda_wafel", "name": "Wafel krzemowy i autostrada CUDA", "owner": "Ian Buck", "place": "fab06",
         "seeded": ref("cuda_wafel"), "uses": [ref("cuda_brak_klienta"), ref("samotny_cuda"), ref("alex_cuda"), ref("dally_cytat")]},
        {"id": "dgx1", "name": "Skrzynia superkomputera DGX-1", "owner": "Jensen Huang", "place": "lab16",
         "seeded": ref("dgx_budowa"), "uses": [ref("dgx_niesie"), ref("dgx_ilya"), ref("dgx_podpis"), ref("chatgpt_start")]},
        {"id": "h100", "name": "Płyta H100 (chip zbudowany dla AI)", "owner": "Jensen Huang", "place": "lab16",
         "seeded": ref("badania_40"), "uses": [ref("iphone_moment"), ref("kolejka_h100")]},
        {"id": "export_blocked", "name": "Skrzynia A100 → CHINA i pieczątka EXPORT BLOCKED", "owner": "Rząd USA", "place": "magazyn22",
         "seeded": ref("zakaz_chiny"), "uses": []},
        {"id": "bilet_ipo", "name": "Bilet IPO $12 → 480 akcji", "owner": "Jensen Huang", "place": "gielda",
         "seeded": ref("ipo_dzwon"), "uses": [ref("splity_480")]},
        {"id": "kill_cuda", "name": "Tabliczki protestu KILL CUDA!", "owner": "Analitycy z Wall Street", "place": "zarzad08",
         "seeded": ref("wallstreet_bunt"), "uses": [ref("samotny_cuda"), ref("alex_cuda")]},
        {"id": "karta_alexnet", "name": "Karta ALEXNET 15% z tablicy wyników", "owner": "Alex Krizhevsky", "place": "florencja12",
         "seeded": ref("alex_wygrana"), "uses": [ref("dgx_ilya")]},
    ],
    "resources": [],
    "rules": [
        {"id": "r_kurtka", "name": "Czarna skórzana kurtka Jensena od 2004 (w 1993–2000 koszula)", "from": ref("dennys_trojka"), "to": ref("klamra_koniec"),
         "note": "W haku (2012) Jensen ma już czarną kurtkę; w retrospekcji 1993–2000 jest młody w koszuli; od Stanforda 2004 wraca kurtka."},
        {"id": "r_powaga", "name": "Sceny poważne bez gagów i akcentów muzycznych", "from": ref("zwolnienia_96"), "to": ref("samotny_cuda"),
         "note": "Zwolnienia 1996, spowiedź przed szefem Segi 1996, krach -80% i samotna obrona CUDA 2008 bez żartów i puzonów."},
    ],
    "events": [],
    "threads": [
        {"id": "t_karta", "title": "Odmówiona darmowa karta (2009 → 2012 → 2016)", "setup": [ref("hak_email")],
         "clues": [ref("hak_dym"), ref("powrot_2009"), ref("odmowa_powod"), ref("hinton_studenci"), ref("alex_zakup"), ref("alex_wygrana")],
         "payoff": [ref("dgx_ilya")], "open": False},
        {"id": "t_zegar", "title": "Mechaniczny zegar 30 DAYS (paranoja przetrwania)", "setup": [ref("nv1_polki")],
         "clues": [ref("riva_zegar"), ref("samotny_cuda")],
         "payoff": [ref("klamra_koniec")], "open": False},
        {"id": "t_cuda", "title": "Autostrada CUDA (pusta w 2006 → zapełniona w 2012)", "setup": [ref("cuda_pomysl")],
         "clues": [ref("cuda_wafel"), ref("cuda_brak_klienta"), ref("wallstreet_bunt"), ref("samotny_cuda")],
         "payoff": [ref("alex_cuda")], "open": False},
        {"id": "t_dennys", "title": "Loża w Denny's (1993 → tabliczka 2023)", "setup": [ref("hak_most")],
         "clues": [ref("dennys_trojka"), ref("valentine_grozba")],
         "payoff": [ref("dennys_tabliczka")], "open": False},
        {"id": "t_sega", "title": "Inwestycja Segi $5M (ratunek 1996 → sprzedaż $15M w 1999)", "setup": [ref("tokio_ratunek")],
         "clues": [ref("ipo_dzwon")],
         "payoff": [ref("sega_sprzedaz")], "open": False},
        {"id": "t_h100", "title": "Zakład na H100 w krachu 2022 → gorączka H100 w 2023", "setup": [ref("badania_40")],
         "clues": [ref("chatgpt_start"), ref("chatgpt_100m"), ref("iphone_moment")],
         "payoff": [ref("kolejka_h100")], "open": False},
        {"id": "t_ipo", "title": "Jedna akcja IPO $12 → 480 akcji", "setup": [ref("ipo_dzwon")],
         "clues": [ref("tatuaz_100")],
         "payoff": [ref("splity_480")], "open": False},
    ],
    "spoilers": [
        {"pattern": r"\bHinton\b", "notBefore": ref("powrot_2009"), "why": "W haku to tajemniczy „Toronto professor”; imię pada przy powrocie do 2009"},
        {"pattern": r"\bSutskever\b", "notBefore": ref("hinton_studenci"), "why": "Nazwisko Ilyi Sutskevera wchodzi w planie B Hintona, potem klamra w OpenAI"},
        {"pattern": r"\bDGX-1\b", "notBefore": ref("dgx_budowa"), "why": "Superkomputer DGX-1 pojawia się jako zwieńczenie aktu IV"},
        {"pattern": r"\btattoo\b", "notBefore": ref("tatuaz_100"), "why": "Tatuaż za $100 jest finałowym gagiem rozładowującym napięcie"},
        {"pattern": r"\bChatGPT\b", "notBefore": ref("chatgpt_start"), "why": "ChatGPT to zwrot aktu 5: wcześniej tylko krach 2022 i zakład na H100"},
    ],
    "decisions": [
        {"id": "D1", "text": "Pierwszy film według zasad 8.12.2026: średnio 5–6,5 s na ujęcie, 0 cięć wewnątrz ujęcia, zapowiedź 5 × ~1 s, 4 rodzaje źródeł (książki, podcasty, dokumenty SEC, prasa), test pięciu filmów zaliczony.", "at": "2026-12-08", "by": "reżyser / wykonawca"},
        {"id": "D2", "text": "Wybrany szkic A „One Free Card” (ironia błędów i odmowy 2009 → 2012 → 2016) zamiast przesyconego na YouTube kąta „How Sega Saved Nvidia”.", "at": "2026-12-08", "by": "wykonawca"},
        {"id": "D3", "text": "Sceny poważne (zwolnienia 1996, spowiedź w Tokio 1996, krach -80% i samotna obrona CUDA 2008) w całości bez gagów i akcentów muzycznych.", "at": "2026-12-08", "by": "reżyser (zasada 8.12)"},
        {"id": "D5", "text": "Przegląd scenariusza i weryfikacja faktów (10.12.2026): 33 kwestie poprawione. Usunięte twierdzenia bez potwierdzenia w źródłach (cytat Dally'ego o 10 latach, $1M i $3M przy emulatorze, 9 miesięcy zamiast 2 lat, lot do Tokio i tytuł prezesa Segi, rok 2017 przy tatuażu, '250 serwerów w skrzyni', 'akcje warte biliony', 'Ilya odrzucony w 2009'); poprawione kwoty i przypisania (rundę $2M dały Sequoia i Sutter Hill; 3dfx za $70M plus akcje; spadek akcji ponad 80% w rok; przychód $5M → $87M wg SEC S-1); kwestie przepisane tak, żeby dało się je zagrać w prawdziwych miejscach. Źródła: Witt 'The Thinking Machine' i The New Yorker 2023, Tae Kim 'The Nvidia Way', Acquired (10.2023), SEC S-1/424B4 1999, Fortune 16.11.2017, przemówienie J. Huanga na NTU 2023, IEEE Spectrum i CHM (AlexNet), wywiad B. Dally'ego (MarketScreener).", "at": "2026-12-10", "by": "wykonawca (na prośbę reżysera)"},
        {"id": "D6", "text": "Akt I od nowa w prawdziwych miejscach (szybka pracownia): ekran mówi to samo co lektor po D5 — emulator bez nazwy i kwot (szafa kupiona w hali firmy, która się zamyka), czek Sequoia bez kwoty, sala zarządu Segi z zawieszką SEGA, 1996 (bez Tokio), przychód $5M → $87M na taśmie sumatora, tablica DESIGN → PROTOTYPE → FACTORY zamiast kalendarza 9 miesięcy; sklep komputerowy dla zwrotów NV1 (1995) i premiery RIVA 128 (1997).", "at": "2026-12-10", "by": "wykonawca"},
        {"id": "D7", "text": "Akt II od nowa w miejscach z PLAN_MIEJSC: IPO w sali maklerów 1999 (na ekranie tylko NVDA · $12 i data, bez $92.7M, którego lektor po D5 nie mówi); GeForce 256 w otwartym PC w pokoju gracza (CPU pod stosem trójkątów, karta je przejmuje); pojedynek z 3dfx w hali targów gier (tron, stoisko NVIDII, pudełka 6 MONTHS, korona na umowie $70M + STOCK); pożegnanie Priema w auli uczelni z pudłem CHARITY i czekiem darowizny bez kwoty (Fortune 2024) zamiast biura Santa Clara, więc zegar 30 DAYS nie występuje w priem_odchodzi.", "at": "2026-12-10", "by": "wykonawca"},
        {"id": "D8", "text": "Akt III od nowa w miejscach z PLAN_MIEJSC: laboratorium Stanforda 2004 (Buck i stos kart na taśmach, maska PIXELS na wzorze F = m·a, Jensen rysuje GPU → SCIENCE), laboratorium NVIDII 2006 (silniczek CUDA w chipie G80, cenówka $0 · FREE, zegar MARGIN), fabryka (rdzeń CUDA w każdej kostce wafla), pusta dziesięciopasmowa autostrada o zmierzchu z bramką CUDA, kawiarnia z dymiącymi laptopami (lipiec 2008), parkiet maklerski 2008 (10-Q z −$196 MILLION, −80% na tablicy), sala zarządu w deszczu (KILL CUDA!, samotny Jensen pod zegarem 30 DAYS). hinton_cytat przeniesiony z gabinetu w Toronto na salę NIPS w Vancouver 2009, gdzie Hinton namawiał badaczy do kupna kart NVIDII.", "at": "2026-12-10", "by": "wykonawca"},
        {"id": "D9", "text": "Akt IV od nowa w miejscach z PLAN_MIEJSC: sala NIPS w Vancouver 2009 (hinton_cytat), nocna autostrada CUDA pełna aut ALEXNET, podmuch porywa porzuconą tabliczkę KILL CUDA! z zarzad08 (alex_cuda), laboratorium sprzętu 2016 z prasą, która zgniata stos ×250 serwerów w jedną skrzynię DGX-1 (dgx_budowa), loft OpenAI w San Francisco 2016 (DGX-1 z kokardą, Ilya, karta ALEXNET 15% na tablicy, dedykacja TO THE FUTURE OF COMPUTING AND HUMANITY wg Fortune 2024), salon tatuażu bez roku (D5) z notowaniem NVDA $100 w telefonie i dorosłymi dziećmi Jensena (w 2016–2017 byli dorośli), sala maklerów 2024 z podziałami akcji 2:1 (2000, 2001, 2006), 3:2 (2007), 4:1 (2021), 10:1 (2024) = 480 akcji i kapitalizacją $3 TRILLION (czerwiec 2024), dzienna loża Denny's 2023 z tabliczką THE BOOTH THAT LAUNCHED A $1 TRILLION COMPANY (Fortune, Tom's Hardware 26.09.2023).", "at": "2026-12-10", "by": "wykonawca"},
        {"id": "D10", "text": "Przebudowa pod retencję po danych filmu o Buffetcie (średni czas oglądania 2:46 z 6:57, odpływ 2:20–3:30 na kronice „w roku X”): scenariusz to łańcuch ALE/DLATEGO zamiast kalendarza — pętla makro (hak_pytanie: dlaczego firma, która odmówiła Hintonowi karty, wygrała AI → odpowiedź w dally_cytat), 14 zazębionych mikropętli (np. groźba Valentine'a → zegar 30 DAYS, $12 IPO → 480 akcji, pusta autostrada CUDA → AlexNet), stawka co ≤ 40 s, punkt obietnicy w połowie (stanford_buck: „the real clue to our mystery”), 0 otwarć kwestii datą. Wycięte ujęcia bez stawki: dennys_nazwa, dennys_wyjscie, valentine_tel, priem_odchodzi (z miejscem rpi). Reset bodźca: werbunek Bucka przeniesiony z laboratorium na dziedziniec Stanforda (plener stanford_zewn04), plenery 15% ujęć; tatuaz_100 → tatuaz_placz cięte z elipsą (siadania nie widać, puenta szybciej). Głos: J-cut 0,3 s (głos wchodzi przed obrazem), pauzy 0,65–0,95 s między ujęciami, 1,0 s po puencie, 1,4 s ciszy w 4 miejscach; muzyka zmienia temat co ≤ 63 s. Film 7:03 → 6:07; pasmo długości aktu 65–150 s → 55–150 s, bo akt jest teraz rozdziałem-problemem (Akt 2: IPO i 3dfx, 60 s). Kontrola: scripts/kontrola_retencji.py — 0 błędów.", "at": "2026-12-13", "by": "reżyser (dane retencji) / wykonawca"},
        {"id": "D11", "text": "Idea filmu (reżyser 14.12: „każdy film musi mieć ideę”; 15.12: „to zdanie ma być jako pierwsze zdanie w prologu na początku”): „Nie wygrywa ten, kto przewidzi przyszłość, tylko ten, kto przetrwa i nie porzuci swojego zakładu, kiedy wszyscy każą.” Lektor mówi ją od 1. sekundy nad zapowiedzią (zap_1): „The winner isn't whoever predicts the future — it's whoever survives and won't drop their bet when everyone says quit.” Dotychczasowe pierwsze zdanie („In 2009, a struggling graphics maker refused one free card — and almost missed AI.”) wypada — odmowę opowiada hak (hak_email, hak_dym). Kurtyna: „Today, most AI runs on Nvidia's chips.” (zamiast „its chips”, bo po zdaniu-idei „its” nie ma do czego się odnieść); kurtyna 2,5 → 4,2 s, bo jej kwestia nachodziła o ok. 1,3 s na hak_email; zap_5 1,8 → 2,1 s (ok. 1 s ciszy po idei). Próby idei: ikos_sejf, cuda_koszt, wallstreet_bunt; dowód: klamra_koniec. Film 6:07 → 6:09. Brzmienie EN zatwierdzone przez reżysera 15.12 („pasuje, zostaw dla wszystkich filmów”).", "at": "2026-12-15", "by": "reżyser / wykonawca"},
        {"id": "D12", "text": "Akt 5 „Everyone Says Quit” (reżyser 15.12: „tak” na scenę o 2022 i ChatGPT, jeśli wnosi stawkę i służy idei): krach 2022 i zwrot ChatGPT jako najmocniejszy dowód idei — kiedy wszyscy każą odpuścić, Jensen podnosi zakład. 8 nowych ujęć między tatuażem a 480 akcjami: krypto_wyprzedaz (ten sam sklep co w 1997, pochmurny 2022: krypto się załamuje, górnicy zrzucają używane karty), krach_22 i zakaz_chiny (nowy magazyn NVIDII: sprzedaż kart dla graczy −33% r/r w II kw. FY23, zapasy i odpisy ponad $1 mld, akcje −66% od szczytu z listopada 2021 do października 2022; 31.08.2022 USA wstrzymują eksport A100/H100 do Chin — pieczątka EXPORT BLOCKED rymuje się z NO z 2009), badania_40 (to samo laboratorium z prasą: R&D FY2023 $7.34 mld wobec $5.27 mld, +39 %, przy płaskim przychodzie $26.97 mld; H100 ogłoszony w marcu 2022 — próba idei), chatgpt_start i chatgpt_100m (ten sam loft OpenAI z podpisanym DGX-1, 30.11.2022; 100 mln użytkowników w dwa miesiące wg UBS/Reuters; trening na tysiącach A100 w superkomputerze Microsoftu wg Bloomberga), iphone_moment (studio keynote GTC 21.03.2023 — konferencja online, więc bez widowni: „We are at the iPhone moment of AI”), kolejka_h100 (plener przed siedzibą NVIDII 2023, żart Muska z 23.05.2023: GPUs „harder to get than drugs”). Pozew Intela pominięty: akt ma już dwa ciosy (krach, zakaz eksportu), trzeci byłby kroniką bez nowej stawki. splity_480: „Each $12 IPO share became 480 — and Nvidia soared past $3 trillion.” (ChatGPT ma teraz własną scenę); akt 4 kończy się na tatuaz_placz (kurtyna aktu V), ujęcia splity_480, dennys_tabliczka i klamra_koniec przechodzą do aktu 5. Nowe pętle: „Will Jensen drop the AI bet this time?” (zakaz_chiny → badania_40), „Will the H100 bet pay off?” (badania_40 → kolejka_h100); próby idei + badania_40. Film 6:09 → 7:06; obietnica stanford_buck 42 %, makro zamknięte w dally_cytat 70 %. Kontrola retencji: 0 błędów.", "at": "2026-12-15", "by": "reżyser / wykonawca"},
        {"id": "D13", "text": "Ocena czterech próbek na telefon (16.12.2026, reżyser wkleił ocenę Gemini: 4/10, potencjał 8/10; ocena Gemini wiąże): (1) zapowiedź z ideą wycięta (zap_1–zap_5, ok. 8 s: „ogólny cytat motywacyjny”) — film zaczyna się od kurtyny i haka; idea zostaje w treści i w klamrze, ale nie jest już pierwszym zdaniem (D11 dla tego filmu zmienione; czy zmienić zasadę 15.12 dla wszystkich filmów — decyzja reżysera). (2) Koniec: klamra_koniec bez „Paper Theatre.” — najazd na zegar 30 DAYS, muzyka urywa się po „clock”, jedno głośne tyknięcie i ostre cięcie (zamiast wygaszenia). (3) badania_40: zamiast drugiej prasy (powtarzała gag DGX-1) stół do blackjacka z suknem R & D — Jensen „podwaja stawkę” (doubling down): czerwone żetony na „raised”, drugi stos na „doubling”, karta odwraca się w płytę H100. (4) Napis groźby „…I'LL K*** YOU”, a w lektorze piknięcie w miejscu „kill” (reżyser 16.12: „zrób I'll k*** you” — „Też”). (5) Szef Segi w sega_sprzedaz to Irimajiri (ta sama lalka co w Tokio); Alex i Ilya różne sylwetki. (6) Najazdy na puenty, miny strach/płacz, cisze w muzyce przed groźbą, „NO” i premierą ChatGPT, narastanie od chatgpt_100m. Fakty bez zmian.", "at": "2026-12-16", "by": "reżyser (ocena Gemini) / wykonawca"},
        {"id": "D4", "text": "Bez kurtyn aktów (film ~7:15); ostre cięcia na gotowe dekoracje z akcją od pierwszej klatki, jedno ściemnienie w czasie po haku.", "at": "2026-12-08", "by": "wytyczne 1.26 / 1.35"},
    ],
}
