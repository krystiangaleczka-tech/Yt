# Spis licencji dźwięku — „The Repairman Who Saved Nintendo”

Zgodnie z Podręcznikiem pracowni (`docs/podrecznik/08_DZWIEK.md`) surowe paczki dźwiękowe i banki instrumentów leżą lokalnie poza repozytorium (`pilot/assets/dzwiek_paczka/`), a do repozytorium trafia poniższy spis źródeł i licencji dopuszczonych do komercyjnej publikacji na YouTube.

## 1. Bank instrumentów (muzyka i wybrane efekty środowiskowe)

| Plik / paczka | Kategoria | Autor | Źródło | Licencja |
|---|---|---|---|---|
| `sf2/FluidR3_GM.sf2` | Bank instrumentów General MIDI (fortepian, czelesta, dzwonki, marimba, koto, smyczki, pizzicato, gitara, instrumenty dęte, perkusja, fale oceanu, ptaki, dzwonek telefonu, gwar/oklaski) | Frank Wen (pakiet Debian `fluid-soundfont-gm` 3.1-6) | `https://deb.debian.org/debian/pool/main/f/fluid-soundfont/fluid-soundfont-gm_3.1-6_all.deb` | **MIT** (`sf2/FluidR3_GM.LICENSE.txt`) |

Render muzyki: oryginalne kompozycje zapisane w `output/nintendo/dzwiek_baza.py` (motyw Yokoia, motyw planu prezesa, 18 bloków z `dane.MUZYKA`), odgrywane silnikiem **FluidSynth** (LGPL-2.1; wygenerowane audio nie podlega ograniczeniom licencyjnym kodu narzędzia).

## 2. Paczki efektów dźwiękowych (foley, mechanika, interfejs, retro)

Wszystkie 394 pliki pochodzą z paczek **Kenney.nl** wydanych w domenie publicznej na licencji **CC0 1.0 Universal** (dozwolone użycie komercyjne na YouTube, modyfikacja i miks bez wymogu atrybucji).

| Paczka (`pilot/assets/dzwiek_paczka/cc0/`) | Liczba plików | Zastosowanie w filmie | Autor | Źródło | Licencja |
|---|---|---|---|---|---|
| `kenney-impact-sounds-for-godot` | 130 | Kroki (dywan, beton, śnieg, drewno, trawa), uderzenia drewna/metalu/szkła/talerzy, stemple, pęknięcie biurka, uderzenia zwiastuna, warstwy składanego ramienia Ultra Hand | Kenney (Kenney.nl) | `https://github.com/Boyquotes/kenney-impact-sounds-for-godot` (oryg. `https://kenney.nl/assets/impact-sounds`) | **CC0 1.0 Universal** |
| `kenney-rpg-audio-for-godot` | 51 | Drzwi (otwieranie, domykanie, skrzypienie), zatrzaski metalowe, księgi i kartki (otwieranie, kartkowanie, zamykanie), monety/żetony, garnek ryżu, cięcie/skrobanie, kroki | Kenney (Kenney.nl) | `https://github.com/Boyquotes/kenney-rpg-audio-for-godot` (oryg. `https://kenney.nl/assets/rpg-audio`) | **CC0 1.0 Universal** |
| `kenney-interface-sounds` | 100 | Przełączniki, kliknięcia kalkulatora i przycisków, tyknięcia liczników, drapanie kredy, dźwięki potwierdzeń i błędów, zjazd tabliczek, przewijanie | Kenney (Kenney.nl) | `https://github.com/Calinou/kenney-interface-sounds` (oryg. `https://kenney.nl/assets/interface-sounds`) | **CC0 1.0 Universal** |
| `kenney-ui-audio` | 51 | Zestaw 38 mechanicznych przełączników i klików do mechanizmu nożycowego składanego ramienia Ultra Hand, włączników lamp, dźwigni i przycisków | Kenney (Kenney.nl) | `https://github.com/Calinou/kenney-ui-audio` (oryg. `https://kenney.nl/assets/ui-audio`) | **CC0 1.0 Universal** |
| `kenney-digital-audio-for-godot` | 62 | Strzelnice laserowe 1973, dźwięki Game & Watch, skok w Donkey Kong, pobudka automatów, zasilanie Game Boya, wyczerpanie baterii rywala, szum Virtual Boya | Kenney (Kenney.nl) | `https://github.com/Boyquotes/kenney-digital-audio-for-godot` (oryg. `https://kenney.nl/assets/digital-audio`) | **CC0 1.0 Universal** |

## 3. Lektor

- `output/nintendo/lektor_en/*.wav` — klon głosu autora nagrany lokalnie (Chatterbox Multilingual, MIT, z niesłyszalnym znakiem wodnym Perth); pliki `.wav` pozostają poza repozytorium.
