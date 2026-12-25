"""Napisy EN i PL do filmu o Brasie (.srt na YouTube) — chwile z nagranego lektora, a przed nagraniem z tempa rozpiski.

  python3 -I napisy.py   → publikacja/napisy_en.srt, napisy_pl.srt i rozdzialy.txt (po nagraniu lektora uruchom jeszcze raz)
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/michelin/ujecia"))
import dane  # noqa: E402

PL = {
    "hak_gwiazdy": "Ten kucharz ma trzy gwiazdki, najwyższe wyróżnienie, jakie może dostać restauracja.",
    "hak_prosba": "Ale prosi firmę od opon, żeby je zabrała.",
    "hak_talerze": "Bo każdy z pięciuset dzisiejszych talerzy może być tym, który ocenią jej inspektorzy.",
    "hak_wolny": "Więc go wypuścili.",
    "hak_powrot": "Ale rok później znów jest w przewodniku, z dwiema gwiazdkami, których nie chciał.",
    "hak_zaluzje": "Inni kucharze wychodzili, zamykając restauracje. On chciał po prostu dalej gotować.",
    "hak_pytanie": "Dlaczego więc kucharz nie może odmówić firmie, która sprzedaje opony?",
    "list_bras": "Nazywa się Sébastien Bras, a jego restauracja stoi samotnie na wysokim płaskowyżu we Francji.",
    "h1_droga": "Ale firma, którą o to prosi, miała kiedyś odwrotny kłopot: prawie nie miała komu sprzedawać.",
    "h1_auta": "Dwaj bracia Michelin robili opony, a we Francji było mniej niż trzy tysiące aut.",
    "f_garaz": "A opony, która nie wyjeżdża z garażu, nigdy nie trzeba wymieniać.",
    "f_dokad": "Bracia musieli więc dać ludziom cel podróży, im dalej, tym lepiej.",
    "h1_ksiazki": "Wydrukowali trzydzieści pięć tysięcy przewodników i rozdali je za darmo, po dwanaście na każde auto.",
    "h1_srodek": "W środku było, jak zmienić oponę, kupić benzynę, znaleźć nocleg i zjeść kolację.",
    "f_dom": "Wszystko, czego może potrzebować kierowca, oprócz powodu, żeby zawrócić.",
    "h1_guma": "Bo każdy dodatkowy kilometr ścierał trochę więcej gumy.",
    "f_ta_sama": "Ale to właśnie z tej książki ponad sto lat później nie mógł się wydostać Bras.",
    "f_jak": "Skąd więc darmowa książeczka dla kierowców ma taką władzę nad kucharzem?",
    "h1_warsztat": "Podobno w pewnym warsztacie darmowe przewodniki podpierały stół.",
    "h1_szacunek": "André Michelin uznał więc, że ludzie szanują tylko to, za co płacą.",
    "h2_reklamy": "Ale pierwsze wydania po części opłacali reklamodawcy.",
    "h2_cena": "Kiedy więc trzeba było zapłacić za przewodnik siedem franków, bracia wyrzucili z niego reklamy.",
    "m_jeden": "Został jeden klient, którego trzeba zadowolić: kierowca z książką w ręku.",
    "h2_inspektor": "Bracia wysłali więc ludzi, żeby jedli po kryjomu, a inspektorzy do dziś płacą za każdy posiłek.",
    "m_sedzia": "Z reklamą można się kłócić. Trudniej kłócić się z sędzią, który zapłacił za kolację.",
    "list_wizyty": "Dla kogoś takiego gotował Bras, dwa albo trzy razy w roku, nigdy nie wiedząc kiedy.",
    "h2_gwiazdka": "Werdyktem była mała gwiazdka. W 1926 roku dostało ją czterdzieści sześć restauracji.",
    "m_droga": "Ale z jednej gwiazdki zrobiły się trzy, a mierzyły drogę.",
    "pay_jedna": "Jedna gwiazdka: bardzo dobra kuchnia, warto się zatrzymać.",
    "pay_dwie": "Dwie gwiazdki: znakomita kuchnia, warto zboczyć z drogi.",
    "pay_trzy": "Trzy gwiazdki: wyjątkowa kuchnia, warta osobnej podróży.",
    "m_guma": "Im lepsza kolacja, tym dłuższa droga i tym więcej gumy zostaje na szosie.",
    "p_ktos": "Ale na końcu tej osobnej podróży ktoś musi gotować.",
    "list_ojciec": "Trzecią gwiazdkę Bras odziedziczył po ojcu, razem z presją.",
    "list_salatka": "Słynna sałatka rodziny ma do sześćdziesięciu składników i codziennie jest inna.",
    "list_talerz": "Ale jeden zły talerz, mówił, mógł go kosztować reputację.",
    "str_winni": "Więc w jego sali każdy wyglądał podejrzanie.",
    "str_para": "Czy to ten mężczyzna, który je sam, czy para, która szepcze po każdym kęsie?",
    "list_post": "We wrześniu 2017 roku oficjalnie poprosił więc przewodnik, żeby go pominął.",
    "list_wolny": "Może będę mniej sławny, mówił, ale przynajmniej poczuję się wolny.",
    "list_klienci": "Ale przewodnik odpowiedział, że książka nie jest dla restauratorów. Jest dla klientów.",
    "czek_zima": "Jesień zmieniła się tam w śnieg, a odpowiedzi wciąż nie było.",
    "wol_tak": "Ale po czterech miesiącach przewodnik ustąpił i go pominął.",
    "wol_nikt": "Żaden kucharz z trzema gwiazdkami we Francji nie poprosił dotąd po prostu o wyjście i nie gotował dalej.",
    "wol_rok": "Przez cały rok gotował więc, nie zastanawiając się, kto patrzy.",
    "wol_cykl": "Był tylko jeden problem: przewodnik wychodzi co roku.",
    "pow_dyrektor": "Ale przewodnik dostał nowego dyrektora i po paru miesiącach zmienił zdanie.",
    "pow_dwie": "Bras wrócił więc do przewodnika, z dwiema gwiazdkami, i nikt nie był bardziej zaskoczony niż on.",
    "b_pozwolenie": "Na zgodę na wyjście czekał cztery miesiące. Zgoda trwała rok.",
    "pow_laska": "Na co jeden dyrektor pozwolił, następny mógł po prostu cofnąć.",
    "pow_watpliwosci": "Bras nazwał tę decyzję sprzeczną i powiedział, że zostawiła go z wątpliwościami.",
    "pow_presja": "Odebrał to tak, że restauracja nie ma wyboru i musi żyć pod presją.",
    "pow_alzacja": "Tego samego dnia rodzina w Alzacji straciła trzecią gwiazdkę po pięćdziesięciu jeden latach.",
    "z_komu": "Ale nie było się z kim spierać, bo inspektora prawie nikt nigdy nie spotyka.",
    "str_sasiedzi": "Były inspektor mówi, że nawet sąsiedzi nie wiedzieli, czym się zajmuje.",
    "str_wizytowka": "Niektórzy zostawiali kiedyś wizytówkę, żeby pokazać, że nie są duchami.",
    "str_duchy": "Ale tego zwyczaju już nie ma, więc teraz duchy nie zostawiają nawet wizytówki.",
    "z_kto_placi": "Skoro kucharz nie ma nic do powiedzenia, to kto płacił za te wszystkie kolacje?",
    "kasa_rachunek": "Przez lata płaciła firma, a duchy potrafią nabić niezły rachunek.",
    "kasa_strata": "W 2011 roku przewodnik tracił ponad piętnaście milionów euro rocznie.",
    "kasa_relikt": "Konsultanci ostrzegali firmę, że przewodnik może skończyć jako relikt.",
    "kasa_zostaje": "Najłatwiej byłoby go zamknąć. Ale firma dalej drukowała.",
    "kasa_po_co": "To był marketing marki. Po latach Michelin znalazł kogoś innego, kto zapłaci rachunek.",
    "mia_placa": "Dziś za sprowadzenie przewodnika do miasta często płacą rady turystyki.",
    "t_trzynascie": "Wszystkie trzynaście przewodników, które ruszyły w Ameryce Północnej od 2019 roku, miało taką umowę.",
    "t_teksas": "Za ten w Teksasie pięć miast zapłaciło po dwieście siedemdziesiąt tysięcy dolarów.",
    "t_kupuja": "To nie kupuje gwiazdek. Kupuje inspektorów i nadzieję, że przyjadą turyści.",
    "t_1900": "To znowu rok 1900: ktoś płaci, żeby ludzie wstali i gdzieś pojechali.",
    "mia_uslugi": "Ale przewodnik mówi, że to wciąż usługa dla odbiorcy, a nie dla branży.",
    "t_towar": "Kucharz nigdy więc nie był klientem. Jest towarem przypiętym do mapy.",
    "mia_glos": "A ktokolwiek płaci rachunek, towar nie ma głosu.",
    "pay_nalezy": "Dyrektor przewodnika mówi, że kucharz nie może oddać gwiazdek, bo do niego nie należą.",
    "pay_sprzedawca": "Kto jak kto, ale on to wie: zaczynał w tej firmie od sprzedaży opon.",
    "kl_licznik": "Bras miał trzy gwiazdki, poprosił o zero, dostał dwie, a dziś ma już tylko jedną.",
    "kl_gotuje": "Ale wciąż tam jest i gotuje dla każdego, kto wejdzie.",
    "kl_spokoj": "Mówi, że nie martwi się już gwiazdkami ani strategiami przewodnika.",
    "mia_gora": "Ale z przewodnika nie może się wypisać, tak jak góra nie może wypisać się z mapy.",
    "pay_plateau": "A na samotny płaskowyż na południu Francji nikt nie trafia przypadkiem.",
    "pay_linijki": "Spójrzmy więc jeszcze raz, co mówią te trzy gwiazdki: zatrzymaj się, zbocz z drogi, jedź specjalnie.",
    "pay_wskazowki": "To nie ocena dla kucharza. To wskazówki dojazdu.",
    "pay_swiatla": "W każdej scenie tego filmu stała na widoku opona.",
    "pay_reklama": "Gwiazdka to najlepsza reklama opon, jaką zrobiono, i ani razu nie wspomina o oponie.",
}
# rozdziały do opisu: tytuł to obietnica, nie data (Podręcznik → Retencja); kluczem jest pierwsze ujęcie części
ROZDZIALY = [("hak_gwiazdy", "He Asked Them to Take His Stars Back"), ("list_bras", "The Company With Hardly Anyone to Sell To"),
             ("h1_warsztat", "A Judge Who Pays for Dinner"), ("p_ktos", "A Dining Room Full of Suspects"),
             ("pow_dyrektor", "The Permission Lasted One Year"), ("kasa_rachunek", "Who Pays for All Those Dinners?"),
             ("pay_nalezy", "Whose Stars Are They?"), ("pay_plateau", "It Was in Every Scene")]
DLUGO = 84  # znaków w jednym napisie (dwa wiersze po 42)


def czas(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def wiersze(t):
    """Najwyżej dwa równe wiersze."""
    if len(t) <= 42:
        return t
    s = t.split()
    i = min(range(1, len(s)), key=lambda k: abs(len(" ".join(s[:k])) - len(" ".join(s[k:]))) - (4 if s[k - 1][-1] in ",.:;" else 0))
    return " ".join(s[:i]) + "\n" + " ".join(s[i:])


def czesci(t):
    """Długa kwestia dzieli się na zdania albo przy przecinku najbliżej środka."""
    zd = re.split(r"(?<=[.?!]) ", t)
    if len(zd) > 1:
        return [c for z in zd for c in czesci(z)]
    if len(t) <= DLUGO:
        return [t]
    m = min((x.end() for x in re.finditer(r"[,:] |\s(?=and |because |żeby |że |i |a )", t)), key=lambda e: abs(e - len(t) / 2), default=None)
    m = m or t.index(" ", len(t) // 2) + 1
    return [t[:m].strip(), t[m:].strip()]


def srt(teksty):
    out, n, t0, konce = [], 0, 0.0, []
    for u in dane.ujecia():
        if u[2] in teksty:
            s, d = dane.okno_kwestii(u[7], u[2] in dane.HAK)
            cz = czesci(teksty[u[2]])
            razem, a = sum(map(len, cz)), t0 + max(s, -t0)
            for c in cz:
                b = a + d * len(c) / razem
                konce.append([a, b + 0.25, wiersze(c)])
                a = b
        t0 += u[5]
    for i, (a, b, c) in enumerate(konce):
        b = min(b, konce[i + 1][0] - 0.04) if i + 1 < len(konce) else b
        n += 1
        out.append(f"{n}\n{czas(a)} --> {czas(b)}\n{c}\n")
    return "\n".join(out)


if __name__ == "__main__":
    en = {u[2]: dane.kwestia(u[7]) for u in dane.ujecia() if dane.kwestia(u[7])}
    if set(en) != set(PL):
        raise SystemExit(f"tłumaczenie nie pasuje do rozpiski: {set(en) ^ set(PL)}")
    (HERE / "publikacja").mkdir(exist_ok=True)
    for j, t in (("en", en), ("pl", PL)):
        (HERE / f"publikacja/napisy_{j}.srt").write_text(srt(t), encoding="utf-8")
    t, starty = 0.0, {}
    for u in dane.ujecia():
        starty[u[2]] = t
        t += u[5]
    roz = "".join(f"{int(starty[k] // 60)}:{int(starty[k] % 60):02d} {tyt}\n" for k, tyt in ROZDZIALY)
    (HERE / "publikacja/rozdzialy.txt").write_text(roz, encoding="utf-8")
    print(roz, end="")
    nagr = sum(bool(dane.nagranie(u[7])) for u in dane.ujecia())
    print(f"napisy: {len(en)} kwestii, chwile " + ("z nagrań" if nagr == len(en) else f"z tempa rozpiski ({nagr} nagranych) — po nagraniu lektora uruchom jeszcze raz"))
