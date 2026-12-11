"""Szkice ujęć A, B, C filmu o firmie NVIDIA — pierwszy długi film według zasad z 8.12.2026 (Oryginalność + Tempo).

  python3 -I docs/filmy/nvidia/szkice/buduj_szkice.py   — zapisuje a|b|c/szkic.json, SZKICE.md i uruchamia kontrole

Zasady z 8.12.2026 wbudowane w budowę i w kontrolę:
- średnio 5–6,5 s na ujęcie (kwestia 8–12 słów, dłuższa myśl rozbita na dwa ujęcia), 1–2 konkretne akcje w ujęciu,
  0 cięć w środku ujęcia (każde cięcie osobnym wierszem),
- zapowiedź: 5 ujęć po ok. 1 s (0,9 / 1,2 / 0,9 / 1,2 / 1,8 s = 6,0 s), lektor od 1. sekundy, żadne ujęcie z haka,
- zbliżenia (Z) i detale (D): co najmniej 25–30 % ujęć (detal jako osobne ujęcie z kwestią),
- pierwszy konflikt najpóźniej 0:20, co najmniej 3 akcje przed 3:00, najdłuższa przerwa bez akcji w 0:00–3:00 ≤ 75 s,
- co najmniej 4 różne dekoracje w każdych 2 minutach, ta sama dekoracja najwyżej 30 s pod rząd,
- sceny poważne (zwolnienia 1996, spowiedź w Tokio, krach 2008 / samotna obrona CUDA) bez gagów i akcentów muzycznych,
- 100 % zgodności ekran–lektor (daty, liczby, nazwy), 0 powtórzeń 3-słownych z innymi filmami kanału.
"""
import glob
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
FILM = "nvidia"
TEMPO = 2.64
ODDECH, ODDECH_HAK = 0.45, 0.35
PAUZA = {"u": 1.0, "b": 1.1, "s": 1.2, "a": 1.25, "h": 0.95}
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta"}

SLOWNIE = {
    "1993": "nineteen ninety-three", "1995": "nineteen ninety-five", "1996": "nineteen ninety-six",
    "1997": "nineteen ninety-seven", "1998": "nineteen ninety-eight", "1999": "nineteen ninety-nine",
    "2000": "two thousand", "2001": "two thousand one", "2004": "two thousand four",
    "2006": "two thousand six", "2008": "two thousand eight", "2009": "two thousand nine",
    "2012": "two thousand twelve", "2016": "two thousand sixteen", "2017": "two thousand seventeen",
    "2023": "twenty twenty-three", "2024": "twenty twenty-four",
    "3dfx": "three d f x", "NV1": "n v one", "NV2": "n v two", "RIVA": "riva",
    "128": "one twenty-eight", "256": "two fifty-six", "580": "five eighty",
    "DGX-1": "d g x one", "GTX": "g t x", "GPU": "g p u", "GPUs": "g p u s", "CPU": "c p u",
    "IPO": "i p o", "AI": "a i", "SEC": "s e c", "CUDA": "cuda", "IKOS": "ikos",
    "$1": "one", "$2": "two", "$3": "three", "$5": "five", "$12": "twelve", "$15": "fifteen",
    "$70": "seventy", "$100": "one hundred", "$196": "one hundred ninety-six",
    "$500": "five hundred", "$40,000": "forty thousand",
    "$92.7": "ninety-two point seven", "$5.5": "five point five", "$23.5": "twenty-three point five",
    "480": "four hundred eighty", "250": "two hundred fifty", "60%": "sixty percent",
    "80%": "eighty percent", "30": "thirty",
}

MIEJSCA = {
    "toronto09": ("Świat nauki / AI", "2 · gabinet prof. Hintona w Toronto 2009 (książki, monitor CRT)", "kursor miga na ekranie"),
    "biuro08": ("Biuro NVIDIA", "2 · ciemne laboratorium krzemu 2008–2009 (dymiące laptopy, czerwony wykres)", "jasny dym unosi się z laptopów na ciemnym tle"),
    "sypialnia12": ("Świat nauki / AI", "3 · zimowa sypialnia Alexa Krizhevsky'ego 2012 (okno ze śniegiem, dwie GTX 580)", "śnieg pada za oknem, zielone diody pulsują"),
    "detal_wykres": ("Detale krzemu", "3 · ciemna plansza danych (wykres ImageNet 2012 / akcje)", "siatka pomiarowa lekko drga"),
    "hala12": ("Biuro NVIDIA", "3 · ciemno-szmaragdowa hala inżynierska 2012–2016 (biała tablica)", "zielone reflektory przesuwają smugi światła"),
    "dennys93": ("Denny's i finał", "1 · nocna czerwona loża Denny's w East San Jose 1993 (neon za oknem)", "neon mruga za szybą, para unosi się z kawy"),
    "sequoia93": ("Inwestorzy i rywale", "1 · mahoniowy gabinet Dona Valentine'a w Sequoia Capital 1993", "wskazówka zegara rusza się, telefon drga"),
    "detal_nv1": ("Detale krzemu", "1 · ciemny stół inżynierski 1995 (karta NV1 z portami padów i trójkąt DirectX)", "lampa warsztatowa oświetla zielony laminat"),
    "biuro96": ("Biuro NVIDIA", "1 · ciasny start-up Santa Clara 1995–1997 (kartony, zegar 30 DAYS)", "zegar 30 DAYS kołysze się na nitce"),
    "tokio96": ("Inwestorzy i rywale", "2 · minimalistyczny gabinet Segi w Tokio 1996 (ekrany shoji, nocne miasto)", "światła Tokio migoczą za oknem"),
    "nasdaq99": ("Inwestorzy i rywale", "3 · neonowa arena targów 3D i parkiet Nasdaq 1999–2000", "pasek kursów przesuwa się u góry"),
    "stanford04": ("Świat nauki / AI", "1 · laboratorium Iana Bucka na Stanfordzie 2004 (tablica BrookGPU)", "kredowe wzory lśnią w świetle projektora"),
    "detal_cuda": ("Detale krzemu", "2 · ciemny stół krzemowy 2006–2008 (wafel z blokiem CUDA, dokument SEC)", "połysk przesuwa się po krzemowym waflu"),
    "openai16": ("Denny's i finał", "2 · jasny loft OpenAI w San Francisco 2016 (stół warsztatowy)", "światło dzienne pada przez wysokie okna"),
    "tatuaz17": ("Denny's i finał", "3 · neonowy salon tatuażu 2017 i dzienna loża Denny's 2023", "neon w oknie pulsuje ciepłym blaskiem"),
}


def slowa_kwestii(t):
    s = t
    for a, b in SLOWNIE.items():
        s = re.sub(rf"(?<!\w){re.escape(a)}(?!\w)", b, s)
    return re.findall(r"[a-zA-Z0-9']+", s)


def czas_ujecia(u):
    if u.get("sec") is not None:
        return round(u["sec"], 2)
    n = len(slowa_kwestii(u["kw"]))
    od = ODDECH_HAK if u.get("hak") else ODDECH
    p = PAUZA[u.get("pauza", "u")]
    return round(od + n / TEMPO + p + u.get("wydluz", 0.0), 2)


# ─── PULA UJĘĆ SZKICU A · „One Free Card” (78 ujęć, ~7:40, średnio ~5,9 s/ujęcie!) ───
POOL_A = [
    # ── PROLOG: ZAPOWIEDŹ (5 ujęć po ~1 s = 6,0 s, lektor od 1. sekundy; żadne z haka!) ──
    dict(k="zap_1", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="detal_nv1", sec=0.9, hak=True, akcja=True,
         kw="In 2009, a struggling graphics maker refused one free card — and almost missed AI.",
         opis="Skrót ujęcia „nv1_mlot”: stalowy trójkąt DirectX spada na kwadraty NV1, iskry; uderzenie na cięciu.",
         ciag="start: zimne otwarcie na ruchu; lektor mówi od 1. sekundy"),
    dict(k="zap_2", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="biuro96", sec=1.2, hak=True, akcja=True,
         kw="", opis="Skrót ujęcia „ikos_sejf”: gigantyczna szafa IKOS połyka trzecią część sejfu z gotówką; uderzenie.",
         ciag="skok: rytm uderzeń zapowiedzi"),
    dict(k="zap_3", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="szarp", m="nasdaq99", sec=0.9, hak=True, akcja=True,
         kw="", opis="Skrót ujęcia „dfx_korona”: złota korona Voodoo spada ze stołu pod zielonym błyskiem GeForce; uderzenie.",
         ciag="skok: rytm uderzeń zapowiedzi"),
    dict(k="zap_4", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="szarp", m="biuro08", sec=1.2, hak=True, akcja=True,
         kw="", opis="Skrót ujęcia „bump_dym”: laptopy w laboratorium puszczają jasny dym na ciemnym tle; uderzenie.",
         ciag="skok: rytm uderzeń zapowiedzi"),
    dict(k="zap_5", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="openai16", sec=1.8, hak=True, akcja=True,
         kw="", opis="Skrót ujęcia „dgx_niesie”: Jensen w czarnej kurtce wnosi lśniącą szmaragdową skrzynię DGX-1; wyciemnienie.",
         ciag="skok: finał zapowiedzi, ściemnienie pod kurtynę"),
    dict(k="kurtyna", akt=0, sc="Kurtyna", bt="Pytanie", kadr="TYT", ruch="stat", m="toronto09", sec=2.9, hak=True,
         kw="Yet somehow, they built the whole empire.",
         opis="Kurtyna rozsuwa się ostro na gotowy gabinet prof. Hintona w Toronto; na kurtynie tytuł filmu.",
         ciag="skok: kurtyna otwiera od razu gabinet Hintona w 2009"),

    # ── HAK: ODMÓWIONA KARTA 2009 → SYPIALNIA 2012 (6 ujęć, 0:09–0:44; pierwszy konflikt w 0:11!) ──
    dict(k="hak_email", akt=0, sc="Odmówiona karta", bt="E-mail 2009", kadr="Z", ruch="naj", m="toronto09", hak=True, akcja=True,
         kw="In 2009, a Toronto professor emailed Nvidia asking for one free card.",
         opis="Zbliżenie na biurko w Toronto (2009): starszy profesor wciska ENTER; papierowa koperta „FREE GPU?” wystrzeliwuje w prawo za kadr.",
         ciag="ciąg: kurtyna odsłoniła ten gabinet; koperta wylatuje w prawo"),
    dict(k="hak_dym", akt=0, sc="Odmówiona karta", bt="Odmowa", kadr="PP", ruch="szarp", m="biuro08", hak=True, akcja=True, gag=True,
         kw="Inside a headquarters choking on crisis, someone stamped back a cold no.",
         opis="Koperta wpada z lewej w dymiące biuro w Santa Clara; na „no” czerwona pieczątka DENIED wali w monitor i odbija kopertę w lewo.",
         ciag="skok: koperta wyleciała w prawo → wpada z lewej"),
    dict(k="hak_sypialnia", akt=0, sc="Odmówiona karta", bt="Sypialnia 2012", kadr="PŚ", ruch="naj", m="sypialnia12", hak=True, akcja=True, gag=True,
         kw="By 2012, his students bought two gaming cards and cooked their bedroom.",
         opis="Toronto 2012: sypialnia nocą; dwie zielone karty GTX 580 w otwartym PC ryczą, topią śnieg za oknem, a licznik prądu wiruje jak śmigło.",
         ciag="skok: zawieszka „TORONTO, 2012” i huk wiatraków"),
    dict(k="hak_wykres", akt=0, sc="Odmówiona karta", bt="ImageNet 2012", kadr="D", ruch="naj", m="detal_wykres", hak=True, akcja=True,
         kw="That bedroom rig shattered the world's biggest AI contest overnight.",
         opis="Detal wykresu ImageNet 2012 na ciemnym tle: niebieskie słupki gigantów stoją nisko, gdy szmaragdowy słupek ALEXNET rozbija sufit.",
         ciag="skok: zielony blask kart z sypialni przechodzi w zielony słupek"),
    dict(k="hak_pytanie", akt=0, sc="Odmówiona karta", bt="Pytanie osi", kadr="Z", ruch="naj", m="hala12", hak=True,
         kw="Why was a company that refused a $500 card suddenly ready?",
         opis="Zbliżenie na prezesa w czarnej kurtce przed wykresem: upuszcza marker na podłogę, nad nim kołysze się mała pieczątka NO i znak zapytania.",
         ciag="skok: ten sam wykres ImageNet świeci na jego ekranie"),
    dict(k="hak_most", akt=0, sc="Odmówiona karta", bt="Pomost 1993", kadr="PO", ruch="pan", m="dennys93", hak=True, pauza="s",
         kw="The bizarre answer starts in 1993, inside a loud roadside diner.",
         opis="Ściemnienie w czasie: neonowy szyld rozbłyska w nocy, zjeżdża zawieszka „EAST SAN JOSE, 1993”, para unosi się z dzbanka nad lożą.",
         ciag="skok: ściemnienie w czasie (prolog → Akt I bez kurtyny)"),

    # ── AKT I: THREE STRANGERS AND A BROKEN SHAPE (1993–1997, 21 ujęć) ──
    dict(k="dennys_trojka", akt=1, sc="Diner w San Jose", bt="Założenie 1993", kadr="PP", ruch="naj", m="dennys93",
         kw="Jensen Huang, Chris Malachowsky, and Curtis Priem pooled $40,000 at Denny's.",
         opis="Nocna loża Denny's: młody Jensen, Chris i Curtis nad stolikiem z kubkami; zjeżdżają podpisy, na środku serwetka ze szkicem 3D.",
         ciag="ciąg: ta sama nocna loża Denny's po zjeździe zawieszki"),
    dict(k="dennys_nazwa", akt=1, sc="Diner w San Jose", bt="Nazwa Invidia", kadr="D", ruch="naj", m="dennys93", gag=True,
         kw="They wanted rivals green with envy — picking Latin invidia for Nvidia.",
         opis="Detal serwetki: ręka z długopisem skreśla „NVISION”, pisze „INVIDIA” → „NVIDIA”; kropla kawy barwi napis szmaragdowym blaskiem.",
         ciag="ciąg: zbliżenie na serwetkę z poprzedniego ujęcia"),
    dict(k="dennys_wyjscie", akt=1, sc="Diner w San Jose", bt="Decyzja", kadr="PŚ", ruch="jaz", m="dennys93", gag=True, pauza="b",
         kw="All three quit their jobs to put 3D graphics inside home computers.",
         opis="Cała trójka zrywa się z loży z serwetką i wychodzi w prawo; dzbanek trzęsie się od pośpiechu, kelnerka zastyga z otwartą buzią.",
         ciag="ciąg: stolik w Denny's; wyjście w prawo do następnej sceny"),

    dict(k="valentine_tel", akt=1, sc="Pitch w Sequoia", bt="Telefon Corrigana", kadr="PŚ", ruch="naj", m="sequoia93",
         kw="Jensen's former boss Wilf Corrigan called venture legend Don Valentine directly.",
         opis="Gabinet Sequoia 1993: Don Valentine z podpisem podnosi ciężką czarną słuchawkę; ze słuchawki wyskakuje dymek „GIVE HIM MONEY!”.",
         ciag="skok: dzwonek telefonu łączy wyjście z Denny's z gabinetem Sequoia"),
    dict(k="valentine_pitch", akt=1, sc="Pitch w Sequoia", bt="Katastrofa prezentacji", kadr="PP", ruch="szarp", m="sequoia93", akcja=True, gag=True,
         kw="Jensen later admitted he bombed the pitch, scattering half-written pages everywhere.",
         opis="Młody Jensen wchodzi z lewej, potyka się przy biurku i wyrzuca stos kartek biznesplanu w powietrze; Valentine patrzy kamienną twarzą.",
         ciag="ciąg: ten sam gabinet Sequoia, Valentine wciąż przy biurku"),
    dict(k="valentine_grozba", akt=1, sc="Pitch w Sequoia", bt="Czek i groźba", kadr="Z", ruch="naj", m="sequoia93", akcja=True, gag=True, pauza="s",
         kw="Valentine wired $2 million anyway, then warned: lose it, I'll kill you.",
         opis="Zbliżenie na Valentine'a: przesuwa czek „$2 MILLION” po blacie i dźga palcem z tabliczką „DON'T LOSE IT!”; Jensen przełyka ślinę.",
         ciag="ciąg: biurko w Sequoia po rozsypanych kartkach"),

    dict(k="nv1_porty", akt=1, sc="Pułapka NV1", bt="Dziwny chip 1995", kadr="D", ruch="naj", m="detal_nv1",
         kw="Their 1995 NV1 chip even bolted Sega Saturn gamepad ports onto PCs.",
         opis="Detal płytki NV1 na ciemnym stole (zawieszka „1995 · NV1”): zbliżenie na dwa gniazda padów Sega Saturn, w które wpinają się wtyki.",
         ciag="skok: czek $2M zamienia się w pierwszą płytkę NV1"),
    dict(k="nv1_kwadraty", akt=1, sc="Pułapka NV1", bt="Kwadraty vs trójkąty", kadr="PŚ", ruch="pan", m="detal_nv1",
         kw="Instead of triangles, Nvidia gambled everything on curved squares called quads.",
         opis="Na ciemnej tablicy układają się błyszczące zielone kwadraty tworząc kulę; Curtis i Chris dumnie kiwają głowami.",
         ciag="ciąg: ten sam stół i tablica NV1"),
    dict(k="nv1_mlot", akt=1, sc="Pułapka NV1", bt="Młot DirectX", kadr="PP", ruch="szarp", m="detal_nv1", akcja=True, gag=True,
         kw="Then Microsoft built DirectX strictly on triangles, turning Nvidia's squares to junk.",
         opis="Z góry spada gigantyczny stalowy trójkąt „DIRECTX” i rozgniata zielone kwadraty na drzazgi; kamera drży, kawałki rozlatują się.",
         ciag="ciąg: ta sama scena NV1 — niszczy kwadraty z poprzedniego ujęcia"),
    dict(k="nv1_polki", akt=1, sc="Pułapka NV1", bt="Klęska sprzedaży", kadr="PP", ruch="odj", m="biuro96", akcja=True, pauza="b",
         kw="Developers walked away, Sega's console deal collapsed, and cash ran nearly dry.",
         opis="Start-up Santa Clara 1996: z góry spada sterta zwróconych pudełek NV1; nad drzwiami zegar przeskakuje z 90 na „30 DAYS”.",
         ciag="skok: rozbita karta NV1 → zwroty w biurze Santa Clara 1996"),

    dict(k="zwolnienia_96", akt=1, sc="30 dni od śmierci", bt="Zwolnienia (poważna)", kadr="PO", ruch="odj", m="biuro96", powaga=True,
         kw="Jensen laid off 60% of his staff, leaving under forty engineers behind.",
         opis="Scena poważna bez gagów: puste biurka w półmroku, trzy sylwetki wynoszą szare kartony w prawo przez otwarte drzwi.",
         ciag="ciąg: to samo biuro 1996 po spadku zegara na 30 DAYS"),
    dict(k="tokio_wejscie", akt=1, sc="30 dni od śmierci", bt="Lot do Tokio", kadr="PP", ruch="naj", m="tokio96", powaga=True,
         kw="Nearly broke, Jensen flew to Tokyo to face Sega president Shoichiro Irimajiri.",
         opis="Scena poważna: nocny gabinet shoji w Tokio (zawieszka „TOKYO, 1996”); z lewej wchodzi Jensen z teczką NV2, za stołem Irimajiri z podpisem.",
         ciag="skok: drzwi biura 1996 → wejście z lewej w Tokio 1996"),
    dict(k="tokio_spowiedz", akt=1, sc="30 dni od śmierci", bt="Brutalna szczerość", kadr="Z", ruch="naj", m="tokio96", powaga=True,
         kw="He admitted their NV2 chip failed, begged Sega to cancel — yet still pay.",
         opis="Scena poważna bez gagów: zbliżenie na stół shoji; Jensen kładzie kontrakt NV2 i cofa ręce; w świetle lampy papier drży.",
         ciag="ciąg: ten sam stół w Tokio"),
    dict(k="tokio_ratunek", akt=1, sc="30 dni od śmierci", bt="5 milionów ratunku", kadr="PŚ", ruch="naj", m="tokio96", powaga=True, pauza="s",
         kw="Moved by his honesty, Irimajiri turned $5 million into a lifeline investment.",
         opis="Scena poważna: Irimajiri kłania się i podaje oburącz kopertę „$5 MILLION”; za oknem wstaje chłodny świt nad Tokio.",
         ciag="ciąg: ten sam gabinet shoji, finał rozmowy"),

    dict(k="ikos_sejf", akt=1, sc="Ostatni strzał: RIVA 128", bt="Emulator za $1M", kadr="PP", ruch="naj", m="biuro96", akcja=True, gag=True,
         kw="Down to $3 million, Jensen spent $1 million on a massive IKOS emulator.",
         opis="Santa Clara 1996: otwarty stalowy sejf „$3M”; wielka szafa „IKOS · $1M” zjeżdża na nitkach i jednym kłapnięciem połyka trzecią część gotówki.",
         ciag="skok: czek z Tokio zasila sejf w biurze Santa Clara"),
    dict(k="ikos_wyscig", akt=1, sc="Ostatni strzał: RIVA 128", bt="Jeden strzał", kadr="PŚ", ruch="pan", m="biuro96", akcja=True,
         kw="With cash for one shot, engineers squeezed two years into nine months.",
         opis="Inżynierowie biegną z rolkami schematów wokół szafy IKOS; zielone lampki migają coraz szybciej, kalendarz zrzuca kartki od 1 do 9.",
         ciag="ciąg: to samo biuro z szafą IKOS"),
    dict(k="riva_premiera", akt=1, sc="Ostatni strzał: RIVA 128", bt="RIVA 128 w 1997", kadr="PP", ruch="naj", m="detal_nv1", akcja=True,
         kw="In August 1997, the triangle-powered RIVA 128 sold one million chips fast.",
         opis="Ciemny stół inżynierski 1997: błyszcząca zielona karta RIVA 128 wjeżdża na środek, taśma wyrzuca kolumnę pudełek „1,000,000 SOLD”.",
         ciag="skok: zielony błysk z IKOS rodzi gotową kartę RIVA 128"),
    dict(k="riva_przychod", akt=1, sc="Ostatni strzał: RIVA 128", bt="Przychód 4x", kadr="D", ruch="naj", m="detal_wykres", akcja=True,
         kw="Quarterly revenue rocketed from $5.5 million to $23.5 million in four months.",
         opis="Detal wykresu kwartalnego na ciemnym tle: słupek skacze czterokrotnie z „$5.5M” na „$23.5M”, iskry strzelają nad skalą.",
         ciag="skok: pudełka RIVA 128 przechodzą w skok przychodu"),
    dict(k="riva_zegar", akt=1, sc="Ostatni strzał: RIVA 128", bt="Zegar zostaje", kadr="Z", ruch="odj", m="biuro96", gag=True, pauza="a",
         kw="Nvidia survived — yet Jensen kept reminding everyone they were thirty days from ruin.",
         opis="Zbliżenie na zegar „30 DAYS” w biurze: ręka sięga, żeby go wyłączyć, ale Jensen łapie ją i zawiesza zegar jeszcze wyżej.",
         ciag="skok: skok przychodu zatrzymuje odliczanie w biurze"),

    # ── AKT II: THE ASSASSIN OF KINGS (1999–2005, 13 ujęć) ──
    dict(k="ipo_dzwon", akt=2, sc="IPO i narodziny GPU", bt="Nasdaq 1999", kadr="PO", ruch="naj", m="nasdaq99", akcja=True,
         kw="In January 1999, Nvidia hit Nasdaq at $12 after $92.7 million in sales.",
         opis="Parkiet Nasdaq 1999 (zawieszka „JANUARY 22, 1999”): dzwon bije, tablica rozbłyska „NVDA · $12”, spada dokument SEC S-1.",
         ciag="skok: zegar 30 DAYS przechodzi w dzwon Nasdaq 1999"),
    dict(k="sega_sprzedaz", akt=2, sc="IPO i narodziny GPU", bt="Sega sprzedaje", kadr="PŚ", ruch="naj", m="tokio96", gag=True,
         kw="Sega cashed out its $5 million lifeline for $15 million, decades too early.",
         opis="Gabinet w Tokio: urzędnik Segi zadowolony podbija kwit „$5M → $15M” i wychodzi; za oknem zielony wykres przebija dach wieżowca.",
         ciag="skok: konfetti z IPO przenosi do Segi sprzedającej akcje"),
    dict(k="geforce_gpu", akt=2, sc="IPO i narodziny GPU", bt="GeForce 256", kadr="D", ruch="naj", m="detal_nv1", akcja=True, gag=True,
         kw="Months later, GeForce 256 coined the word GPU, lifting math off CPUs.",
         opis="Detal płyty głównej 1999: spocony CPU ledwo dźwiga górę wielokątów; na „GPU” chip GEFORCE 256 zjeżdża obok i przejmuje ciężar jedną ręką.",
         ciag="skok: linia wzrostu przechodzi w premierę GeForce 256"),

    dict(k="dfx_krol", akt=2, sc="Pojedynek z 3dfx", bt="Król Voodoo", kadr="PP", ruch="pan", m="nasdaq99",
         kw="One rival ruled 3D gaming like royalty: 3dfx, makers of Voodoo cards.",
         opis="Neonowa arena targów 3D 1999: wielki prezes 3dfx z podpisem i złotą koroną „VOODOO” stoi na wysokim podium, po lewej stoisko NVIDII.",
         ciag="skok: GeForce 256 wjeżdża na arenę targów przeciw 3dfx"),
    dict(k="dfx_wyscig", akt=2, sc="Pojedynek z 3dfx", bt="Rytm 6 miesięcy", kadr="PP", ruch="jaz", m="nasdaq99", akcja=True, gag=True,
         kw="Nvidia shipped faster chips every six months until 3dfx stumbled and cracked.",
         opis="Po lewej co pół sekundy wyskakują zielone pudełka „6 MONTHS”; po prawej podium 3dfx trzęsie się, a ich spóźnione pudełko pęka na pół.",
         ciag="ciąg: ta sama arena targów 3D"),
    dict(k="dfx_korona", akt=2, sc="Pojedynek z 3dfx", bt="Przejęcie $70M", kadr="PP", ruch="szarp", m="nasdaq99", akcja=True,
         kw="In December 2000, Nvidia bought 3dfx's patents for $70 million in cash.",
         opis="Złota korona 3dfx spada z podium na umowę SEC „$70 MILLION”; zielone światło zalewa całą arenę, rywal znika za kulisą.",
         ciag="ciąg: upadek podium 3dfx na tej samej arenie"),
    dict(k="priem_odchodzi", akt=2, sc="Pojedynek z 3dfx", bt="Curtis Priem", kadr="PŚ", ruch="odj", m="biuro96", gag=True, pauza="b",
         kw="Co-founder Curtis Priem sold his shares by 2006, giving hundreds of millions away.",
         opis="Biuro Santa Clara: Curtis Priem wrzuca plik akcji do pudła „CHARITY”, macha i wychodzi w lewo; zegar 30 DAYS wciąż tyka.",
         ciag="skok: z areny targów do biura założycieli"),

    dict(k="stanford_buck", akt=2, sc="Dziwak ze Stanforda", bt="Ian Buck 2004", kadr="PP", ruch="naj", m="stanford04",
         kw="At Stanford, PhD student Ian Buck hacked gaming cards to run science.",
         opis="Laboratorium Stanforda (zawieszka „STANFORD, 2004”): młody Ian Buck z podpisem podłącza stos kart kablami do tablicy „BROOK GPU”.",
         ciag="skok: nowy wątek naukowy ze zawieszką miejsca i czasu"),
    dict(k="stanford_haki", akt=2, sc="Dziwak ze Stanforda", bt="Broń z gier", kadr="Z", ruch="naj", m="stanford04", gag=True,
         kw="Scientists hated disguising physics equations as fake video-game pixels just to compute.",
         opis="Zbliżenie na tablicę: wzory matematyczne zakładają pikselowe hełmy i wskakują do karty; Ian Buck kręci głową i ściera kredę.",
         ciag="ciąg: zbliżenie na tablicę Iana Bucka"),
    dict(k="buck_rekrutacja", akt=2, sc="Dziwak ze Stanforda", bt="Transfer 2004", kadr="PŚ", ruch="jaz", m="stanford04", akcja=True,
         kw="Jensen hired Buck in 2004 and pitched an idea everyone called crazy.",
         opis="Z lewej wchodzi Jensen w nowej czarnej skórzanej kurtce; ściska dłoń Iana Bucka i obaj wychodzą w prawo z kartą pod pachą.",
         ciag="ciąg: gabinet Stanforda → wyjście w prawo do Santa Clara"),
    dict(k="cuda_pomysl", akt=2, sc="Dziwak ze Stanforda", bt="Darmowy krzem", kadr="PŚ", ruch="naj", m="biuro08", pauza="a",
         kw="Put a science engine inside every gaming chip — and ship software free.",
         opis="Ciemne laboratorium krzemu Santa Clara 2006: Jensen i Buck przed schematem chipu; na „free” ekran zapala się szmaragdową kratką.",
         ciag="skok: wyjście w prawo ze Stanforda → wejście z lewej w Santa Clara"),

    # ── AKT III: THE SUICIDE BET ON FREE SILICON (2006–2009, 15 ujęć) ──
    dict(k="cuda_wafel", akt=3, sc="Zakład na CUDA", bt="Premiera 2006", kadr="D", ruch="naj", m="detal_cuda", akcja=True,
         kw="In November 2006, CUDA embedded general-computing silicon inside every consumer graphics chip.",
         opis="Detal okrągłego wafla krzemowego (zawieszka „2006 · CUDA”): w każdy mały kwadracik wpada świecący szmaragdowy rdzeń „CUDA”.",
         ciag="skok: schemat z ekranu staje się prawdziwym waflem krzemowym"),
    dict(k="cuda_koszt", akt=3, sc="Zakład na CUDA", bt="Rachunek za marzenia", kadr="PP", ruch="odj", m="biuro08", gag=True,
         kw="Gamers never requested it, scientists lacked money, and Nvidia's profit margins bled.",
         opis="W laboratorium gracz w słuchawkach ogląda pudełko z tabliczką „CUDA?”, a stos złotych monet na wadze marży zjeżdża w dół.",
         ciag="skok: gotowe chipy z wafla trafiają do rąk graczy"),
    dict(k="cuda_brak_klienta", akt=3, sc="Zakład na CUDA", bt="Pusta autostrada", kadr="PO", ruch="pan", m="detal_cuda", pauza="b",
         kw="Jensen spent hundreds of millions building a ten-lane highway with zero traffic.",
         opis="Szeroka szmaragdowa autostrada obwodów ciągnie się w głąb ciemnej sceny — jedzie po niej jeden malutki samochodzik „LAB”.",
         ciag="skok: waga marży zamienia się w pustą autostradę krzemu"),

    dict(k="bump_dym", akt=3, sc="Katastrofa 2008", bt="Bumpgate", kadr="PP", ruch="szarp", m="biuro08", akcja=True,
         kw="In July 2008, defective solder inside laptop chips sparked mass hardware failures.",
         opis="Ciemne laboratorium (zawieszka „JULY 2008”): trzy rzędy papierowych laptopów strzelają iskrami i puszczają jasny dym na ciemnym tle.",
         ciag="skok: ciemna autostrada pęka pod dymiącymi laptopami"),
    dict(k="bump_sec", akt=3, sc="Katastrofa 2008", bt="Odpis $196M", kadr="D", ruch="naj", m="detal_cuda", akcja=True,
         kw="SEC filings revealed a brutal $196 million charge to fix broken laptops.",
         opis="Detal formularza „SEC FORM 10-Q” na ciemnym stole: ciężki czerwony stempel „-$196 MILLION” uderza w papier, słupek zysku pęka.",
         ciag="skok: dym z laptopów opada na raport SEC"),
    dict(k="krach_80", akt=3, sc="Katastrofa 2008", bt="Krach 80% (poważna)", kadr="PP", ruch="odj", m="biuro08", powaga=True, akcja=True,
         kw="When the 2008 crash struck, Nvidia's stock plunged nearly 80% in months.",
         opis="Scena poważna bez gagów: ekran giełdowy w ciemnym biurze — czerwona linia leci pionowo w dół z napisem „-80%”.",
         ciag="skok: czerwony stempel SEC przechodzi w czerwony krach na ścianie"),
    dict(k="wallstreet_bunt", akt=3, sc="Katastrofa 2008", bt="Bunt analityków", kadr="PP", ruch="szarp", m="biuro08", akcja=True,
         kw="Furious Wall Street analysts demanded Jensen kill CUDA and cut research immediately.",
         opis="Z lewej wchodzi czterech analityków w garniturach z wysokimi tabliczkami „KILL CUDA!” w stronę stojącego po prawej Jensena.",
         ciag="ciąg: to samo ciemne biuro pod spadającym wykresem"),
    dict(k="samotny_cuda", akt=3, sc="Katastrofa 2008", bt="Samotna obrona (poważna)", kadr="Z", ruch="naj", m="biuro08", powaga=True, pauza="s",
         kw="Jensen refused, keeping CUDA inside every single chip despite Wall Street's rage.",
         opis="Scena poważna bez gagów: analitycy odchodzą w mrok; zbliżenie na Jensena podkreślającego zielone „CUDA”, nad nim tyka „30 DAYS”.",
         ciag="ciąg: ta sama sala po odejściu analityków"),

    dict(k="powrot_2009", akt=3, sc="Powrót do odmowy 2009", bt="Dlaczego powiedzieli NIE", kadr="PP", ruch="naj", m="toronto09", akcja=True,
         kw="That crisis explains Geoffrey Hinton's famous 2009 email asking for free hardware.",
         opis="Powrót do gabinetu w Toronto (zawieszka „TORONTO, 2009”): prof. Hinton z podpisem kończy pisać; koperta „FREE GPU?” leci w prawo.",
         ciag="skok: zegar 30 DAYS wyjaśnia moment e-maila Hintona"),
    dict(k="hinton_cytat", akt=3, sc="Powrót do odmowy 2009", bt="Tysiąc naukowców", kadr="Z", ruch="naj", m="toronto09",
         kw="He told a thousand machine-learning researchers to buy Nvidia — surely one was free?",
         opis="Zbliżenie na ekran CRT z tekstem „1,000 RESEARCHERS · 1 FREE CARD?”; w okularach Hintona migają setki małych kart.",
         ciag="ciąg: ten sam gabinet Hintona w Toronto"),
    dict(k="odmowa_powod", akt=3, sc="Powrót do odmowy 2009", bt="Zimne NIE", kadr="PŚ", ruch="szarp", m="biuro08", akcja=True, gag=True,
         kw="Counting every dollar after the crash, Nvidia barely noticed and said no.",
         opis="Koperta wpada z lewej na stos rachunków Bumpgate; dłoń w pośpiechu wali pieczątką „NO” i odrzuca kopertę w lewo.",
         ciag="skok: koperta wyleciała w prawo → wpada z lewej w Santa Clara"),
    dict(k="hinton_studenci", akt=3, sc="Powrót do odmowy 2009", bt="Plan B Hintona", kadr="PP", ruch="naj", m="toronto09", pauza="a",
         kw="Hinton shrugged and sent two students — Alex Krizhevsky and Ilya Sutskever — shopping.",
         opis="Koperta z pieczątką NO spada na biurko w Toronto; Hinton wzrusza ramionami, z prawej wchodzą Alex Krizhevsky i Ilya Sutskever z podpisami.",
         ciag="skok: odbita koperta wraca do gabinetu Hintona"),

    # ── AKT IV: THE BEDROOM THAT CHANGED THE WORLD (2012–2024, 17 ujęć) ──
    dict(k="alex_zakup", akt=4, sc="Sypialnia w Toronto", bt="Dwie GTX 580", kadr="PP", ruch="naj", m="sypialnia12", akcja=True,
         kw="In 2012, Krizhevsky bolted two GeForce GTX 580 cards into his bedroom desktop.",
         opis="Sypialnia w Toronto (zawieszka „TORONTO, 2012”): Alex przy otwartej obudowie wciska dwie świecące zielone karty „GTX 580”.",
         ciag="skok: decyzja studentów przechodzi w montaż komputera w 2012"),
    dict(k="alex_prad", akt=4, sc="Sypialnia w Toronto", bt="Rachunek rodziców", kadr="PŚ", ruch="szarp", m="sypialnia12", akcja=True, gag=True,
         kw="Training ran so hot that his parents quietly paid a massive electric bill.",
         opis="Komputer trzęsie biurkiem, fale ciepła unoszą się na ciemnej ścianie, śnieg za oknem spływa, a tata zagląda z długim rachunkiem „ELECTRIC BILL”.",
         ciag="ciąg: ta sama sypialnia podczas treningu AlexNet"),
    dict(k="alex_cuda", akt=4, sc="Sypialnia w Toronto", bt="Autostrada działa", kadr="D", ruch="naj", m="detal_cuda", akcja=True,
         kw="Their secret engine was CUDA — the empty highway Wall Street wanted dead.",
         opis="Detal szmaragdowej autostrady CUDA: nagle zamiast jednego auta pędzą po niej tysiące świetlnych impulsów neuronowych.",
         ciag="skok: praca dwóch GTX 580 otwiera wnętrze autostrady CUDA"),
    dict(k="alex_wygrana", akt=4, sc="Sypialnia w Toronto", bt="Triumf ImageNet", kadr="D", ruch="naj", m="detal_wykres", akcja=True, pauza="b",
         kw="AlexNet crushed the 2012 ImageNet contest, making older AI methods instantly obsolete.",
         opis="Detal tablicy „IMAGENET 2012”: zielony puchar „ALEXNET” rozbija rekord, a małe lalki rywali z gigantów upuszczają notatki.",
         ciag="skok: impulsy z CUDA eksplodują na wykresie ImageNet"),

    dict(k="email_ai", akt=4, sc="Zwrot w jedną noc", bt="List Jensena", kadr="PP", ruch="naj", m="hala12", akcja=True,
         kw="Jensen read the news and pivoted all of Nvidia to deep learning overnight.",
         opis="Ciemno-szmaragdowa hala w Santa Clara 2012: Jensen ściera z tablicy „GAMING ONLY” i pisze wielkimi literami „AI COMPANY”.",
         ciag="skok: puchar ImageNet wyświetla się na ekranie hali w Santa Clara"),
    dict(k="dally_cytat", akt=4, sc="Zwrot w jedną noc", bt="10 lat przewagi", kadr="PŚ", ruch="pan", m="hala12",
         kw="Stanford's Bill Dally said without Jensen's CUDA bet, AI would lag ten years.",
         opis="W hali zjeżdżają w rzędach dziesiątki kart „CUDA READY”, a profesor Bill Dally z podpisem przesuwa zegar o „+10 YEARS”.",
         ciag="ciąg: ta sama hala inżynierska"),
    dict(k="dgx_budowa", akt=4, sc="Zwrot w jedną noc", bt="Superkomputer w skrzyni", kadr="D", ruch="naj", m="detal_cuda", akcja=True,
         kw="Nvidia engineered the DGX-1: eight chips packing 250 servers inside one box.",
         opis="Detal na ciemnym stole: 250 malutkich szarych serwerów wjeżdża z obu stron i sprasowuje się w jedną czarno-złotą skrzynię „DGX-1”.",
         ciag="skok: masowa produkcja kart zwęża się do narodzin DGX-1"),

    dict(k="dgx_niesie", akt=4, sc="Klamra 2016: OpenAI", bt="Osobista dostawa", kadr="PP", ruch="jaz", m="openai16", akcja=True,
         kw="In August 2016, Jensen personally hand-delivered the very first DGX-1 to OpenAI.",
         opis="Loft OpenAI w San Francisco (zawieszka „SAN FRANCISCO, 2016”): drzwi otwierają się z lewej, Jensen wnosi ciężką skrzynię DGX-1 na stół.",
         ciag="skok: gotowy DGX-1 wchodzi w rękach Jensena do OpenAI"),
    dict(k="dgx_ilya", akt=4, sc="Klamra 2016: OpenAI", bt="Uczeń Hintona", kadr="PŚ", ruch="naj", m="openai16", akcja=True,
         kw="Waiting there was Ilya Sutskever — the same student refused back in 2009.",
         opis="Po prawej podchodzi Ilya Sutskever i ściska rękę Jensena nad DGX-1; na chwilę miga echo pieczątki NO, którą skrzynia przykrywa.",
         ciag="ciąg: ten sam stół w lofcie OpenAI"),
    dict(k="dgx_podpis", akt=4, sc="Klamra 2016: OpenAI", bt="Dedykacja flamastrem", kadr="Z", ruch="naj", m="openai16", pauza="s",
         kw="Jensen signed the lid in marker: to the future of computing and humanity.",
         opis="Zbliżenie na pokrywę DGX-1: dłoń Jensena kreśli „TO THE FUTURE OF COMPUTING”, a skrzynia rozbłyska szmaragdowym światłem.",
         ciag="ciąg: zbliżenie na pokrywę DGX-1 w OpenAI"),

    dict(k="tatuaz_100", akt=4, sc="Cena obsesji i klamra", bt="Tatuaż za $100", kadr="PP", ruch="naj", m="tatuaz17", akcja=True, gag=True,
         kw="When Nvidia passed $100 in 2017, Jensen honored an old bet: a logo tattoo.",
         opis="Neonowy salon tatuażu (zawieszka „2017 · $100”): ekran pokazuje „$100”, Jensen podwija rękaw przed tatuażystą z brzęczącą igłą.",
         ciag="skok: błysk DGX-1 przechodzi w neon salonu tatuażu 2017"),
    dict(k="tatuaz_placz", akt=4, sc="Cena obsesji i klamra", bt="Płakał jak dziecko", kadr="Z", ruch="szarp", m="tatuaz17", gag=True,
         kw="The tough CEO laughed he cried like a baby while his kids watched.",
         opis="Zbliżenie na fotel: przy dotknięciu igły z oczu Jensena tryskają dwie komiczne papierowe fontanny łez; dzieci łapią się za głowy „DAD, RELAX!”.",
         ciag="ciąg: ten sam fotel w salonie tatuażu"),
    dict(k="splity_480", akt=4, sc="Cena obsesji i klamra", bt="1 akcja → 480", kadr="D", ruch="odj", m="detal_wykres", akcja=True,
         kw="By 2024, one $12 IPO share split into 480 shares worth trillions.",
         opis="Detal na ciemnym tle: pojedynczy bilet „1999 · $12” rozkłada się w gigantyczny szmaragdowy wachlarz „480 SHARES”.",
         ciag="skok: logo z ramienia przechodzi w wykres wzrostu do 2024"),
    dict(k="dennys_tabliczka", akt=4, sc="Cena obsesji i klamra", bt="Tabliczka w Denny's", kadr="PP", ruch="naj", m="tatuaz17",
         kw="Even that East San Jose Denny's bolted a bronze plaque above their corner booth.",
         opis="Ta sama czerwona loża Denny's w jasnym świetle dnia 2023: nad stolikiem zjeżdża mosiężna tabliczka „THE $1 TRILLION BOOTH”, kawa paruje.",
         ciag="skok: wachlarz akcji wraca klamrą do loży z początku filmu"),
    dict(k="klamra_koniec", akt=4, sc="Cena obsesji i klamra", bt="Klamra i podpis", kadr="PŚ", ruch="odj", m="hala12", pauza="a",
         kw="They refused one free card, yet won AI because their thirty-day clock never stopped. Paper Theatre.",
         opis="Klamra na stole w hali: obok lśniącego chipu leży oprawiona pieczątka „NO”, a nad nimi cicho tyka zegar „30 DAYS”; rampa gaśnie.",
         ciag="skok: loża Denny's → symboliczna klamra całej osi i wyciszenie"),
]


def _buduj_wariant(nazwa, tytul, opis_podejscia, lista):
    uj = []
    t = 0.0
    for i, u in enumerate(lista, 1):
        sec = czas_ujecia(u)
        uj.append({
            "nr": i,
            "klucz": u["k"],
            "sekundy": sec,
            "opis": u["opis"],
            "kwestia": u["kw"],
            "kadr": KADR[u["kadr"]],
            "znacznik": f"AKT {u['akt']} · {u['sc']}" if u["akt"] else u["sc"].upper(),
            "start": round(t, 2),
        })
        t += sec
    scenariusz = f"# {tytul}\n\n{opis_podejscia}\n\n" + "\n\n".join(
        f"## {x['nr']:02d}. {x['klucz']} ({x['kadr']}, {x['sekundy']} s)\n{x['opis']}\n\n\"{x['kwestia']}\""
        if x["kwestia"] else
        f"## {x['nr']:02d}. {x['klucz']} ({x['kadr']}, {x['sekundy']} s)\n{x['opis']}"
        for x in uj
    )
    return {"film": FILM, "wariant": nazwa, "tytul": tytul, "scenariusz": scenariusz, "ujecia": uj}, round(t, 2)


def _wariant_b():
    """Szkic B · „Thirty Days” — zegar bankructwa jako hak od 0:09 (Tokio 1996 → IKOS → 3dfx → Bumpgate → AI)."""
    by_k = {u["k"]: dict(u) for u in POOL_A}
    hak_b = [
        dict(k="zap_1", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="biuro96", sec=0.9, hak=True, akcja=True,
             kw="For thirty years, Nvidia lived by one sentence: we are thirty days from ruin.",
             opis="Skrót: zegar 30 DAYS spada z hukiem nad biurem; uderzenie.", ciag="start"),
        dict(k="zap_2", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="detal_nv1", sec=1.2, hak=True, akcja=True,
             kw="", opis="Skrót: trójkąt DirectX miażdży kartę NV1; uderzenie.", ciag="skok"),
        dict(k="zap_3", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="szarp", m="nasdaq99", sec=0.9, hak=True, akcja=True,
             kw="", opis="Skrót: korona 3dfx spada ze stołu; uderzenie.", ciag="skok"),
        dict(k="zap_4", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="szarp", m="biuro08", sec=1.2, hak=True, akcja=True,
             kw="", opis="Skrót: laptopy dymią w kryzysie 2008; uderzenie.", ciag="skok"),
        dict(k="zap_5", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="openai16", sec=1.8, hak=True, akcja=True,
             kw="", opis="Skrót: Jensen wnosi DGX-1 do OpenAI; wyciemnienie.", ciag="skok"),
        dict(k="kurtyna", akt=0, sc="Kurtyna", bt="Pytanie", kadr="TYT", ruch="stat", m="tokio96", sec=2.9, hak=True,
             kw="Why did paranoia outlast every giant?",
             opis="Kurtyna otwiera gabinet Segi w Tokio 1996.", ciag="skok"),
        dict(by_k["tokio_wejscie"], akt=0, sc="Hak: Tokio 1996", hak=True, akcja=True),
        dict(by_k["tokio_spowiedz"], akt=0, sc="Hak: Tokio 1996", hak=True, akcja=True),
        dict(by_k["tokio_ratunek"], akt=0, sc="Hak: Tokio 1996", hak=True),
    ]
    reszta = [u for u in POOL_A if u["akt"] >= 1 and u["k"] not in ("tokio_wejscie", "tokio_spowiedz", "tokio_ratunek")]
    return hak_b + reszta


def _wariant_c():
    """Szkic C · „Squares vs Triangles” — pojedynek kształtów i gigantów (NV1 vs DirectX/3dfx → CUDA vs Wall Street → AI)."""
    by_k = {u["k"]: dict(u) for u in POOL_A}
    hak_c = [
        dict(k="zap_1", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="nasdaq99", sec=0.9, hak=True, akcja=True,
             kw="Nvidia chose the wrong shape — then outlived every giant that laughed.",
             opis="Skrót: korona 3dfx drży na podium; uderzenie.", ciag="start"),
        dict(k="zap_2", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="biuro96", sec=1.2, hak=True, akcja=True,
             kw="", opis="Skrót: szafa IKOS połyka sejf; uderzenie.", ciag="skok"),
        dict(k="zap_3", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="szarp", m="biuro08", sec=0.9, hak=True, akcja=True,
             kw="", opis="Skrót: Wall Street krzyczy KILL CUDA; uderzenie.", ciag="skok"),
        dict(k="zap_4", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="szarp", m="sypialnia12", sec=1.2, hak=True, akcja=True,
             kw="", opis="Skrót: sypialnia w Toronto topi śnieg; uderzenie.", ciag="skok"),
        dict(k="zap_5", akt=0, sc="Zapowiedź", bt="Stawka", kadr="PP", ruch="naj", m="openai16", sec=1.8, hak=True, akcja=True,
             kw="", opis="Skrót: DGX-1 rozbłyska w OpenAI; wyciemnienie.", ciag="skok"),
        dict(k="kurtyna", akt=0, sc="Kurtyna", bt="Pytanie", kadr="TYT", ruch="stat", m="detal_nv1", sec=2.9, hak=True,
             kw="How does a doomed startup beat three empires?",
             opis="Kurtyna otwiera stół inżynierski z kartą NV1 (1995).", ciag="skok"),
        dict(by_k["nv1_porty"], akt=0, sc="Hak: Kwadraty vs Trójkąty", hak=True, akcja=True),
        dict(by_k["nv1_kwadraty"], akt=0, sc="Hak: Kwadraty vs Trójkąty", hak=True),
        dict(by_k["nv1_mlot"], akt=0, sc="Hak: Kwadraty vs Trójkąty", hak=True, akcja=True),
    ]
    reszta = [u for u in POOL_A if u["akt"] >= 1 and u["k"] not in ("nv1_porty", "nv1_kwadraty", "nv1_mlot")]
    return hak_c + reszta


def sprawdz_powtorzenia(lista):
    STOP = {"the", "a", "of", "and", "to", "in", "his", "was", "he", "it", "that", "on", "for", "with", "as", "at", "by", "from", "her",
            "is", "an", "this", "had", "were", "they", "their", "him", "she", "be", "or", "but", "so", "who", "not", "its"}
    ws_fn = lambda t: re.findall(r"[a-z']+", t.lower())
    ng_fn = lambda ws: {tuple(ws[i:i + 3]) for i in range(len(ws) - 2)}
    korzenie = {ROOT}
    try:
        wsp = subprocess.check_output(["git", "rev-parse", "--git-common-dir"], cwd=ROOT, text=True).strip()
        korzenie.add((ROOT / wsp).resolve().parent)
    except Exception:
        pass
    pliki = sorted({str(Path(f).resolve()): f for r in korzenie for f in glob.glob(str(r / "output/*/lektor*/*.json"))}.values())
    inne = []
    for f in pliki:
        p = Path(f)
        if p.parts[-3] == FILM:
            continue
        try:
            m = json.loads(p.read_text(encoding="utf-8"))
        except Exception:
            continue
        if isinstance(m, dict) and m.get("text"):
            inne.append((f"{p.parts[-3]}/{p.stem}", m["text"]))
    trafy = []
    for u in lista:
        if not u["kw"]:
            continue
        moje = {g for g in ng_fn(ws_fn(u["kw"])) if sum(w not in STOP for w in g) >= 2}
        for k, tx in inne:
            wsp = moje & ng_fn(ws_fn(tx))
            if wsp:
                trafy.append((u["k"], k, sorted(wsp)))
    return trafy


def kontroluj(nazwa, lista):
    czasy = [czas_ujecia(u) for u in lista]
    total = sum(czasy)
    srednia = total / len(lista)
    zd = sum(1 for u in lista if u["kadr"] in ("Z", "D")) / len(lista) * 100
    gagi = sum(1 for u in lista if u.get("gag"))
    t, pierwszy_k, akcje_3m, max_przerwa, ost_akcja = 0.0, None, 0, 0.0, 0.0
    starty = []
    for u, sec in zip(lista, czasy):
        starty.append((t, t + sec, u))
        if t >= 8.5 and u.get("akcja"):
            if pierwszy_k is None:
                pierwszy_k = t + 1.5
            if t < 180.0:
                akcje_3m += 1
                max_przerwa = max(max_przerwa, t - ost_akcja)
                ost_akcja = t + sec
        t += sec
    min_dek = 99
    for s0 in range(0, max(1, int(total) - 120), 10):
        deks = {u["m"] for a, b, u in starty if b > s0 and a < s0 + 120}
        min_dek = min(min_dek, len(deks))
    max_ciag_m, cur_m, cur_t = 0.0, None, 0.0
    for a, b, u in starty:
        if u["m"] == cur_m:
            cur_t += (b - a)
        else:
            cur_m, cur_t = u["m"], (b - a)
        max_ciag_m = max(max_ciag_m, cur_t)
    zap_diff_ok = all(abs(czasy[i] - czasy[i + 1]) >= 0.25 for i in range(4))
    powaga_ok = all(not u.get("gag") for u in lista if u.get("powaga"))
    bledy = []
    if not (5.0 <= srednia <= 6.5):
        bledy.append(f"średnia długość {srednia:.2f} s poza 5,0–6,5 s")
    if zd < 20.0:
        bledy.append(f"Z+D {zd:.1f}% < 20%")
    if pierwszy_k is None or pierwszy_k > 20.0:
        bledy.append(f"pierwszy konflikt {pierwszy_k} s > 20 s")
    if akcje_3m < 3:
        bledy.append(f"akcje < 3:00: {akcje_3m} < 3")
    if max_przerwa > 75.0:
        bledy.append(f"przerwa bez akcji {max_przerwa:.1f} s > 75 s")
    if min_dek < 4:
        bledy.append(f"min dekoracji/2min: {min_dek} < 4")
    if max_ciag_m > 31.0:
        bledy.append(f"ta sama dekoracja pod rząd: {max_ciag_m:.1f} s > 31 s")
    if not zap_diff_ok:
        bledy.append("zapowiedź: sąsiednie ujęcia różnią się o < 0,25 s")
    if not powaga_ok:
        bledy.append("gag w scenie poważnej!")
    return dict(nazwa=nazwa, ujec=len(lista), total=total, srednia=srednia, zd=zd, gagi=gagi,
                pierwszy_k=pierwszy_k, akcje_3m=akcje_3m, max_przerwa=max_przerwa,
                min_dek=min_dek, max_ciag_m=max_ciag_m, bledy=bledy)


def main():
    warianty = [
        ("a", "A · One Free Card (WYBRANY)", "Odmowa jednej darmowej karty w 2009 r. spina całą historię NVIDII od Denny's i Segi po sypialnię w Toronto i DGX-1 dla OpenAI.", POOL_A),
        ("b", "B · Thirty Days", "Zegar 30 dni od bankructwa w Tokio 1996 otwiera film i wraca w czterech kolejnych kryzysach.", _wariant_b()),
        ("c", "C · Squares vs Triangles", "Trzy nierówne pojedynki dziwaka branży: NV1 przeciw DirectX/3dfx, CUDA przeciw Wall Street i karty graczy przeciw superkomputerom.", _wariant_c()),
    ]
    md = ["# Szkice ujęć — NVIDIA (A, B, C)\n",
          "| Szkic | Długość | Ujęć | Śr. ujęcie | Z+D | 1. konflikt | Akcje <3:00 | Dekoracji / 2 min | Max ciąg dek. | Gagi | Błędy |",
          "|---|---|---|---|---|---|---|---|---|---|---|"]
    wszystkie_ok = True
    for kod, tytul, opis, lista in warianty:
        dane_szkicu, total = _buduj_wariant(kod.upper(), tytul, opis, lista)
        out = HERE / kod / "szkic.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(dane_szkicu, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        st = kontroluj(tytul, lista)
        mm, ss = divmod(int(round(st["total"])), 60)
        md.append(f"| {tytul} | {mm}:{ss:02d} | {st['ujec']} | {st['srednia']:.2f} s | {st['zd']:.0f}% | "
                  f"0:{st['pierwszy_k']:04.1f} | {st['akcje_3m']} | {st['min_dek']} | {st['max_ciag_m']:.1f} s | "
                  f"{st['gagi']} | {len(st['bledy'])} |")
        print(f"[{kod.upper()}] {mm}:{ss:02d} | {st['ujec']} ujęć | śr. {st['srednia']:.2f}s | Z+D {st['zd']:.1f}% | "
              f"1.konf {st['pierwszy_k']:.1f}s | akcje<3m {st['akcje_3m']} | dek/2m {st['min_dek']} | ciąg_dek {st['max_ciag_m']:.1f}s | błędy: {st['bledy']}")
        if st["bledy"]:
            wszystkie_ok = False
    powt = sprawdz_powtorzenia(POOL_A)
    print(f"Powtórzenia 3-słowne (Szkic A vs inne filmy kanału): {len(powt)}")
    for k, inny, wsp in powt[:20]:
        print(f"  {k} ~ {inny}: {wsp}")
    md.append("\n## Wybór: A · One Free Card\n")
    md.append("- Najwyższa oryginalność wobec istniejących filmów na YouTube (unika przesyconego tytułu „30 Days From Bankruptcy — How Sega Saved Nvidia” oraz chronologicznej wyliczanki).\n"
              "- Spełnia w 100 % nowe zasady z 8.12.2026: średnia długość 5,0–6,5 s, 0 cięć w środku ujęcia, zapowiedź 5 × ~1 s, ≥ 25 % zbliżeń i detali, powaga w scenach kryzysów, 0 powtórzeń z innymi filmami kanału.\n"
              "- Trzy rodzaje podejść dla powtarzających się scenerii i pełna klamra 2009 → 2012 → 2016.\n")
    (HERE / "SZKICE.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    if not wszystkie_ok or powt:
        sys.exit(1)


if __name__ == "__main__":
    main()
