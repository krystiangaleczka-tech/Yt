# Workflow: trzy AI, jeden papierowy teatr

Film w stylu [„Opus 5.6 or GPT-6.3 Astra? I Tested Both So You Don't Have To”](https://youtu.be/0YfjxgmfTKA) (Stefan 3D AI, 18:20),
z trójką **Claude Opus 5.6, GPT-6.3 Astra i Gemini 4 Neon**. Dane i ceny sprawdzone 22.12.2026.

## 1. Pomysł w jednym akapicie

Trzy modele dostają te same krótkie polecenia i budują gry oraz animację w stylu papierowego teatru. Grasz w ciemno: na ekranie są
A, B i C, a nazwy odkrywasz po ocenie. W finale cała trójka robi **jedną grę razem**, a zwycięzca rund robi tę samą grę sam, w tym
samym łącznym czasie. Pytanie filmu: **czy trzy AI razem pobiją jedno najlepsze?**

Dlaczego nie zwykłe „kto wygra”: Opus 5.6 wyszedł 21.12, a dobę później wyszukiwarka YouTube pokazuje co najmniej 11 filmów
z całą tą trójką w tytule. Prawie wszystkie wyświetlenia zebrało kilka z nich.

| Film | Wyświetlenia | Wiek |
|---|---|---|
| Peter Yang: I Tested Opus 5.6 (Full Breakdown vs Astra-6.3 & Gemini 4 Neon) | 152 590 | 17 h |
| Coding Crash Courses: …Who Actually Wins? | 10 024 | 16 h |
| Dots and Arrows: …Who Wins? | 1 042 | 5 h |
| DecodedDaily: …Worth Switching? | 2 | 3 h |
| **Turing Games: I Forced 5 AIs to Work Together…(it was bad)** | **3 839 177** | 7 mies. |
| Turing Games: I Forced 100 AIs to Work Together…(it was crazy) | 390 414 | 6 mies. |
| tef: 3 AIs WORK TOGETHER to make a “Friendslop” Game | 54 334 | 4 mies. |

O to samo prosi komentarz pod filmem wzorcowym („make those two work together”), a jego autor kończy wnioskiem, że najlepszy byłby Opus
od logiki z Astrą od obrazu, ale tego nie sprawdza. Ty sprawdzasz.

## 2. Co bierzemy ze wzoru, a co robimy lepiej

| We wzorze | U nas |
|---|---|
| 15 s najmocniejszych urywków na start | tak samo, ale pierwsze zdanie to idea filmu (zasada pracowni) |
| krótkie polecenie i obrazek wzorcowy | tak samo; polecenie w całości na ekranie i w opisie (prośba z komentarzy) |
| prawdziwa pierwsza reakcja przy graniu | tak samo: **pierwsze uruchomienie zawsze nagrywasz** |
| nie zawsze widać, który to model (skarga w komentarzach) | podpis stale w rogu: litera przed odkryciem, nazwa po |
| urwane fragmenty (skarga w komentarzach) | najlepszy moment każdej gry leci 10–15 s bez cięcia |
| ocena „na oko”, autor wie, czyja to gra | ocena w ciemno i karta punktów |
| brak kosztu (pytanie w komentarzach) | czas i koszt każdej próby na planszy |
| 9 testów, luźna kolejność | 3 rundy i finał, każda odpowiada na inne pytanie |

## 3. Przygotowanie

**Dostęp i ustawienia**

| Model | Gdzie | Jak włączyć | Cena API za 1 mln tokenów: wejście / z pamięci / wyjście |
|---|---|---|---|
| Claude Opus 5.6 | Claude Code 2.1.354 lub nowszy | `claude --model claude-opus-5-6`, potem `/effort high` | $4 / $0,20 / $20 |
| GPT-6.3 Astra | Codex | `codex -m gpt-6.3-astra`, potem `/model` i poziom high | $8 / $0,40 / $40 |
| Gemini 4 Neon | Antigravity, płatny plan AI Pro lub Ultra | na liście modeli **Gemini Neon**, poziom High | $3 / $0,15 / $15 |

- **Ten sam poziom u wszystkich: high.** Domyślne są różne (Opus medium, Neon high), więc ustaw je ręcznie. Jeśli Twój plan nie daje Astrze
  high (aplikacja ChatGPT na planie Plus ma tylko Light i Medium), daj wszystkim medium i powiedz to w filmie.
- **W Antigravity nie wybieraj „Orchestrator”**: tam część pracy robi inny, tańszy model i test przestaje być testem Neona.
- W Codexie nie włączaj Persistent ani Ultra. Bez dodatkowych wtyczek i generatorów 3D u kogokolwiek.
- Do rundy 3 zainstaluj Blendera; ta sama wersja dla wszystkich.

**Foldery**

```
test/
  wzor.png            obrazek wzorcowy, ten sam dla wszystkich
  zakryj.py           z tego katalogu; miesza nazwy na A, B i C
  r1/opus  r1/astra  r1/neon
  r2/…  r3/…
  final/razem  final/solo
```

`wzor.png` to kadr z Twojego papierowego teatru (scena, kurtyna, lalka na nitkach). Dzięki niemu film wygląda jak Twój kanał, a nie jak
kolejne porównanie.

**Zasady równej walki** (jedna plansza w filmie): to samo polecenie, nowa rozmowa, 60 minut na próbę, potem **jedna** poprawka. Co nie
działa po poprawce, zostaje w filmie takie, jakie jest.

## 4. Polecenia do wklejenia

Wklejaj bez zmian do każdego modelu, z `wzor.png`.

**Runda 1. Lalka na scenie** (kto rozumie styl i sterowanie)

```text
Build a small browser game that looks like the attached picture: a paper theatre with a red curtain, layered painted
backdrops and a knight puppet hanging on two threads.

I control the knight with the arrow keys and Space. He walks, jumps and swings on his threads like a real puppet.
One run has three short scenes: a village, a forest and a dragon's cave. Scenery changes in front of the player, the way
real stage sets slide in and drop down. The run ends with the dragon and a curtain call.

Make everything in code with Three.js, with no downloaded models, images or sounds. It must run from this folder with
`python3 -m http.server`. Play it yourself and fix what is broken before you finish. Don't put your model name anywhere.
```

**Runda 2. Oblężenie** (kto umie fizykę)

```text
Build a browser game that looks like the attached picture: a siege inside a cardboard diorama. I aim a catapult with the
mouse and knock down a castle made of at least 150 separate cardboard pieces.

Pieces fall, hit each other and stay where they land. The castle collapses differently depending on where I hit it.
After each shot, show the best moment again in slow motion. R rebuilds the castle.

Make everything in code with Three.js; a physics library is fine. No downloaded models, images or sounds. It must run from
this folder with `python3 -m http.server`. Play it yourself and fix what is broken before you finish. Don't put your model
name anywhere.
```

**Runda 3. Smok z kartki** (kto umie animację w Blenderze)

```text
Write one Python script for Blender that makes a 10-second animation in the style of the attached picture. A flat sheet of
red paper folds itself into a dragon. The dragon stands up, opens its wings and breathes a ribbon of orange paper.

The dragon is one connected mesh with an armature. No floating parts, and nothing passes through anything else. Cardboard
stage, warm footlights, one slow camera move.

Run the script without the Blender window, look at rendered frames and fix what is wrong. Leave dragon.blend and dragon.mp4
(1920x1080, 24 fps) in this folder. Don't put your model name anywhere.
```

**Poprawka** (jedna na próbę, w tej samej rozmowie)

```text
I tried it. The worst problem is: [one sentence]. Fix that and check that everything else still works.
```

**Finał.** Zapisz jako `BRIEF.md` w `final/razem` i `final/solo`:

```text
The Dragon's Last Show: a browser game in a paper theatre, in the style of wzor.png. A knight puppet on threads defends a
cardboard castle from a paper dragon. The dragon breaks the castle piece by piece, with real physics. The knight climbs
the ruins, jumps between falling pieces and can load a catapult. Three phases, scenery changing in front of the player,
a win, a loss and a curtain call. Three.js, everything made in code, runs with `python3 -m http.server`.
```

Role rozdają wyniki rund, nie przeczucie: najwięcej punktów za działanie bierze **logikę**, najwięcej za wygląd bierze **obraz**, trzeci
**szuka błędów i ustawia trudność**. Pracują po kolei w jednym folderze, po 30 minut:

```text
You are developer [1/2/3] of three on this game. Read BRIEF.md and HANDOFF.md if it exists. Your job is only this:
[game logic and physics / visuals, light and scenery / finding bugs, difficulty and feel]. Don't redo the others' work.
Before you finish, play the game, then write HANDOFF.md: what works, what is unfinished, what must not be broken.
```

Zwycięzca rund robi `final/solo` sam, z tym samym `BRIEF.md` i **90 minutami**, czyli tyle, ile trójka ma razem. Bez tego porównanie byłoby
nieuczciwe. Zanim nagrasz finał, zrób krótką próbę przekazania pracy na czymś małym.

## 5. Nagranie

1. Odpal trzy modele naraz i nagraj ekran z trzema oknami (przyda się jako przyspieszony film z zegarem).
2. Gdy skończą, zapisz czas i tokeny, ale **nie otwieraj gier**.
3. `python3 zakryj.py r1` kopiuje je do `r1/ocena/A`, `B` i `C`. Klucz leży w `r1/klucz.json`; otwierasz go na nagraniu, po ocenie.
4. Włącz OBS: 1920×1080, 60 kl./s, mikrofon i dźwięk gry na **osobnych ścieżkach**, kamerka jako osobne źródło.
5. Pierwsze uruchomienie A, B i C z nagrywaniem, po 3–5 minut. Mów, co widzisz i co próbujesz zrobić.
6. Wypełnij kartę na głos, otwórz klucz, nagraj reakcję.
7. Wpisz poprawkę, po niej nagraj drugie granie, już z nazwami.
8. Nazwy plików: `r1_A_gra1.mp4`, `r1_opus_gra2.mp4`. Bez tego montaż się rozsypie.

**Karta punktów** (na próbę najwyżej 11)

| Co | Punkty |
|---|---|
| Uruchamia się bez błędu | 0 / 1 |
| Jest wszystko z polecenia | 0 / 1 |
| Sterowanie robi to, co mówi polecenie (runda 3: smok to jedna siatka z kośćmi) | 0 / 1 |
| Brak widocznego błędu przez 3 minuty (runda 3: nic przez nic nie przechodzi) | 0 / 1 |
| Da się dojść do końca (runda 3: pełne 10 s) | 0 / 1 |
| Wygląd, miejsca od najlepszego | 3 / 2 / 1 |
| Frajda z grania (runda 3: ruch) | 3 / 2 / 1 |

Obok, bez punktów: czas i koszt. Koszt = wejście, pamięć i wyjście razy ceny z tabeli wyżej. Przykład na zmyślonych liczbach
(200 tys. nowego wejścia, 3 mln z pamięci, 80 tys. wyjścia): Opus $3,00, Astra $6,00, Neon $2,25, bez dopłat za zapis do pamięci. Przy abonamencie podpisz „tyle
kosztowałoby przez API”.

## 6. Układ filmu, około 10 minut

| Czas | Co | Po co widz zostaje |
|---|---|---|
| 0:00–0:08 | cztery najmocniejsze urywki, na nich idea | teza |
| 0:08–0:40 | coś się psuje na oczach widza; pytanie: trzy AI razem czy jedno najlepsze? Zasady w jednym zdaniu | pytanie filmu |
| 0:40–2:40 | runda 1: A, B, C, ocena, odkrycie nazw | które to które? |
| 2:40–4:40 | runda 2: oblężenie | czy lider się utrzyma? |
| 4:40–5:00 | tabela i zwrot: „wygrywa X, ale najładniejsze robi Y. A gdyby pracowali razem?” | obietnica finału |
| 5:00–6:40 | runda 3: smok | kto dostanie jaką rolę? |
| 6:40–9:00 | finał: trójka kontra zwycięzca solo | odpowiedź na pytanie filmu |
| 9:00–9:40 | czas, koszt, który model do czego | coś do zabrania |
| 9:40–10:00 | powrót do urywka z początku, ostatnie zdanie | klamra |

**Ideę wybierasz po testach**, bo ma być prawdą:

- wygrywa trójka: *“The best AI isn't one model. It's three that each do only what they're good at.”*
- wygrywa solo: *“Three AIs don't beat one good one. They just give you three times more to fix.”*

Zasady rytmu: pierwsza porażka przed 0:30, coś idzie źle co najmniej raz na 40 s, każda następna scena łączy się z poprzednią przez „ale” albo
„dlatego” (Podręcznik, rozdział „Retencja”).

## 7. Montaż

1. Transkrypcja nagrań, zaznacz najlepsze reakcje i najlepszy moment każdej gry.
2. Ułóż rundy według tabeli; najlepszy moment leci 10–15 s bez cięcia.
3. Trzy gry obok siebie, wyrównane na ten sam ruch (`-ss` to początek każdego klipu w sekundach):

   ```bash
   ffmpeg -ss 0.5 -i a.mp4 -ss 1.0 -i b.mp4 -ss 0.2 -i c.mp4 -filter_complex "[0:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[a];[1:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[b];[2:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[c];[a][b][c]hstack=3:shortest=1[v]" -map "[v]" -an -c:v libx264 -crf 18 -pix_fmt yuv420p razem.mp4
   ```

   Bierze środkową jedną trzecią kadru, więc najpierw pokaż każdą grę na pełnym ekranie.
4. Podpis w rogu przez cały czas: A, B, C, a po odkryciu OPUS 5.6, ASTRA 6.3, NEON, każdy w swoim kolorze.
5. Polecenie na ekranie 3–4 s, całe w opisie.
6. Głos na wierzchu, gra ciszej, muzyka zmienia się z rundą; całość −16 LUFS jak w innych filmach.
7. Obejrzyj raz bez dźwięku: czy zawsze wiadomo, czyja to gra?

## 8. Publikacja

- **Tytuły do testu** (22.12 nie znalazłem na YouTube takich samych):
  1. I Made Opus, Astra and Gemini Build One Game Together
  2. 3 AIs vs 1 AI: Same Game, Same 90 Minutes
  3. Opus 5.6, Astra 6.3 and Gemini Neon Had to Share One Game
- **Miniatura**: trzy papierowe lalki na nitkach nad jedną sceną, z której połowa się wali. Tylko prawdziwe kadry z gier, najwyżej trzy słowa,
  bez logo firm.
- **Opis**: polecenia w całości, tabela punktów, czas i koszt, ustawienia modeli, rozdziały.
- **Przypięty komentarz**: link do zagrania w grę finałową i pytanie, która runda wypadła niesprawiedliwie.
- **Shortsy**: trzy po 20–30 s: najgorsza wpadka, zawalenie zamku w trzech wersjach, składanie smoka.
- **Termin**: im szybciej, tym lepiej, bo Opus 5.6 jest nowością teraz. Kąt „razem” nie zależy jednak od samej premiery, więc kilka dni
  poślizgu boli mniej niż przy „kto wygra”.

## 9. Plan pracy

| Etap | Ty | Claude |
|---|---|---|
| 1. Start | plany, OBS, Blender | `wzor.png`, plansze zasad i punktów |
| 2. Rundy 1–3 | uruchamiasz modele, grasz, nagrywasz | liczy czas i koszt, prowadzi tabelę |
| 3. Finał | trójka i solo, nagranie | rozdaje role z punktów |
| 4. Scenariusz | wybierasz reakcje | transkrypcja, układ, kwestie łączące |
| 5. Montaż | akceptujesz | sklejki, podpisy, tabele |
| 6. Publikacja | wrzucasz | tytuły, miniatury, opis, Shortsy |

Claude **nie ocenia gier**, bo Opus 5.6 jest jednym z zawodników. Próby Opusa uruchamiaj w nowej rozmowie, w pustym folderze `test/`, poza
tym repozytorium: tu leżą polecenia i zasady, których Astra i Neon nie widzą.

## 10. Co jest pewne, a co nie

- **Sprawdzone u źródła**: istnienie i nazwy modeli, ceny, poziomy wysiłku, dostęp do Neona tylko w płatnych planach, liczby z YouTube
  (22.12, ok. 13:15 UTC). Komenda do trzech obrazów i `zakryj.py` uruchomione na próbnych plikach.
- **Moja ocena, nie fakt**: że kąt „razem” zadziała u Ciebie. Nie sprawdzałem wielkości kanałów z tabeli, a podobne filmy miewały też po
  kilkanaście tysięcy wyświetleń (3 AIs WORK TOGETHER To Make CS2: 15 778 w pół roku).
- **Niesprawdzone w praktyce**: poleceń z punktu 4 nie uruchamiałem na żadnym z trzech modeli. Zacznij od rundy 1; jeśli któreś okaże się
  za łatwe albo za trudne dla wszystkich, zmień je przed nagraniem, tak samo dla całej trójki.
- **Nie wiem**: kto wygra, ile naprawdę zajmą próby i czy widzowie papierowego teatru chcą filmu o AI. Dlatego wszystkie testy są
  w stylu teatru.
- **Cena Neona może wzrosnąć**: cennik Google pokazuje $3 / $15, a 9to5Google pisze o $4 / $20 po promocji. Sprawdź w dniu nagrania.

Źródła: [Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview),
[GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [modele w Codexie](https://learn.chatgpt.com/docs/models),
[Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-neon), [cennik Gemini](https://ai.google.dev/gemini-api/docs/pricing),
[modele w Antigravity](https://antigravity.google/docs/models), [Claude Code: modele](https://code.claude.com/docs/en/model-config),
[9to5Google o Neonie](https://9to5google.com/2026/11/18/gemini-4-neon/).
