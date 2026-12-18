"""Piknięcie w miejscu słowa w kwestii lektora (cenzura jak w telewizji).

Reżyser 16.12.2026: na tabliczce w groźbie Valentine'a „I'LL K*** YOU” zamiast „I'LL KILL YOU” — i „też” w lektorze.
Lektor nagrywa i czyta całe zdanie (rytm i czasy słów zostają), a po obróbce i po liczeniu czasów słów
(slowa_lektora.py) to słowo w lektor_en/<klucz>.wav zastępuje ton 1 kHz z miękkimi brzegami.

Czysta kopia zostaje w lektor_en/<klucz>.czysty.wav — z niej slowa_lektora.py liczy czasy słów przy następnym
przebiegu. W <klucz>.json zostaje wpis „cenzura” (słowa z zapasami); lektor_studio.py przerabiając kwestię pisze json od
nowa, bez niego, więc piknięcie dochodzi znowu przy następnym uruchomieniu. Zmiana zapasów w CENZURA: skrypt wraca do
czystej kopii i piknie od nowa (bez nagrywania lektora).

Użycie (po obróbce i slowa_lektora.py):
  python3 -I output/nvidia/cenzura.py
"""
import json
import shutil
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LEKTOR = HERE / "lektor_en"
# słowo: (zapas przed, zapas po) w s — spółgłoski na brzegach też znikają. „kill”: Whisper kończy słowo tam, gdzie zaczyna
# się „you” (4,26 s), a „l” przechodzi płynnie w „y” — przy zapasie 0,02 s po piknięciu było słychać końcówkę „-l”
# (ocena próbki 17.12, cz. 1 0:48), więc zapas po „kill” 0,06 s.
CENZURA = {"valentine_grozba": {"kill": (0.03, 0.06)}}
TON_HZ = 1000.0
BRZEG = 0.012          # s — wejście i zejście tonu (bez trzasku)


def _czytaj(p):
    with wave.open(str(p)) as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        d = np.frombuffer(w.readframes(w.getnframes()), {2: np.int16, 4: np.int32}[sw]).astype(np.float32)
    return d.reshape(-1, ch) / float(2 ** (8 * sw - 1)), sr, sw


def _zapisz(p, d, sr, sw):
    with wave.open(str(p), "wb") as w:
        w.setnchannels(d.shape[1])
        w.setsampwidth(sw)
        w.setframerate(sr)
        w.writeframes((np.clip(d, -1, 1) * (2 ** (8 * sw - 1) - 1)).astype({2: np.int16, 4: np.int32}[sw]).tobytes())


def _n(s):
    return "".join(c for c in s.lower() if c.isalnum())


def cenzuruj(klucz, slowa_cenzury):
    wav, meta_p, slowa_p = LEKTOR / f"{klucz}.wav", LEKTOR / f"{klucz}.json", LEKTOR / f"{klucz}.slowa.json"
    czysty = LEKTOR / f"{klucz}.czysty.wav"
    meta = json.loads(meta_p.read_text(encoding="utf-8"))
    zapis = [[s, *z] for s, z in slowa_cenzury.items()]
    if meta.get("cenzura") == zapis:
        print(f"{klucz}: już z piknięciem ({', '.join(s for s, *_ in zapis)})")
        return 0
    if meta.get("cenzura"):  # piknięcie z innymi zapasami: wracamy do czystej kopii
        if not czysty.exists():
            print(f"BŁĄD {klucz}: piknięcie do zmiany, a nie ma czystej kopii {czysty.name} — nagraj kwestię jeszcze raz")
            return 1
        shutil.copy2(czysty, wav)
    slowa = json.loads(slowa_p.read_text(encoding="utf-8"))["slowa"]
    shutil.copy2(wav, czysty)
    d, sr, sw = _czytaj(wav)
    for s, zapas in slowa_cenzury.items():
        traf = [w for w in slowa if _n(w["w"]) == _n(s)]
        if not traf:
            print(f"BŁĄD {klucz}: Whisper nie słyszy słowa „{s}” — brak czasu do piknięcia")
            return 1
        a = max(0, int((traf[0]["a"] - zapas[0]) * sr))
        b = min(len(d), int((traf[0]["b"] + zapas[1]) * sr))
        glos = d[a:b]
        szczyt = float(np.sqrt(np.mean(glos ** 2)) + 1e-6) * 1.2  # ton tak głośny jak słowo
        t = np.arange(b - a, dtype=np.float32) / sr
        ton = np.sin(2 * np.pi * TON_HZ * t) * szczyt * np.sqrt(2)
        nb = min(int(BRZEG * sr), (b - a) // 3)
        env = np.ones(b - a, dtype=np.float32)
        env[:nb] = np.linspace(0, 1, nb)
        env[-nb:] = np.linspace(1, 0, nb)
        d[a:b] = (ton * env)[:, None]
        print(f"{klucz}: „{s}” {traf[0]['a']:.2f}–{traf[0]['b']:.2f} s → piknięcie {TON_HZ:.0f} Hz "
              f"({a / sr:.2f}–{b / sr:.2f} s)")
    _zapisz(wav, d, sr, sw)
    meta["cenzura"] = zapis
    meta_p.write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(max([cenzuruj(k, v) for k, v in CENZURA.items()] or [0]))
