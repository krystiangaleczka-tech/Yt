"""Gwiezdne wojny — złożenie całego filmu do wrzucenia na YouTube (klipy 1080p/1440p FILM=1 + lektor EN + muzyka + efekty).

  FILM=1 ROZDZIELCZOSC=1080 python3 -I output/gwiezdne-wojny/render.py klipy klipy_1080p
  python3 -I output/gwiezdne-wojny/zloz.py klipy_1080p Gwiezdne_wojny_1080p_YouTube.mp4
  python3 -I output/gwiezdne-wojny/zloz.py --sprawdz
"""
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/gwiezdne-wojny/ujecia"))
from dane import HAK, JEZYK, LEKTOR, kwestia, okno_kwestii, ujecia  # noqa: E402

FPS = 24
DZWIEK = HERE / ("dzwiek_en" if JEZYK == "en" else "dzwiek")
MUZYKA, EFEKTY = 0.7, 0.92
LEKTOR_GLOSNOSC = 10 ** (2 / 20)


def klatki(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True)
    return int(out.stdout.strip())


def dlugosc_audio(p):
    if p.suffix.lower() == ".wav":
        with wave.open(str(p)) as w:
            return w.getnframes() / w.getframerate()
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(p)],
                         capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def _znajdz_dzwiek(nazwa):
    return next((DZWIEK / f"{nazwa}{ext}" for ext in (".m4a", ".wav") if (DZWIEK / f"{nazwa}{ext}").exists()), None)


def sprawdz(muzyka=True):
    bledy, UJ = [], ujecia()
    for _akt, _k, klucz, *rest in UJ:
        txt = kwestia(rest[-1])
        if not txt:
            continue
        wav, meta = LEKTOR / f"{klucz}.wav", LEKTOR / f"{klucz}.json"
        if not wav.exists() or not meta.exists():
            bledy.append(f"brak nagrania lektora: {wav if not wav.exists() else meta}")
            continue
        m = json.loads(meta.read_text(encoding="utf-8"))
        if m.get("text") != txt:
            bledy.append(f"{meta.name}: tekst kwestii inny niż w rozpisce")
        elif abs(dlugosc_audio(wav) - m["duration"]) > 0.02:
            bledy.append(f"{wav.name}: nagranie ma {dlugosc_audio(wav):.2f} s, a rozpiska liczy {m['duration']:.2f} s")
    if muzyka:
        dur = sum(u[5] for u in UJ)
        for nazwa in ("muzyka", "efekty"):
            p = _znajdz_dzwiek(nazwa)
            if p is None:
                bledy.append(f"brak {DZWIEK}/{nazwa}.(m4a|wav) — uruchom dzwiek_baza.py i miks_efektow.py")
            elif abs(dlugosc_audio(p) - dur) > 0.15:
                bledy.append(f"{p.name}: {dlugosc_audio(p):.1f} s, a film ma {dur:.1f} s — wygeneruj dźwięk ponownie")
    return bledy


def main(klipy, wynik):
    klipy, wynik = Path(klipy).resolve(), Path(wynik).resolve()
    muzyka = os.environ.get("BEZ_MUZYKI") != "1"
    bledy = sprawdz(muzyka)
    if bledy:
        raise SystemExit("\n".join(bledy))
    UJ = ujecia()
    lista, glosy, t = [], [], 0.0
    for akt, k, klucz, *_rest in UJ:
        clip = klipy / f"d{akt:02d}_{k:02d}.mp4"
        if not clip.exists():
            raise SystemExit(f"brak klipu: {clip}")
        snd = _rest[-1]
        if kwestia(snd):
            glosy.append((LEKTOR / f"{klucz}.wav", t + okno_kwestii(snd, klucz in HAK)[0]))
        lista.append(clip)
        t += klatki(clip) / FPS
    dur = sum(u[5] for u in UJ)
    if muzyka and abs(t - dur) > 1 / FPS:
        raise SystemExit(f"klipy trwają razem {t:.2f} s, a oś filmu {dur:.2f} s — renderuj z FILM=1.")
    concat = wynik.with_suffix(".lista.txt")
    concat.write_text("".join(f"file '{c.as_posix()}'\n" for c in lista), encoding="utf-8")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(concat)]
    for wav, _ in glosy:
        cmd += ["-i", str(wav)]
    fil = "".join(f"[{n + 1}:a]adelay={round(s * 1000)}:all=1,volume={LEKTOR_GLOSNOSC:.4f}[a{n}];" for n, (_, s) in enumerate(glosy))
    sciezki = [f"[a{n}]" for n in range(len(glosy))]
    if muzyka:
        for nazwa, glosnosc in (("muzyka", MUZYKA), ("efekty", EFEKTY)):
            p = _znajdz_dzwiek(nazwa)
            cmd += ["-i", str(p)]
            fil += f"[{len(sciezki) + 1}:a]volume={glosnosc}[{nazwa[:2]}];"
            sciezki.append(f"[{nazwa[:2]}]")
    fil += "".join(sciezki) + f"amix=inputs={len(sciezki)}:normalize=0:duration=longest,alimiter=limit=0.95,apad[g]"
    cmd += ["-filter_complex", fil, "-map", "0:v", "-map", "[g]", "-c:v", "copy", "-c:a", "aac", "-b:a", "384k",
            "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", str(wynik)]
    subprocess.run(cmd, check=True)
    concat.unlink()
    print(f"{wynik}: {t:.1f} s, {len(lista)} ujęć, {len(glosy)} kwestii" + (", muzyka i efekty" if muzyka else ", bez muzyki"))


if __name__ == "__main__":
    if sys.argv[1:] == ["--sprawdz"]:
        problemy = sprawdz(os.environ.get("BEZ_MUZYKI") != "1")
        print("\n".join(problemy) or f"Dźwięk gotowy: lektor ({LEKTOR.name}), muzyka i efekty ({DZWIEK.name}).")
        sys.exit(1 if problemy else 0)
    main(sys.argv[1], sys.argv[2])
