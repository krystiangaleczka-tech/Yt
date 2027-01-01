# Muzyka: kraj, który nie istnieje

Reżyser, 1.01.2027: „musimy zrobić bardzo dobrą muzykę, taką filmową”, „może być muzyka w kodzie, a szczerze musi być”.
Po ocenie z 1.01.2027 (wklejonej przez reżysera) początek i koniec są napisane od nowa na skład kameralny, a środek (1:37–2:58) został bez zmian. **Czeka na zgodę reżysera.**

Muzyka jest skomponowana w kodzie (`output/kraj-1822/muzyka.py`), a grają ją nagrane instrumenty: środek orkiestra w sali (`orkiestra.py`), akt I i epilog skład kameralny z bliska (`kameralna.py`).
Nie ma tu gotowych utworów ani cudzych melodii.

## Jeden motyw, trzy akty

- **Przekręt** (G–C–D–Es–D, moll) jest teraz krokiem kontrabasu od pierwszej sekundy. W środku filmu ten sam motyw gra pełna orkiestra, kiedy MacGregor zakłada kapelusz (1:56), i hymn obrońców (2:44).
- **Rodzina** (C–D–E–D, dur) to ten sam początek, wolno i od serca. Wiolonczela zapowiada ją w 0:20, w 1:43 gra cała orkiestra, na pustym brzegu (2:02) opada w niej jedna nuta.
- W ostatnim ujęciu kontrabas zaczyna motyw przekrętu i **nie dogrywa piątej nuty**. Początek filmu dogrywa go od razu.

| Czas | Kod | Co gra |
|---|---|---|
| 0:00–1:37 | `akt_przekret` | Jeden utwór w c-moll, ok. 106 na minutę: kontrabas, klawesyn z tłumikiem, pizzicato kwartetu, pianino z filcem, miotełki od 0:34. Warstwy dochodzą i odpadają: klaps i cisza (0:05), Londyn na pianinie i wiolonczeli (0:08), akord na £200,000 (0:19), dziura w mapie (0:29), klawesyn króla (0:43), puls znika w dżungli (0:52), kwartet przy operze (1:01), wspinaczka półtonami do drzwi banku (1:16). |
| 1:37 | `odc_rodzina` | Liczy pieniądze; puk, puk; rodzina — ten sam motyw, ale w dur i od serca; złoto znika pod papierem i harmonia go zdradza. |
| 1:52 | `odc_kapelusz` | Tu byś przestał: róg solo, prawie cisza; rękawiczka — serce w kotle; kapelusz na głowie i przekręt w pełnej orkiestrze; statek odbija. |
| 2:02 | `odc_brzeg` | Pusty brzeg: jeden wysoki dźwięk; obój zaczyna temat rodziny w dur i tercja mu opada. |
| 2:11 | `odc_czekaja` | Temat rodziny w moll na wiolonczelach; pozytywka w namiocie; świece gasną i z każdą milknie głos. |
| 2:21 | `odc_prawda` | Żagiel: smyczki chcą wrócić do dur, aż urzędnik składa mapę i wszystko milknie na raz. |
| 2:29 | `odc_ofiary` | Walizki: prawie nic. Nuta pod spodem i cztery dźwięki fortepianu, potem jeden. |
| 2:37 | `odc_flota` | Pięć statków płynie dalej: niskie ostinato i kocioł; okręt staje w poprzek — rogi; zawracają i puls gaśnie. |
| 2:44 | `odc_hymn` | Ocaleni bronią oszusta: motyw przekrętu jako hymn na blachę i organy, pięknie i fałszywie; potem wstyd na wiolonczelach. |
| 2:58–3:54 | `akt_epilog` | Ten sam motyw, 96 na minutę, sucho: staccato w Paryżu, wiolonczela podejrzewa o pół tonu więcej co uderzenie aż do NON (3:14), skradane pizzicato przy lupach (3:16), temat rodziny na wiolonczeli i C-dur, kiedy staje prawdziwa katedra (3:37), reklama w dur na klawesynie, motyw bez ostatniej nuty (3:52). |

Uderzenia są przypięte do chwil zdarzeń w scenach (`zd("polowa", 4.76)` to spadająca flaga), więc po zmianie długości ujęć wystarczy uruchomić `muzyka.py` jeszcze raz.

## Dlaczego tak (ocena z 1.01.2027)

| Uwaga | Przedtem | Teraz |
|---|---|---|
| „poszatkowanie bez motywu przewodniego” | 15 krótkich odcinków poza środkiem filmu | 2 długie utwory |
| „plastikowe, MIDI-owe brzmienie” | zespoły smyczków i blacha w dużej sali | solowe instrumenty z bliska, kilka nagrań każdej nuty na zmianę, mały pokój |
| „trąbki wah-wah, puzonowe zjazdy, gwizdy” | 43 brzmienia w akcie I | 14, bez blachy, fletów, dzwonków i ksylofonu |
| „zbyt gęste pasmo pod lektora” | akt I 19,6 nuty na sekundę, epilog 13,0 | 6,6 i 4,3; w paśmie 1–3 kHz pod głosem o 7–10 dB mniej (w tym korekcja −4 dB) |

Długość: akt I trwa 97 s, czyli trochę więcej niż 90 s z Podręcznika (Dźwięk, zasada 11). O długie akty prosi ta ocena, a bodziec daje zmiana warstw.

## Głośność

Bez lektora wszystko razem ma −16 LUFS. Muzyka i efekty mają stałe wzmocnienie (`muzyka.WZMOCNIENIE`, `film.EFEKTY`), więc zmiana jednego aktu nie rusza pozostałych. Pod lektorem muzyka zejdzie o 8 dB,
a po nagraniu głosu trzeba zmierzyć, czy lektor jest nad tłem (próg: mediana 16 dB).

## Próbki i licencje

Paczki leżą poza repozytorium. Wszystko wolno użyć w filmie, który zarabia, bez podpisu.

| Paczka | Co gra | Licencja | Źródło |
|---|---|---|---|
| Versilian Studios Chamber Orchestra 2 CE (S. Gossner, S. Dalzell) | orkiestra w środku filmu, krótki smyk w Paryżu | CC0 1.0 | github.com/sgossner/VSCO-2-CE (`pobierz_probki.sh`) |
| Karoryfer Meatbass (D. Smolken, L. Zamenhof) | kontrabas | CC0 1.0 | github.com/sfzinstruments/karoryfer.meatbass |
| Karoryfer Swirly Drums | werbel miotełkami | CC0 1.0 | github.com/sfzinstruments/karoryfer.swirly-drums |
| Versilian Community Sample Library | klawesyn Zuckermann, pianino Knight | CC0 1.0 | github.com/sgossner/VCSL |
| University of Iowa, Musical Instrument Samples (L. Fritts) | skrzypce, altówka, wiolonczela solo | „may be downloaded and used for any projects, without restrictions” | theremin.music.uiowa.edu |

Cztery ostatnie pobiera i tnie na nuty `output/kraj-1822/kameralne_przygotuj.py`.

| Skład kameralny | Skąd | Nut w filmie |
|---|---|---|
| kontrabas palcami | Karoryfer Meatbass | 183 |
| altówka solo pizzicato | Iowa | 146 |
| klawesyn z tłumikiem (lutnia) | VCSL (Zuckermann) | 135 |
| pianino z filcem | VCSL (Knight) | 122 |
| klawesyn | VCSL (Zuckermann) | 74 |
| wiolonczela solo pizzicato | Iowa | 59 |
| wiolonczela solo smyczkiem | Iowa | 40 |
| skrzypce solo pizzicato | Iowa | 14 |
| altówka solo smyczkiem | Iowa | 14 |
| skrzypce solo smyczkiem | Iowa | 5 |
| kontrabas smyczkiem | Karoryfer Meatbass | 4 |

| Plik orkiestry | Instrument | Nut w filmie |
|---|---|---|
| `ViolinEnsSusVib.sfz` | skrzypce, długie | 83 |
| `Harp.sfz` | harfa | 74 |
| `FHornSus.sfz` | róg | 61 |
| `CelloEnsSpic.sfz` | wiolonczele spiccato | 56 |
| `CelloEnsSusVib.sfz` | wiolonczele, długie | 40 |
| `ViolaEnsSpic.sfz` | altówki spiccato | 38 |
| `ContrabassSusVB.sfz` | kontrabas, długi | 33 |
| `ViolaEnsSusVib.sfz` | altówki, długie | 29 |
| `Timpani.sfz` | kotły | 27 |
| `OrganQuiet.sfz` | organy | 27 |
| `TromboneSus.sfz` | puzon | 25 |
| `ContrabassSpic.sfz` | kontrabas spiccato | 20 |
| `TromboneStac.sfz` | puzon, krótko | 16 |
| `TrumpetSusVib.sfz` | trąbka | 14 |
| `TubaSus.sfz` | tuba | 12 |
| `ContrabassPizz.sfz` | kontrabas pizzicato | 9 |
| `OrganQuietPedal.sfz` | organy, pedał | 9 |
| `Glockenspiel.sfz` | dzwonki | 8 |
| `TubaStac.sfz` | tuba, krótko | 8 |
| `OboeSusVib.sfz` | obój | 7 |
| `ViolaEnsPizz.sfz` | altówki pizzicato | 7 |
| `SViolinVib.sfz` | skrzypce solo | 7 |
| `CelloEnsPizz.sfz` | wiolonczele pizzicato | 6 |
| `UprightPiano.sfz` | pianino | 6 |
| `ViolinEnsPizz.sfz` | skrzypce pizzicato | 6 |
| `FluteSusVib.sfz` | flet | 5 |
| `ClarinetSus.sfz` | klarnet | 5 |
| `ViolaEnsTrem.sfz` | altówki tremolo | 5 |
| `SViolinSpic.sfz` | skrzypce solo, krótki smyk | 4 |
| `BassoonStac.sfz` | fagot, krótko | 2 |
| `TimpaniRolls.sfz` | kotły, tremolo | 2 |
| `CelloEnsTrem.sfz` | wiolonczele tremolo | 1 |

Perkusja: bęben wielki (`BDrumNewhit`), werbel (`Snare2-HitSN`), talerze (`cymbal-crash1`, `susCymb1-cresc`) i drewienko (`wood_click3`) w środku filmu; w akcie I i w Paryżu werbel miotełkami.
