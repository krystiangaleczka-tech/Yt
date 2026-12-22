# Workflow: Opus 5.6, Astra 6.3 i Gemini Neon w tych samych ośmiu testach

Film prawie 1:1 jak [„Opus 5.6 or GPT-6.3 Astra? I Tested Both So You Don't Have To”](https://youtu.be/0YfjxgmfTKA) (Stefan 3D AI, 18:20):
te same polecenia dla każdego modelu, grasz na żywo, reagujesz i mówisz, co lepsze. Bez papierowego teatru. Zamiast Fable 5.2 trzecim
zawodnikiem jest **Gemini 4 Neon**. Dane sprawdzone 22.12.2026.

**Co jest Twoje:** testy (ten sam rodzaj co u Stefana, inny pomysł), Twoje reakcje i Twój werdykt. Jego poleceń, obrazków i żartów nie bierzemy.

## 1. Układ filmu

| Wzór | U Stefana | U nas | Czas |
|---|---|---|---|
| 0:00 | 15 s najmocniejszych reakcji | tak samo, trzy albo cztery urywki | 0:00–0:15 |
| 0:15 | co wyszło, kto walczy | pierwsze zdanie to Twoja teza, potem trójka i zasady | 0:15–1:00 |
| 1:00 | łódź rybacka w sztormie | **1. Ratownik**: łódź ratunkowa nocą na wielkich falach | 1:00–3:00 |
| 3:09 | Unreal 5.9, wyścig buggy przy oceanie | **2. Lawina**: skuter śnieżny ucieka przed lawiną, Unreal 5.9 | 3:00–6:10 |
| 6:20 | postać i wielka fala | **3. Wingsuit**: lot przez kanion | 6:10–7:30 |
| 7:33 | ośmiornica wychodzi spod lodu, Blender | **4. Wąż**: wychodzi z piasku i oplata kolumnę, Blender | 7:30–10:00 |
| 10:00 | rzeźba konia, Blender | **5. Lew**: głowa z otwartą paszczą, Blender | 10:00–10:50 |
| 10:50 | auto i drift | **6. Nocna taksówka**: drift po mokrym mieście | 10:50–12:05 |
| 12:05 | derby zniszczenia | **7. Derby autobusów** | 12:05–14:45 |
| 14:47 | platformówka z kartonu | **8. Robot w zegarze**: platformówka z zagadkami | 14:45–17:45 |
| 17:50 | werdykt | kto do czego, czas i koszt, zdanie na koniec | 17:45–18:20 |

Reklamy z 2:24–3:09 nie ma. Krótsza wersja, ok. 12 minut: testy 1, 2, 4, 7 i 8.

**Cztery rzeczy robimy lepiej**, bo widzowie narzekali na nie w komentarzach: nazwa modelu jest zawsze na ekranie, najlepszy moment gry leci
10–15 s bez cięcia, polecenia są w opisie, a na końcu jest koszt.

## 2. Ustawienia

| Model | Gdzie | Jak włączyć | Cena API za 1 mln tokenów: wejście / z pamięci / wyjście |
|---|---|---|---|
| Claude Opus 5.6 | Claude Code 2.1.354 lub nowszy | `claude --model claude-opus-5-6`, potem `/effort high` | $4 / $0,20 / $20 |
| GPT-6.3 Astra | Codex | `codex -m gpt-6.3-astra`, potem `/model` i poziom high | $8 / $0,40 / $40 |
| Gemini 4 Neon | Antigravity, płatny plan AI Pro lub Ultra | na liście modeli **Gemini Neon**, poziom High | $3 / $0,15 / $15 |

- **Wszyscy na high.** Domyślnie Opus ma medium, a Neon high. Jeśli Twój plan nie daje Astrze high, ustaw wszystkim medium i powiedz to.
- **W Antigravity nie wybieraj „Orchestrator”**, bo część pracy robi tam inny model.
- **Bez generatorów 3D i gotowych modeli.** Pod wzorem widz pytał, czy łódź zrobił model, czy generator. U Ciebie odpowiedź jest jasna.
- **Unreal 5.9** ma wbudowany serwer dla agentów (wtyczka Unreal MCP, eksperymentalna; włącz też All Toolsets). W Editor Preferences →
  Agentic Workflows → Model Context Protocol wygeneruj ustawienia dla Claude Code i Codexa. Antigravity nie ma na tej liście: dodaj
  ręcznie adres `http://127.0.0.1:8000/mcp` i sprawdź przed nagraniem. Modele puszczaj tu po kolei, każdy na kopii tego samego projektu.
- **Port 8000 zajmuje Unreal**, więc gry w przeglądarce uruchamiaj na 8080: `python -m http.server 8080`.
- **Blender**: ta sama wersja dla wszystkich, praca przez skrypt w Pythonie, bez dodatkowych wtyczek.

Foldery: `test/1-ratownik/opus`, `…/astra`, `…/neon` i tak dalej. W każdym teście leży ten sam `wzor.png`.

**Zasady:** nowa rozmowa, to samo polecenie, ten sam obrazek, do 60 minut, potem jedna poprawka.

## 3. Polecenia

Do każdego testu zrób najpierw jeden obrazek wzorcowy. Stefan radzi w filmie to samo: krótkie polecenie, ale dobry obrazek.

Do testów **1, 3, 6, 7 i 8** doklej na końcu:

```text
Use Three.js and make everything in code: no downloaded models, images or sounds. It must run in Chrome from a simple local
web server in this folder. Play it yourself and fix what is broken before you finish.
```

**1. Ratownik**

```text
Build a game from the attached picture. A rescue boat in a storm at night. I drive the boat over huge waves, aim the
searchlight with the mouse, find people in the water and pull them on board before they go under. The sea is the star: big
waves, foam, spray on the camera, and the boat really rides them.
```

**2. Lawina**

```text
Build this in the open Unreal Engine 5.9 project, from the attached picture. I ride a snowmobile down a mountain while an
avalanche chases me. Jumps, trees, a frozen lake that cracks behind me and a nitro button. The avalanche is a moving mass of
snow that swallows trees and huts. I must be able to press Play and ride. Test it yourself before you finish.
```

**3. Wingsuit**

```text
Build a game from the attached picture. I jump off a cliff in a wingsuit and fly through a canyon. The character has a full
body and moves like a real flyer: dives, turns, opens a parachute with Space and lands. Flying close to the rocks gives
speed and points. Hitting a wall sends the character tumbling.
```

**4. Wąż**

```text
Write a Python script for Blender that makes a 10-second animation from the attached picture. A giant snake bursts out of
the desert sand, coils around a broken temple column and opens its mouth at the camera. The snake is one connected mesh with
one armature, and it never passes through the column or itself. Sand flies and slides off its body. Render frames, look at
them and fix what is wrong. Leave snake.blend and snake.mp4 (1920x1080, 24 fps).
```

**5. Lew**

```text
Sculpt the lion's head from the attached picture in Blender with a Python script. Open mouth with separate teeth, gums and
tongue, a full mane and whiskers. Compare your renders with the picture from the front and the side and correct the shape.
Leave lion.blend and one render after every main stage, so I can show the work as a time-lapse.
```

**6. Nocna taksówka**

```text
Build a game from the attached picture. I drive a taxi through a city at night in the rain. The car is heavy but drifts
well, tyres leave marks, and neon signs reflect in the wet road. I pick up passengers and drop them off against the clock.
Traffic reacts to me, and I can get out of the car and walk.
```

**7. Derby autobusów**

```text
Build a game from the attached picture. A crash derby with eight city buses in a stadium. Metal bends where it is hit.
Windows, doors and wheels come off and stay on the ground. The other drivers attack me and each other. The last bus that
still drives wins. Add a slow-motion replay of the biggest crash.
```

**8. Robot w zegarze**

```text
Build a platformer from the attached picture. A small tin robot is inside a giant clock. Gears are moving platforms, the
pendulum swings across the level, and dark rooms light up when the robot carries a lamp into them. One full level with three
puzzles, two hidden rooms and an ending at the top, where the clock strikes twelve.
```

**Poprawka**

```text
I tried it. The worst problem is: [one sentence]. Fix that and check that everything else still works.
```

## 4. Nagranie

1. Uruchom modele i nagraj, jak pracują (przyspieszysz to w montażu).
2. Gdy skończą, zapisz czas i tokeny. **Nie graj, dopóki nie nagrywasz**: pierwsza reakcja jest tylko jedna.
3. OBS: 1920×1080, 60 kl./s, mikrofon i dźwięk gry na osobnych ścieżkach, kamerka jako osobne źródło. W kadrze jak we wzorze: na zmianę Ty na
   cały ekran i gra z Tobą w kółku.
4. Kolejność grania zmieniaj co test, najlepszy wynik zostaw na koniec.
5. Przy każdej grze powiedz trzy rzeczy: co widać, jak się steruje, co się zepsuło. Potem zepsuj coś celowo.
6. Po trzech grach od razu powiedz, kto wygrał i dlaczego, jednym zdaniem.
7. Daj poprawkę, nagraj drugie granie.
8. Nazwy plików od razu porządnie: `1_opus_gra1.mp4`, `1_opus_gra2.mp4`.

Notatka po każdym teście:

| Test | Zwycięzca | Najlepszy moment (plik, czas) | Największa wpadka | Czas O / A / N | Koszt O / A / N |
|---|---|---|---|---|---|
| 1. Ratownik | | | | | |

Koszt to tokeny razy ceny z tabeli wyżej. Przy abonamencie podpisz „tyle kosztowałoby przez API”.

## 5. Montaż

1. Transkrypcja całości; zaznacz reakcje, wpadki i werdykty.
2. Najpierw wybierz cztery urywki na pierwsze 15 s.
3. Każdy test: obrazek i polecenie (3–4 s) → trzy gry → porównanie obok siebie → werdykt.
4. Trzy gry obok siebie (`-ss` to początek każdego klipu w sekundach):

   ```bash
   ffmpeg -ss 0.5 -i a.mp4 -ss 1.0 -i b.mp4 -ss 0.2 -i c.mp4 -filter_complex "[0:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[a];[1:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[b];[2:v]fps=60,crop=ih*16/27:ih,scale=640:1080,setsar=1[c];[a][b][c]hstack=3:shortest=1[v]" -map "[v]" -an -c:v libx264 -crf 18 -pix_fmt yuv420p razem.mp4
   ```

   Widać środkową jedną trzecią każdego kadru, więc wcześniej pokaż każdą grę w całości.
5. Podpis modelu w rogu przez cały czas, każdy w swoim kolorze: OPUS 5.6, ASTRA 6.3, NEON.
6. Wytnij czekanie, szukanie klawiszy i powtórzenia. Wpadki i śmiech zostają.
7. Głos na wierzchu, gra ciszej, całość −16 LUFS.
8. Obejrzyj raz bez dźwięku: czy zawsze wiadomo, czyja to gra?

## 6. Publikacja

- **Tytuły do testu:**
  1. Opus 5.6, Astra 6.3 or Gemini Neon? I Gave All 3 the Same 8 Tests
  2. I Played Everything Opus 5.6, Astra 6.3 and Gemini Neon Built
  3. Same Prompt, 3 AIs: Opus 5.6 vs Astra 6.3 vs Gemini Neon
- **Miniatura** jak we wzorze: ta sama scena w trzech wersjach, skośne cięcia, nazwy modeli, ✓ przy zwycięzcy i ✗ przy przegranym. Prawdziwe
  kadry z gier. Najlepszy kandydat: ratownik na fali.
- **Opis**: polecenia, ustawienia, czas i koszt, rozdziały. **Przypięty komentarz**: z którym werdyktem się nie zgadzacie?
- **Shortsy** po 20–30 s: derby autobusów, wąż, najgorsza wpadka.
- **Termin**: jak najszybciej. Opus 5.6 wyszedł 21.12, a dobę później na YouTube jest co najmniej 11 filmów z całą tą trójką w tytule.

## 7. Kto co robi

| Etap | Ty | Claude |
|---|---|---|
| Przygotowanie | plany, OBS, Unreal, Blender | opisy ośmiu obrazków wzorcowych, foldery, tabela |
| Testy | uruchamiasz modele, grasz, nagrywasz | liczy czas i koszt |
| Montaż | wybierasz reakcje, akceptujesz | transkrypcja, lista cięć, porównania, podpisy |
| Publikacja | wrzucasz | tytuły, miniatura, opis, Shortsy |

Werdykty są Twoje: Opus 5.6 jest zawodnikiem, więc Claude nie ocenia. Próby Opusa uruchamiaj w nowej rozmowie, poza tym repozytorium.

## 8. Co jest pewne, a co nie

- **Sprawdzone u źródła**: modele, ceny, poziomy, plany dla Neona, ustawienia Unreala 5.9. Komenda do trzech obrazów działa na próbnych plikach.
- **Niesprawdzone**: poleceń nie uruchamiałem na żadnym modelu, a Neona z Antigravity nie łączyłem z Unrealem. Zrób próbę testów 1 i 2
  przed nagraniem.
- **Ryzyko**: film prawie 1:1 wchodzi w temat pełen podobnych filmów. Sam wzór ma wynik zwykły dla swojego kanału (ok. 1,1 normy po 2,5 h),
  więc o wyniku zdecydują szybkość, reakcje i miniatura.
- **Cena Neona**: cennik Google pokazuje $3 / $15, 9to5Google pisze o $4 / $20 po promocji. Sprawdź w dniu nagrania.

Źródła: [Opus 5.6](https://platform.claude.com/docs/en/models/opus-5-6/overview),
[GPT-6.3 Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [modele w Codexie](https://learn.chatgpt.com/docs/models),
[Gemini 4 Neon](https://ai.google.dev/gemini-api/docs/whats-new-gemini-4-neon), [cennik Gemini](https://ai.google.dev/gemini-api/docs/pricing),
[modele w Antigravity](https://antigravity.google/docs/models), [Claude Code: modele](https://code.claude.com/docs/en/model-config),
[Unreal MCP](https://dev.epicgames.com/documentation/en-us/unreal-engine/unreal-mcp-in-unreal-editor),
[9to5Google o Neonie](https://9to5google.com/2026/11/18/gemini-4-neon/).
