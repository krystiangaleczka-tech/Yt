# Spis licencji dźwięku: „Star Wars Was Never Planned”

Surowe pliki leżą lokalnie poza repozytorium (`pilot/assets/dzwiek_paczka/`). To ta sama paczka co w filmie o Nintendo; nic nowego nie zostało pobrane.
Wszystko wolno użyć w filmie na YouTube z zarabianiem.

| Co | Do czego | Autor | Źródło | Licencja |
|---|---|---|---|---|
| `sf2/FluidR3_GM.sf2` | instrumenty muzyki (`dzwiek_baza.py`) i odgłosy z banku: fale (wiatr, tło pokoi), oklaski (deszcz, szum telewizora), ptaki, wentylator, dzwonki, metronom, kastaniety, szkło (`paczka.py`) | Frank Wen | pakiet Debian `fluid-soundfont-gm` 3.1-6 | **MIT** (`sf2/FluidR3_GM.LICENSE.txt`) |
| `kenney-impact-sounds` | kroki, pieczątki, uderzenia drewna, metalu, szkła i porcelany | Kenney.nl | https://kenney.nl/assets/impact-sounds | **CC0 1.0** |
| `kenney-rpg-audio` | papier, okładki, drzwi, tkaniny, zatrzaski, monety, skrzypnięcia | Kenney.nl | https://kenney.nl/assets/rpg-audio | **CC0 1.0** |
| `kenney-interface-sounds` | cyknięcia, krople, skrobanie | Kenney.nl | https://kenney.nl/assets/interface-sounds | **CC0 1.0** |
| `kenney-digital-audio` | trzask przy zderzeniu mieczy (`miecze.py`) | Kenney.nl | https://kenney.nl/assets/digital-audio | **CC0 1.0** |
| `kenney-ui-audio` | przełączniki, klawisze maszyny do pisania | Kenney.nl | https://kenney.nl/assets/ui-audio | **CC0 1.0** |

- **Muzyka** jest oryginalna: kompozycje zapisane nutami w `output/gwiezdne-wojny/dzwiek_baza.py`, zagrane przez FluidSynth. Nie ma w niej cytatu ani naśladowania
  muzyki z „Gwiezdnych wojen”; fanfara nawiązuje do sobotnich seriali z lat 30.
- **Miecze** w otwarciu i w finałowym pojedynku są własne: nuty z banku FluidR3, `zap` z paczki Kenney i uderzenia metalu. Nie ma w nich próbek ani odtworzenia efektu z filmu.
- **Głosy ludzi** (śmiech ekipy, wdech tłumu, gwar kolejki, zabawa w samolot): model mowy Chatterbox Turbo (MIT) na syntetycznych głosach Kokoro-82M (Apache-2.0),
  bez głosu reżysera. Gwar i śmiech to próbki z „Bonnie and Clyde” i „Syna słońca”, bez zdań o Bonnie i Clydzie.
- **Lektor**: klon głosu autora (Chatterbox Multilingual, MIT), nagrania zostają poza repozytorium.
- Kod nie liczy żadnego dźwięku, tylko wyzwala pliki, składa warstwy i ustawia głośność (reżyser 10.12.2026).
