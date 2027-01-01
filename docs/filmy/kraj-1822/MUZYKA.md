# Muzyka: kraj, który nie istnieje

Reżyser, 1.01.2027: „musimy zrobić bardzo dobrą muzykę, taką filmową”, „może być muzyka w kodzie, a szczerze musi być”. **Czeka na zgodę reżysera.**

Muzyka jest skomponowana w kodzie (`output/kraj-1822/muzyka.py`), a grają ją nagrane instrumenty prawdziwej orkiestry (`orkiestra.py`).
Nie ma tu gotowych utworów ani cudzych melodii.

## Dwa tematy z tych samych nut

- **Przekręt** (G–C–D–Es–D, moll) zmienia przebrania razem z oszustwem: skradanka na fagocie i pizzicato, cyrk, marsz banku, hymn obrońców, walc paryski, dżingiel z reklamy.
- **Rodzina** (C–D–E–D, dur) to ten sam początek, wolno i od serca: ta sama melodia dla jednych jest kłamstwem, a dla drugich nadzieją. Na pustym brzegu (2:02) opada w niej jedna nuta i od tej chwili temat jest w moll.
- W ostatnim ujęciu fagot zaczyna motyw przekrętu i **nie dogrywa piątej nuty**. Początek filmu dogrywa go od razu.

## Odcinki

| Czas | Kod | Co gra |
|---|---|---|
| 0:00 | `odc_idea` | Hak: przekręt od pierwszej sekundy; pałac odpada — tuba; komar; klaps i cisza; komar siada. |
| 0:07 | `odc_budzisz` | Sen otwiera się jak książka: lśnienie, zawis, spadek, ląduje w kałuży; deszcz nad Londynem, samotny klarnet z motywem. |
| 0:16 | `odc_stawka` | Licznik: tykanie, sześć worków w górę skali, £200,000 pełną blachą; potem temat rodziny w zapowiedzi i mgła. |
| 0:27 | `odc_pytanie` | Skradanka do FOR SALE; mapa pęka — tryton i cisza nad dziurą; komar prowadzi do statku; złapany na krawędzi. |
| 0:34 | `odc_glupcy` | Cyrk dla głupców; puste kieszenie na tłumiku; dla ostrożnych — skradanka pod drzwiami banku i lawina kartek. |
| 0:42 | `odc_krol` | Wybrzeże Moskitów: habanera na marimbie; pieczęć jak gong; królewski zadzior blachy; przerwana w pół nuty. |
| 0:52 | `odc_dzungla` | Tabliczka w bagnie, tuba tonie razem z nim; rój na tremolo; ukąszenia; komar na nosie. |
| 0:56 | `odc_bieg` | Bieg przez kłamstwo: przewodnik, plan, opera, flaga, prasa, ambasada, kolejka, schody. Tonacja rośnie z ceną: c, Es, d, F, e, f. |
| 1:21 | `odc_bank` | Powaga banku: marsz w B z motywem przekrętu w dur; młotek; licznik; sześć procent; obligacja i fagot, który wie. |
| 1:29 | `odc_polowa` | Nowe kraje: każda flaga ma własną fanfarę, coraz wyżej; flaga Poyais — werble, trzask, taśma i puzon, który opada razem z nią. |
| 1:37 | `odc_rodzina` | Liczy pieniądze; puk, puk; rodzina — ten sam motyw, ale w dur i od serca; złoto znika pod papierem i harmonia go zdradza. |
| 1:52 | `odc_kapelusz` | Tu byś przestał: róg solo, prawie cisza; rękawiczka — serce w kotle; kapelusz na głowie i przekręt w pełnej orkiestrze; statek odbija. |
| 2:02 | `odc_brzeg` | Pusty brzeg: jeden wysoki dźwięk; obój zaczyna temat rodziny w dur i tercja mu opada. |
| 2:11 | `odc_czekaja` | Temat rodziny w moll na wiolonczelach; pozytywka w namiocie; świece gasną i z każdą milknie głos. |
| 2:21 | `odc_prawda` | Żagiel: smyczki chcą wrócić do dur, aż urzędnik składa mapę i wszystko milknie na raz. |
| 2:29 | `odc_ofiary` | Walizki: prawie nic. Nuta pod spodem i cztery dźwięki fortepianu, potem jeden. |
| 2:37 | `odc_flota` | Pięć statków płynie dalej: niskie ostinato i kocioł; okręt staje w poprzek — rogi; zawracają i puls gaśnie. |
| 2:44 | `odc_hymn` | Ocaleni bronią oszusta: motyw przekrętu jako hymn na blachę i organy, pięknie i fałszywie; potem wstyd na wiolonczelach. |
| 2:59 | `odc_walc` | Paryż: ten sam przekręt w 3/4; kolejka zastyga i muzyka razem z nią; paszporty; globus zwalnia; podejrzenia rosną do NON. |
| 3:16 | `odc_odpowiedz` | Ostrożni ludzie: tykanie, trzy ptaszki coraz pewniejsze, rząd palców po skali — i puste krzesło bez ostatniej nuty. |
| 3:29 | `odc_pogrzeb` | Wyrok lekki jak pizzicato; Wenezuela — fanfara z motywu w dur; organy; papierowa katedra pada, a prawdziwa stoi w C-dur. |
| 3:40 | `odc_kanapa` | Własna kanapa: ciepły akord; reklama gra habanerę z Wybrzeża Moskitów na dzwonkach; przy KUP wraca fagot. |
| 3:49 | `odc_klamra` | Kciuk nad przyciskiem: motyw na dzwonkach, pałac odpada, dziura; fagot zaczyna jeszcze raz i nie dogrywa ostatniej nuty. |

Uderzenia są przypięte do chwil zdarzeń w scenach (`zd("bank", 3.20)` to młotek), więc po zmianie długości ujęć wystarczy uruchomić `muzyka.py` jeszcze raz.

## Głośność

Bez lektora: całość −19 LUFS, efekty −25 LUFS, razem −16 LUFS. Najciszej „ofiary”, najgłośniej „kapelusz”. Pod lektorem muzyka zejdzie o 8 dB (`muzyka.py --lektor`), a po nagraniu głosu trzeba zmierzyć
`docos/lektor_nad_muzyka.py` (próg: mediana 16 dB).

Efekty są robocze. Niskie buczenia, które wcześniej udawały muzykę, są z nich zdjęte.

## Próbki i licencja

Versilian Studios Chamber Orchestra 2: Community Edition (VSCO 2 CE). Autorzy nagrań: Sam Gossner i Simon Dalzell (Versilian Studios). Źródło: github.com/sgossner/VSCO-2-CE, gałąź SFZ.
Licencja **CC0 1.0** (domena publiczna): wolno używać w filmie z zarabianiem, bez podawania autora. Paczka (3 GB) leży poza repozytorium, pobiera ją `output/kraj-1822/pobierz_probki.sh`.

| Plik w paczce | Instrument | Nut w filmie |
|---|---|---|
| `ViolaEnsPizz.sfz` | altówki pizzicato | 309 |
| `Harp.sfz` | harfa | 293 |
| `ViolinEnsPizz.sfz` | skrzypce pizzicato | 251 |
| `BassoonStac.sfz` | fagot, krótko | 127 |
| `ContrabassPizz.sfz` | kontrabas pizzicato | 123 |
| `FHornSus.sfz` | róg | 121 |
| `ViolinEnsSpic.sfz` | skrzypce spiccato | 106 |
| `CelloEnsSpic.sfz` | wiolonczele spiccato | 103 |
| `ViolaEnsSpic.sfz` | altówki spiccato | 102 |
| `FluteStac.sfz` | flet, krótko | 95 |
| `ViolinEnsSusVib.sfz` | skrzypce II, długie | 77 |
| `TrumpetStac.sfz` | trąbka, krótko | 71 |
| `ClarinetStac.sfz` | klarnet, krótko | 64 |
| `ViolinEnsSusVib.sfz` | skrzypce I, długie | 64 |
| `Glockenspiel.sfz` | dzwonki | 63 |
| `CelloEnsSusVib.sfz` | wiolonczele, długie | 60 |
| `ContrabassSusVB.sfz` | kontrabas, długi | 58 |
| `TromboneSus.sfz` | puzon | 57 |
| `Timpani.sfz` | kotły | 56 |
| `TromboneStac.sfz` | puzon, krótko | 56 |
| `TrumpetSusVib.sfz` | trąbka | 55 |
| `FHornStac.sfz` | róg, krótko | 54 |
| `Marimba.sfz` | marimba | 54 |
| `ViolaEnsSusVib.sfz` | altówki, długie | 48 |
| `CelloEnsPizz.sfz` | wiolonczele pizzicato | 47 |
| `OrganQuiet.sfz` | organy | 47 |
| `Xylophone.sfz` | ksylofon | 46 |
| `ClarinetSus.sfz` | klarnet | 39 |
| `ContrabassSpic.sfz` | kontrabas spiccato | 37 |
| `FluteSusVib.sfz` | flet | 35 |
| `TubaSus.sfz` | tuba | 34 |
| `TubaStac.sfz` | tuba, krótko | 32 |
| `ViolinEnsTrem.sfz` | skrzypce tremolo | 27 |
| `OboeSusVib.sfz` | obój | 19 |
| `BassoonVib.sfz` | fagot | 17 |
| `PiccoloStac.sfz` | pikolo | 17 |
| `TrumpetHarmonMuteSus.sfz` | trąbka z tłumikiem | 16 |
| `ViolaEnsTrem.sfz` | altówki tremolo | 14 |
| `OrganQuietPedal.sfz` | organy, pedał | 14 |
| `CelloEnsTrem.sfz` | wiolonczele tremolo | 7 |
| `TimpaniRolls.sfz` | kotły, tremolo | 7 |
| `UprightPiano.sfz` | pianino | 7 |
| `SViolinVib.sfz` | skrzypce solo | 7 |
| `TubularBells.sfz` | dzwony rurowe | 4 |
| `ContrabassTrem.sfz` | kontrabas tremolo | 2 |

Perkusja: bęben wielki (`BDrumNewhit`); werbel (`Snare2-HitSN`); talerze (`cymbal-crash1`, `susCymb1-cresc`); gong (`gongHit_mf`); triangel (`Triangle3-Hit`); klawesy (`Claves1_Hit`); tamburyn (`Tamb1-Hit`); kowadło (`Anvil_Hit1`); conga (`Conga-HitN`); cabasa, bicz (`slapstick1`), drewienko (`wood_click3`).
