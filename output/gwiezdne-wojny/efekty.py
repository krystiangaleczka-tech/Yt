"""Zdarzenia dźwiękowe filmu: co brzmi, w której sekundzie ujęcia i z jakiej kategorii paczki.

Kod nie liczy żadnego dźwięku (reżyser 10.12.2026: „Wywal syntezę muzyki i SFX w kodzie — niech kod tylko wyzwala
gotowe, prawdziwe pliki z lokalnej paczki”; Podręcznik → Dźwięk). Chwile bierze z funkcji cz_<klucz>() ujęć, więc obraz
i dźwięk mają jedno źródło: po nagraniu lektora oba przesuną się razem. Miks (losowanie wariantu, ściszenie pod lektorem)
dochodzi, kiedy reżyser wybierze źródło paczki.

  python3 -B -I efekty.py   → sprawdza listę i zapisuje docs/filmy/gwiezdne-wojny/DZWIEK.md
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import render  # noqa: E402

RAPORT = HERE.parents[1] / "docs/filmy/gwiezdne-wojny/DZWIEK.md"

KATEGORIE = {  # kategoria → jakiego pliku szukać (w nawiasie liczba wariantów, żeby powtórka nie brzmiała jak kopia)
    "maszyna: klawisz": "uderzenie czcionki mechanicznej maszyny do pisania, suche, blisko (5)",
    "maszyna: klawisz mocno": "to samo, uderzone z siłą, z dociskiem wałka (3)",
    "maszyna: powrót wózka": "dźwignia, terkot wózka i dzwonek (1)",
    "maszyna: kartka z wałka": "szybkie wyrwanie kartki z wałka (1)",
    "porcelana: sunie": "filiżanka na spodku jedzie po drewnie i brzęka (1)",
    "porcelana: staje": "krótki brzęk łyżeczki o spodek (1)",
    "papier: strona": "przewrócenie pojedynczej strony, suche (4)",
    "papier: gruba karta": "otwarcie i zamknięcie twardej okładki (2)",
    "papier: odklejanie": "taśma albo naklejka odrywana jednym ruchem (2)",
    "papier: przyklejenie": "płaskie klepnięcie dłonią w papier (2)",
    "papier: zwinięcie": "gruby papier odskakuje i się zwija (2)",
    "papier: spada": "lekki szelest kartki na podłodze (2)",
    "metal: spinacz": "spinacz biurowy zatrzaskuje się na pliku (1)",
    "metal: sprężynka": "mała sprężynka odskakuje i drga (1)",
    "metal: gwóźdź": "gwóźdź puszcza i dzwoni o marmur (1)",
    "pieczątka": "drewniana pieczątka o papier na twardym blacie (4)",
    "pieczątka: wielka": "ciężkie uderzenie drewna, niski dół, krótki pogłos hali (1)",
    "roleta": "płócienna roleta okienka opada i stuka listwą (3)",
    "drzwi: domknięcie": "ciężkie drzwi z litego drewna, głuche domknięcie w marmurowym holu (1)",
    "tablica: kołysze się": "karton stuka o drewno, coraz ciszej (1)",
    "tablica: upadek": "duży karton uderza krawędzią, potem pada na płask na marmur (1)",
    "ruch: kroki": "kroki w butach po scenicznych deskach (4)",
    "kamera: świst": "krótki świst szybkiego najazdu, 0,3 s (3)",
    "kurz: puf": "miękkie sapnięcie kurzu (2)",
    "tło: noc w pokoju": "cichy pokój, zegar za ścianą, noc za oknem (1, w pętli)",
    "tło: pusta scena": "powietrze pustej sali, bardzo cicho (1, w pętli)",
    "tło: urząd": "hala z okienkami, daleki szmer (1, w pętli)",
    "ruch: skok": "skok na poduszce, sprężyny i miękkie lądowanie (3)",
    "ruch: poślizg": "zjazd po trawie i ziemi, zakończony głuchym upadkiem (2)",
    "rakieta: syk": "krótki syk zimnego ognia, papierowa rakieta na drucie (2)",
    "rakieta: spalone": "ciche skwierczenie osmalonych włosów (1)",
    "metal: dźwięk na marmurze": "mała blaszka uderza o marmur i się toczy (1)",
    "drzwi: trzask": "ciężkie drzwi zatrzaskują się, długi pogłos holu (1)",
    "talerz": "talerz podniesiony z obrusa i odstawiony, brzęk sztućców (2)",
    "tkanina: szarpnięcie": "jedno szarpnięcie obrusa, trzepot (2)",
    "ołówek": "szybkie rysowanie grubym ołówkiem (2)",
    "worek": "ciągnięty i puszczony płócienny worek, głuche klapnięcie (2)",
    "kosz: wiklina": "coś lekkiego wpada do wiklinowego kosza (1)",
    "kapelusz: filc": "filc kładziony na wiklinie, stłumione puknięcie (2)",
    "pieczątka: filc": "pieczątka trafia w filc zamiast w papier, głucho (1)",
    "kurtyna": "ciężka kurtyna domyka się albo rozsuwa jednym szurnięciem (2)",
    "telewizor: szum": "szum pustego kanału lampowego telewizora (1, w pętli)",
    "telewizor: przełączenie": "klik gałki i skok głośności (1)",
    "tło: poranek w domu": "dom w sobotni ranek, ptaki za oknem (1, w pętli)",
    "tło: restauracja": "gwar, sztućce, daleki fortepian (1, w pętli)",
    "tło: pokój zimą": "cichy pokój, wiatr za szybą (1, w pętli)",
    "tło: wiatr w trawie": "wiatr w wysokiej trawie, daleki bęben (1, w pętli)",
    "tło: ulica studia": "upał, cykady, daleki samochód (1, w pętli)",
    "tło: gabinet": "wytłumiony gabinet, zegar stojący (1, w pętli)",
    "tło: marmurowy hol": "pusty hol z długim pogłosem (1, w pętli)",
}


def _cz(klucz):
    for m in render._MIEJSCA:
        if hasattr(m, "cz_" + klucz):
            return getattr(m, "cz_" + klucz)()
    raise KeyError(f"ujęcie {klucz} nie ma funkcji cz_{klucz}()")


def z_d_maszyna(c, T):
    z = [(0.0, "tło: noc w pokoju", "tło przez całe ujęcie")]
    z += [(u[0], "maszyna: klawisz mocno" if u[4] else "maszyna: klawisz", f"litera {u[1]}") for u in c["uderzenia"]]
    return z + [(c["powrot"][0], "maszyna: powrót wózka", "wózek wraca, kartka idzie o wiersz w górę"),
                (c["najazd"], "kamera: świst", "szybki najazd na EPISODE ONE"), (c["staje"] - 0.35, "porcelana: sunie", "filiżanka jedzie do krawędzi blatu"),
                (c["staje"], "porcelana: staje", "staje z połową spodka za krawędzią"), (c["wyjazd"], "maszyna: kartka z wałka", "kartka wyskakuje z maszyny")]


def z_d_jeden(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.05, "papier: gruba karta", "otwiera się okładka"), (c["okladka"], "papier: gruba karta", "okładka uderza o pulpit"),
            (c["kartka"][0], "papier: strona", "przewraca się pierwsza strona"), (c["najazd1"], "kamera: świst", "szybki najazd na kalendarz"), (c["january"], "papier: spada", "kartka z kalendarza wpada na stronę"),
            (c["spinacz"], "metal: spinacz", "spinacz łapie kartkę")] + [(q, "maszyna: klawisz", f"cyfra {z}") for q, z in zip(c["rok"], "1975")] + [(c["najazd2"], "kamera: świst", "szybki najazd na EPISODE ONE")]


def z_d_dwa(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie")] + [(max(0.0, q), "papier: strona", f"strona {i + 1}") for i, q in enumerate(c["strony"])] + [
        (c["najazd"], "kamera: świst", "szybki najazd na ostatnią stronę"), (c["sprezynka"], "metal: sprężynka", "wyskakuje tabliczka EPISODE TWO")]


def z_d_cztery(c, T):
    z = [(0.0, "tło: urząd", "tło przez całe ujęcie"), (0.0, "papier: odklejanie", "ONE odłazi od okładki"), (c["odrywa"], "papier: odklejanie", "ONE puszcza"), (1.6, "papier: spada", "ONE opada na podłogę"),
         (c["four"], "papier: przyklejenie", "FOUR klepnięte dłonią"), (c["odjazd"], "kamera: świst", "kamera szarpie w tył")]
    for i, q in enumerate(c["pieczatki"]):
        z += [(q, "pieczątka", f"REJECTED nr {i + 1}"), (q + 0.16, "roleta", f"opada roleta okienka nr {i + 1}")]
    return z + [(c["duza"], "pieczątka: wielka", "największa pieczątka spłaszcza okładkę"), (c["duza"] + 0.02, "kurz: puf", "kurz spod pieczątki"),
                (c["duza"] + 0.05, "papier: zwinięcie", "okładka zwisa na rękach jak naleśnik"), (c["duza"] + 0.16, "roleta", "opada ostatnia roleta")]


def z_d_pytanie(c, T):
    return [(0.0, "tło: pusta scena", "tło przez całe ujęcie"), (0.05, "ruch: kroki", "Lucas wchodzi do okładki"), (c["four"], "papier: przyklejenie", "przygładza lewy róg FOUR"),
            (c["plan"], "papier: zwinięcie", "prawy róg odskakuje"), (c["plan"] + 0.15, "ruch: kroki", "bieg na drugą stronę"), (c["docisk"], "papier: przyklejenie", "dociska prawy róg"),
            (c["lewy2"], "papier: zwinięcie", "lewy róg odskakuje drugi raz"), (c["v"], "papier: przyklejenie", "obie dłonie na obu końcach"), (c["oba"], "papier: zwinięcie", "oba rogi naraz, spod FOUR widać ONE")]


def z_d_tytul(c, T):
    return [(0.0, "tło: marmurowy hol", "tło przez całe ujęcie"), (c["zatrz"], "drzwi: domknięcie", "skrzydło się domyka"), (c["zatrz"] + 0.05, "tablica: kołysze się", "tytuł kołysze się na gwoździach"),
            (c["ud"], "pieczątka: wielka", "REJECTED uderza w drzwi obok tytułu"), (c["ud"] + 0.02, "metal: gwóźdź", "pierwszy gwóźdź wyskakuje"),
            (c["zryw"], "metal: gwóźdź", "tytuł zrywa się z drugiego"), (c["ladu"], "tablica: upadek", "krawędź uderza o marmur, tytuł pada na płask"), (c["klap"] + 0.12, "kurz: puf", "kurz spod tablicy")]


# ---------- akt 1 ----------

def z_flash_chce(c, T):
    return [(0.0, "tło: poranek w domu", "tło przez całe ujęcie"), (0.0, "telewizor: szum", "ekran śnieży")] + [(q, "ruch: skok", "chłopiec skacze na poduszce") for q in c["skoki"]] + [
        (c["start"], "rakieta: syk", "rakieta wylatuje z ekranu"), (c["nad"], "rakieta: spalone", "osmala grzywkę"), (c["nad"] + 1.6, "rakieta: syk", "wraca nad oknem"), (c["lapie"], "papier: przyklejenie", "chłopiec łapie rakietę w ramiona")]


def z_serial_srodek(c, T):
    return [(0.0, "tło: poranek w domu", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "bieg z miską"), (c["zrywa"], "papier: odklejanie", "zrywa kartkę SATURDAY"), (c["zrywa"] + 1.1, "papier: spada", "kartka ląduje na dywanie"),
            (c["tabl"] - 0.22, "kamera: świst", "szybki najazd na ekran"), (c["tabl"], "telewizor: przełączenie", "CHAPTER 8 już trwa"), (c["wraca"], "ruch: kroki", "cofa się za drzwi"), (c["zaglada"], "ruch: kroki", "zagląda jeszcze raz")]


def z_flash_odmowa(c, T):
    return [(0.0, "tło: marmurowy hol", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "Lucas idzie z rakietą"), (c["trzask"], "drzwi: trzask", "drzwi odcinają dziób"), (c["trzask"] + 0.03, "kamera: świst", "szybki najazd na ucięty kadłub"),
            (c["laduje"], "metal: dźwięk na marmurze", "dziób spada i się toczy"), (c["but"], "papier: przyklejenie", "dziób zatrzymuje się na bucie")]


def z_flash_wlasny(c, T):
    return [(0.0, "tło: restauracja", "tło przez całe ujęcie"), (0.0, "ołówek", "Lucas rysuje na obrusie"), (c["talerz"], "talerz", "Coppola unosi talerz"), (c["szarp"], "tkanina: szarpnięcie", "kelner ściąga obrus"),
            (c["szarp"] + 0.05, "porcelana: staje", "kieliszki brzęczą i stoją"), (c["reka"], "ołówek", "ołówek stuka o goły blat")]


def z_d_agent(c, T):
    return [(0.0, "tło: pokój zimą", "tło przez całe ujęcie"), (0.0, "papier: strona", "kartki wlatują"), (c["bok"], "papier: strona", "obrót na bok"), (c["do_gory"], "papier: strona", "obrót do góry nogami"),
            (c["tyl"], "papier: strona", "czyta od tyłu"), (c["oddaje"], "papier: strona", "oddaje kartkę dwoma palcami")]


def z_forteca(c, T):
    return [(0.0, "tło: wiatr w trawie", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "marsz orszaku"), (c["chlopi"] - 0.3, "ruch: kroki", "wpadają chłopi"), (c["chlopi"], "worek", "szarpią worek"),
            (c["puszcza"], "worek", "worek puszcza"), (c["puszcza"] + 0.15, "ruch: poślizg", "obaj zjeżdżają ze zbocza"), (c["dol"], "kurz: puf", "kurz z trawy")]


def z_studia_nie(c, T):
    a, b = c["stemple"]
    return [(0.0, "tło: ulica studia", "tło przez całe ujęcie"), (0.0, "ruch: kroki", "Lucas idzie wzdłuż bram"), (a, "pieczątka", "United Artists: REJECTED"), (a + 0.25, "ruch: kroki", "idzie dalej"),
            (b, "pieczątka", "Universal: REJECTED"), (b + 0.25, "ruch: kroki", "idzie dalej"), (c["kapelusz"], "pieczątka: filc", "trzeci stempel trafia w kapelusz")]


def z_ladd_tak(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie")] + [(q, "papier: strona", f"Ladd przerzuca kartkę {i + 1}") for i, q in enumerate(c["kartki"])] + [
        (c["zamyka"], "papier: gruba karta", "zamyka maszynopis"), (c["patrzy"], "kamera: świst", "szybki najazd na twarze"), (c["tak"], "pieczątka", "YES")]


def z_prawa_zabawki(c, T):
    return [(0.0, "tło: gabinet", "tło przez całe ujęcie")] + [(q, "papier: strona", "umowy jadą do teczki") for q in c["zgarnia"]] + [(c["chwieje"], "kamera: świst", "szybki najazd na SEQUEL RIGHTS"), (c["zmiata"], "papier: spada", "kartka zmieciona ze stołu"),
            (c["wpada"], "kosz: wiklina", "kartka wpada do kosza"), (c["kapelusz"], "kapelusz: filc", "kapelusz nakrywa kosz"), (T - 0.62, "kurtyna", "kurtyna się domyka, naklejka 2")]


def zdarzenia(klucz):
    """[(sekunda od początku ujęcia, kategoria, opis)] — po czasie; sprawdza kategorie i zakres."""
    i = render.KOL.index(klucz)
    T = render.SCENES[i][1] - render.SCENES[i][0]
    lista = sorted(globals()["z_" + klucz](_cz(klucz), T), key=lambda z: z[0])
    for q, kat, opis in lista:
        assert kat in KATEGORIE, f"{klucz}: nieznana kategoria {kat}"
        assert 0.0 <= q < T, f"{klucz}: {opis} w {q:.2f} s poza ujęciem ({T:.2f} s)"
    return lista


def main():
    klucze = [render.KOL[i] for i in render.NARYSOWANE]
    brak = [k for k in klucze if "z_" + k not in globals()]
    uzyte, md = {}, ["# Dźwięk — zdarzenia ujęć", "",
                     "Generuje `output/gwiezdne-wojny/efekty.py` z tych samych chwil, z których gra obraz. Dźwięki będą plikami z paczki "
                     "(decyzja reżysera z 10.12.2026: bez syntezy w kodzie). Źródło paczki wybiera reżyser; do tego czasu film jest bez efektów.", ""]
    for k in klucze:
        if k in brak:
            continue
        i = render.KOL.index(k)
        md += [f"## {i + 1}. {k} ({render.SCENES[i][0]:.1f} s filmu)", "", "| s | dźwięk | co się dzieje |", "|---|---|---|"]
        for q, kat, opis in zdarzenia(k):
            uzyte[kat] = uzyte.get(kat, 0) + 1
            md.append(f"| {q:.2f} | {kat} | {opis} |".replace(".", ",", 1))
        md.append("")
    md += ["## Pliki potrzebne do prologu", "", "| dźwięk | czego szukać | użyć |", "|---|---|---|"] + [f"| {kat} | {KATEGORIE[kat]} | {n} |" for kat, n in sorted(uzyte.items())]
    RAPORT.write_text("\n".join(md) + "\n", encoding="utf-8")
    nieuzyte = set(KATEGORIE) - set(uzyte)
    print(f"ujęć {len(klucze) - len(brak)}, zdarzeń {sum(uzyte.values())}, kategorii {len(uzyte)}; bez listy: {brak or 'brak'}; kategorie bez użycia: {sorted(nieuzyte) or 'brak'}")
    return len(brak)


if __name__ == "__main__":
    sys.exit(main())
