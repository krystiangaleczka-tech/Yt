"""Głosy do dwóch zabaw w samolot („ziuum”, ujęcie czekanie_dzieci): model mowy, syntetyczne referencje Kokoro, bez głosu reżysera.

  pilot/.venv-tts/bin/python -I output/gwiezdne-wojny/glosy.py    → dzwiek_probki/ziuum_1.wav (dziecko), ziuum_2.wav (dorosły)
Reszta głosów (śmiech ekipy, wdech tłumu, gwar kolejki) to próbki nagrane do „Bonnie and Clyde” i „Syna słońca” (paczka.py).
"""
import glob
import os
import random
from pathlib import Path

import numpy as np
import soundfile as sf
import torch

HERE = Path(__file__).resolve().parent
REF = HERE.parents[4] / ".claude/worktrees/bonnie-i-clyde/output/bonnie-i-clyde/build/glosy_ref"
CEL = HERE / "dzwiek_probki"
NAGRANIA = [("ziuum_1", "kobieta3", "[happy] Wheeeeee! Whoooosh!", 1.32), ("ziuum_2", "clyde", "[happy] Whoooooosh!", 1.0)]

if __name__ == "__main__":
    from chatterbox.tts_turbo import ChatterboxTurboTTS
    orig = torch.load
    torch.load = lambda *a, **kw: orig(*a, **{**kw, "map_location": torch.device("cpu")})
    torch.set_num_threads(4)
    m = ChatterboxTurboTTS.from_local(sorted(glob.glob(os.path.expanduser("~/.cache/huggingface/hub/models--ResembleAI--chatterbox-turbo/snapshots/*")))[-1], "cpu")
    CEL.mkdir(exist_ok=True)
    for nazwa, glos, txt, wys in NAGRANIA:
        torch.manual_seed(7), random.seed(7), np.random.seed(7)
        x = m.generate(txt, audio_prompt_path=str(REF / f"{glos}.wav"), temperature=0.8).detach().cpu().numpy().squeeze()
        if wys != 1.0:                                        # głos dziecka: ta sama mowa wyżej i szybciej
            x = np.interp(np.arange(0, len(x) - 1, wys), np.arange(len(x)), x)
        sf.write(CEL / f"{nazwa}.wav", x.astype(np.float32), m.sr, subtype="PCM_16")
        print(f"{nazwa}: {len(x) / m.sr:.2f} s", flush=True)
