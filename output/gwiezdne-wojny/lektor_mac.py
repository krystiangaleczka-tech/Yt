r"""Lektor filmu na Macu z 8 GB: nagrywanie w dwóch fazach (output/nvidia/lektor_dwie_fazy.py) z naszą rozpiską i wymową.

  JEZYK=en TEATR=1 ZIARNA=42 PROMPT=…/pilot/assets/ref_en_teatr_nizej_0.25pt.wav HF_HUB_OFFLINE=1 \
      …/pilot/.venv-tts/bin/python -I output/gwiezdne-wojny/lektor_mac.py warunki|tokeny|dzwiek [klucz …]
  python3 -I output/gwiezdne-wojny/lektor_mac.py pokaz      — tekst mówiony każdej kwestii, bez nagrywania
  .venv-align/bin/python -I output/gwiezdne-wojny/lektor_mac.py surowe [klucz …]  — przed obróbką: czy Whisper słyszy właściwe słowa
  .venv-align/bin/python -I output/gwiezdne-wojny/lektor_mac.py ogony [klucz …]   — przed obróbką: ucina odgłosy doklejone po ostatnim słowie
  .venv-align/bin/python -I output/gwiezdne-wojny/lektor_mac.py slowa [klucz …]   — po obróbce: czasy słów i zgodność z tekstem

Zmienne jak w lektor_en.py (LEKTOR_OUT, EKSPRESJA) oraz CFG (cfg_weight: niżej = wolniejsze, spokojniejsze czytanie). Gotowe kwestie są pomijane, przerwane nagrywanie się wznawia.
"""
import importlib.util
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]


def _modul(nazwa, plik):
    s = importlib.util.spec_from_file_location(nazwa, plik)
    m = importlib.util.module_from_spec(s)
    sys.modules[nazwa] = m
    s.loader.exec_module(m)
    return m


FILM = _modul("lektor_filmu", HERE / "lektor_en.py")     # ustawia naszą rozpiskę (dane) i wymowę w silniku
L = FILM.L
if Path(L.LEKTOR) != Path(FILM.dane.LEKTOR):
    sys.exit("Silnik wziął rozpiskę innego filmu. Przerywam, żeby nie nagrać złych kwestii.")
sys.path.insert(0, str(REPO / "docos"))
sys.modules["lektor_en"] = L                             # dwie fazy importują „lektor_en”: dostają nasz silnik


def surowe(only):
    """Whisper słucha surowych podejść przed obróbką (obróbka trwa dłużej niż nagranie od nowa) i wypisuje kwestie, w których słyszy coś innego."""
    import re

    from faster_whisper import WhisperModel
    S = _modul("slowa_lektora", REPO / "output/nvidia/slowa_lektora.py")
    model, slabe = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6), []
    for u in FILM.dane.ujecia():
        for wav in sorted((L.OUT / "podejscia").glob(f"{u[2]}_s*.raw.wav")):
            if only and u[2] not in only or not re.fullmatch(rf"{u[2]}_s\d+\.raw\.wav", wav.name):
                continue
            slychac = " ".join(s.text.strip() for s in model.transcribe(str(wav), language="en", beam_size=3)[0])
            z = max(S.zgodnosc(t, slychac) for t in (FILM.dane.kwestia(u[7]), L.mowiony(FILM.dane.kwestia(u[7]))))
            slabe += [(z, wav.stem[:-4], FILM.dane.kwestia(u[7]), slychac)] if z < .93 else []
            print(f"{wav.stem[:-4]:<24} {z:.2f}  {slychac}", flush=True)
    for z, k, t, s in sorted(slabe):
        print(f"DO SPRAWDZENIA {z:.2f} {k}\n   tekst:   {t}\n   słychać: {s}")


def ogony(only):
    """Model bywa, że po ostatnim słowie i ciszy dokleja jeszcze odglos albo pół słowa („…the audience. I…”). `bez_doklejki` w obróbce wycina tylko
    te do 0,2 s na samym końcu pliku. Tu: ostatni kawałek głosu po ciszy ≥ 0,2 s, w którym nie leży żadne słowo z tekstu, jest ucinany w tej ciszy.
    Oryginał zostaje w podejscia/z_ogonem/."""
    import re
    import shutil
    import wave

    import numpy as np
    from faster_whisper import WhisperModel
    model, pod = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=6), L.OUT / "podejscia"
    norma = lambda t: re.sub(r"[^a-z]", "", t.lower())   # noqa: E731
    for u in FILM.dane.ujecia():
        for wav in sorted(pod.glob(f"{u[2]}_s*.raw.wav")):
            if only and u[2] not in only or not re.fullmatch(rf"{u[2]}_s\d+\.raw\.wav", wav.name):
                continue
            with wave.open(str(wav)) as w:
                sr, y = w.getframerate(), np.frombuffer(w.readframes(w.getnframes()), np.int16).copy()
            h = sr // 100
            db = 10 * np.log10((y[:len(y) // h * h].reshape(-1, h) / 32768.0).__pow__(2).mean(1) + 1e-12)
            slowa, g = None, np.where(db > -42)[0]
            while len(g) > 1:
                dziury = np.where(np.diff(g) > 20)[0]
                if not len(dziury) or (g[-1] - g[dziury[-1] + 1]) * .01 > 2.2:
                    break
                od, do = g[dziury[-1]] * .01, g[dziury[-1] + 1] * .01          # cisza przed ostatnim kawałkiem
                if slowa is None:
                    slowa = [x for s in model.transcribe(str(wav), language="en", beam_size=3, word_timestamps=True)[0] for x in s.words]
                    ost = norma((re.findall(r"[A-Za-z']+", L.mowiony(FILM.dane.kwestia(u[7])))[-1]))
                    trafione = [i for i, x in enumerate(slowa) if norma(x.word) == ost]
                    kon = trafione[-1] if trafione else None
                odglos = g[-1] * .01 - do <= .15 and do - od >= .25              # za krótkie na słowo
                if kon is None and not odglos:                                 # ostatniego słowa nie słychać wprost: decyduje człowiek
                    print(f"{wav.stem[:-4]:<24} kawałek {g[-1] * .01 - do:.2f} s po ciszy {do - od:.2f} s — ostatniego słowa „{ost}” nie rozpoznano: "
                          + " ".join(x.word.strip() for x in slowa[-4:]), flush=True)
                    break
                x = slowa[kon if kon is not None else -1]
                if not odglos and (x.start + x.end) / 2 > (od + do) / 2 and x.end > do + .05:
                    break                                                      # w tym kawałku leży prawdziwe ostatnie słowo
                print(f"{wav.stem[:-4]:<24} ucięty kawałek {g[-1] * .01 - do:.2f} s po ciszy {do - od:.2f} s (słowo „{ost}” {x.start:.2f}–{x.end:.2f}, cisza od {od:.2f}); "
                      f"po nim słychać: {' '.join(q.word.strip() for q in (slowa[kon + 1:] if kon is not None else [])) or '—'}", flush=True)
                g = g[:dziury[-1] + 1]
                (pod / "z_ogonem").mkdir(exist_ok=True)
                if not (pod / "z_ogonem" / wav.name).exists():
                    shutil.copy2(wav, pod / "z_ogonem" / wav.name)
                y = y[:int((g[-1] + 1) * h + min(.15, (do - od) / 2) * sr)].copy()
                y[-h:] = (y[-h:] * np.linspace(1, 0, h)).astype(np.int16)
                with wave.open(str(wav), "wb") as w:
                    w.setnchannels(1), w.setsampwidth(2), w.setframerate(sr), w.writeframes(y.tobytes())


def main(argv):
    if argv[0] == "pokaz":
        for u in FILM.dane.ujecia():
            print(f"{u[2]:<18} {L.mowiony(L.AKTORSKIE.get(u[2]) or FILM.dane.kwestia(u[7]))}")
        return
    if argv[0] == "slowa":
        return _modul("slowa_lektora", REPO / "output/nvidia/slowa_lektora.py").main(set(argv[1:]))
    if argv[0] == "surowe":
        return surowe(set(argv[1:]))
    if argv[0] == "ogony":
        return ogony(set(argv[1:]))
    import lektor_studio   # wymaga soundfile, którego nie ma w .venv-align (kontrola słów)
    for zmienna, klucz in (("EKSPRESJA", "exaggeration"), ("CFG", "cfg_weight")):
        if os.environ.get(zmienna):
            lektor_studio.TEATR[klucz] = float(os.environ[zmienna])
    F = _modul("dwie_fazy", REPO / "output/nvidia/lektor_dwie_fazy.py")
    if argv[0] == "warunki":
        F.warunki()
    else:
        {"tokeny": F.tokeny, "dzwiek": F.dzwiek}[argv[0]](set(argv[1:]))


if __name__ == "__main__":
    main(sys.argv[1:])
