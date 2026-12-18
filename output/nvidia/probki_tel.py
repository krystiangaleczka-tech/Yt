r"""Cztery lekkie próbki filmu na telefon (640×360, 12 kl./s, crf 30, AAC 96 kb/s) z pełnym miksem jak w renderze
końcowym: lektor (LEKTOR_GLOSNOSC), muzyka (MUZYKA) i efekty (EFEKTY) z zloz.py. Próbki dzielą film na granicach aktów,
żeby reżyser ocenił każdą część osobno (Podręcznik → Jak pracujemy; próbki to podgląd, praca idzie w Studio).

  cd output/nvidia
  SZKIC=1 FILM=1 CRF=30 python3 -I render.py klipy build/klipy_tel     (FILM=1: klatki bez dryfu, oś = rozpiska)
  python3 -I probki_tel.py build/klipy_tel build/probki_tel
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import zloz  # noqa: E402  (ten sam miks i te same okna kwestii co render końcowy)

# (nazwa pliku, akty) — 4 części
CZESCI = [("1_prolog_i_akt_1", (0, 1)), ("2_akty_2_i_3", (2, 3)), ("3_akt_4", (4,)), ("4_akt_5", (5,))]


def miks(wynik):
    """Cały dźwięk filmu do jednego WAV: lektor w oknach kwestii + muzyka + efekty, bez normalizacji, ogranicznik 0,95."""
    UJ = zloz.ujecia()
    glosy, t = [], 0.0
    for _akt, _k, klucz, *rest in UJ:
        snd = rest[-1]
        if zloz.kwestia(snd):
            glosy.append((zloz.LEKTOR / f"{klucz}.wav", t + zloz.okno_kwestii(snd, klucz in zloz.HAK)[0]))
        t += rest[2]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for wav, _ in glosy:
        cmd += ["-i", str(wav)]
    fil = "".join(f"[{n}:a]adelay={round(s * 1000)}:all=1,volume={zloz.LEKTOR_GLOSNOSC:.4f}[a{n}];"
                  for n, (_, s) in enumerate(glosy))
    sciezki = [f"[a{n}]" for n in range(len(glosy))]
    for nazwa, g in (("muzyka", zloz.MUZYKA), ("efekty", zloz.EFEKTY)):
        p = zloz._znajdz_dzwiek(nazwa)
        if p is None:
            raise SystemExit(f"brak dzwiek_en/{nazwa}")
        cmd += ["-i", str(p)]
        fil += f"[{len(sciezki)}:a]volume={g}[{nazwa[:2]}];"
        sciezki.append(f"[{nazwa[:2]}]")
    fil += "".join(sciezki) + f"amix=inputs={len(sciezki)}:normalize=0:duration=longest,alimiter=limit=0.95,atrim=0:{t:.3f}[g]"
    cmd += ["-filter_complex", fil, "-map", "[g]", "-ar", "48000", "-ac", "2", str(wynik)]
    subprocess.run(cmd, check=True)
    return t


def main(klipy, out):
    klipy, out = Path(klipy).resolve(), Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    bledy = zloz.sprawdz()
    if bledy:
        raise SystemExit("\n".join(bledy))
    wav = out / "_miks.wav"
    dur = miks(wav)
    UJ, t, starty = zloz.ujecia(), 0.0, []
    for u in UJ:
        starty.append(t)
        t += u[5]
    for nazwa, akty in CZESCI:
        idx = [i for i, u in enumerate(UJ) if u[0] in akty]
        a, b = starty[idx[0]], starty[idx[-1]] + UJ[idx[-1]][5]
        lista = out / f"_{nazwa}.txt"
        lista.write_text("".join(f"file '{(klipy / f'd{UJ[i][0]:02d}_{UJ[i][1]:02d}.mp4').as_posix()}'\n" for i in idx))
        mp4 = out / f"nvidia_{nazwa}.mp4"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(lista),
                        "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(wav),
                        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "30", "-pix_fmt", "yuv420p",
                        "-r", "12", "-c:a", "aac", "-b:a", "96k", "-shortest", "-movflags", "+faststart", str(mp4)], check=True)
        lista.unlink()
        print(f"{mp4.name}: {int(a // 60)}:{a % 60:04.1f}–{int(b // 60)}:{b % 60:04.1f} ({b - a:.1f} s), "
              f"{mp4.stat().st_size / 1e6:.1f} MB")
    wav.unlink()
    print(f"film {dur:.1f} s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
