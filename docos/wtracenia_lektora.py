"""Kontrola wtrąceń w lektorze („um”, „uh”, „hmm”…), zanim lektor pójdzie do odsłuchu albo do Studio.

Chatterbox potrafi dopowiedzieć „Um,” albo „Uh,” przed kwestią, zwłaszcza zaczynającą się od „The…”, a w środku zdania
przeciągnąć „a” w „uh” (Gemini 12.12.2026, Warren Buffett: „Uh, the first two were his wedding rings” tuż przed puentą,
„Um, the answer begins…”, „put uh, a $25…”). Zwykła kontrola Whisperem tego nie łapie, bo Whisper domyślnie pomija
wtrącenia; tu dostaje podpowiedź pełną wtrąceń, więc je zapisuje. Działa też na gotowych próbkach mp4 (cały miks).
Po złożeniu filmu uruchom go jeszcze raz na próbkach mp4 aktów: „Ah, then, at an early meeting…” („Gwiezdne wojny” 25.12.2026)
przeszło kontrolę pojedynczych nagrań, a wyszło dopiero w miksie.

uruchom:  HF_HUB_OFFLINE=1 .venv-align/bin/python -I docos/wtracenia_lektora.py <katalog lektora | plik.mp4 …> [klucz …]
Kod wyjścia 1, gdy coś znalazł (kwestia albo plik, wtrącenie, sekunda). Naprawa: wtrącenie na początku — wyciąć
z surowego podejścia (podejscia/<klucz>_s<z>.raw.wav, kopia oryginału do podejscia/odrzucone/) do początku głosu
pierwszego słowa i przepuścić obróbkę; w środku zdania — nowe ziarno (42 → 123 → 7).
"""
import re
import sys
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel
from faster_whisper.audio import decode_audio

PROMPT = "Umm, let me think like, hmm... Okay, here's what I'm, like, thinking. Uh, so, um, yeah."
WTR = re.compile(r"^(um+|uh+|uhm|hm+|er+|ah+|eh+|mm+)$")
SR = 16000


def wtracenia(model, y):
    y = np.concatenate([np.zeros(SR // 2, np.float32), y])  # pół sekundy ciszy: wtrącenie na samym początku też słychać
    segs, _ = model.transcribe(y, language="en", word_timestamps=True, initial_prompt=PROMPT, beam_size=5)
    slowa = [(w.word.strip(), max(0.0, w.start - 0.5)) for s in segs for w in s.words]
    return [(w, a) for w, a in slowa if WTR.match(re.sub(r"[^a-z]", "", w.lower()))], " ".join(w for w, _ in slowa)


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    model = WhisperModel("small", device="cpu", compute_type="int8")
    cel = Path(argv[0])
    if cel.is_dir():
        klucze = set(argv[1:])
        pliki = [f for f in sorted(cel.glob("*.wav")) if (cel / f"{f.stem}.json").exists() and (not klucze or f.stem in klucze)]
    else:
        pliki = [Path(a) for a in argv]
    zle = 0
    for f in pliki:
        znal, tekst = wtracenia(model, decode_audio(str(f), sampling_rate=SR))
        if znal:
            zle += 1
            gdzie = ", ".join(f"„{w}” {int(a // 60)}:{a % 60:04.1f}" for w, a in znal)
            print(f"{f.stem:16s} {gdzie} | {tekst[:120]}", flush=True)
    print(f"-- z wtrąceniami: {zle} z {len(pliki)}")
    return 1 if zle else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
