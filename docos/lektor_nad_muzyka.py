r"""Lektor nad muzyką: o ile decybeli głos jest głośniejszy od muzyki i efektów tam, gdzie lektor mówi.

Reżyser 16.12.2026 o filmie o Buffecie: „poprzedni film miał za cicho lektora do muzyki”. Ucho nie mierzy szczytów,
tylko głośność w chwili mowy, więc pomiar idzie oknami 0,4 s (jak głośność chwilowa EBU R128) po ścieżkach przepuszczonych
przez filtr podobny do ważenia K (górnoprzepustowy 80 Hz + podbicie 4 dB od 1,5 kHz). Głośności ścieżek są te same co
w Studio i w zloz.py filmu: lektor LEKTOR_GLOSNOSC, muzyka MUZYKA, efekty EFEKTY.

Kwestie stoją tam, gdzie stawia je zloz.py: początek ujęcia (suma długości z rozpiski) + okno_kwestii.

  python3 -I docos/lektor_nad_muzyka.py output/<film>            → raport i kod wyjścia 1, gdy próg nie jest spełniony
  python3 -I docos/lektor_nad_muzyka.py output/<film> --cicho    → tylko jedna linia podsumowania

Progi (Podręcznik → Dźwięk, Kontrola): mediana różnicy w chwilach mowy co najmniej PROG_MEDIANA dB, a 10. centyl
(najgorsze chwile, zwykle głośne efekty i szczyty muzyki) co najmniej PROG_P10 dB.
"""
import json
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

SR = 16000
OKNO, KROK = 0.4, 0.1
PROG_MEDIANA = 16.0
PROG_P10 = 10.0
FILTR = "highpass=f=80,treble=g=4:f=1500"


def wczytaj(p):
    """Plik audio → mono 16 kHz po filtrze ważenia (float32)."""
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-af", FILTR, "-ac", "1", "-ar", str(SR),
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(out, dtype=np.float32)


def poziomy(x):
    """Poziom (dB) w oknach OKNO co KROK."""
    n, h = int(OKNO * SR), int(KROK * SR)
    if len(x) < n:
        x = np.pad(x, (0, n - len(x)))
    c = np.concatenate([[0.0], np.cumsum(x.astype(np.float64) ** 2)])
    st = np.arange(0, len(x) - n + 1, h)
    return 10 * np.log10((c[st + n] - c[st]) / n + 1e-12)


def zmierz(film):
    film = Path(film).resolve()
    sys.path.insert(0, str(film))
    import zloz  # noqa: E402  (ten sam film: dane, katalogi i głośności ścieżek)
    dz = Path(getattr(zloz, "DZWIEK", film / "dzwiek_en"))
    znajdz = lambda n: next((dz / f"{n}{e}" for e in (".m4a", ".wav") if (dz / f"{n}{e}").exists()), None)  # noqa: E731
    muz, efk = znajdz("muzyka"), znajdz("efekty")
    if muz is None:
        raise SystemExit(f"brak {dz}/muzyka.(m4a|wav)")
    m = wczytaj(muz) * zloz.MUZYKA
    tlo = m.copy()
    if efk is not None:
        e = wczytaj(efk) * zloz.EFEKTY
        tlo = tlo[:min(len(tlo), len(e))] + e[:min(len(tlo), len(e))]
    glos = np.zeros_like(tlo)
    kwestie, t = [], 0.0
    for _akt, _k, klucz, *rest in zloz.ujecia():
        snd = rest[-1]
        if zloz.kwestia(snd):
            wav = zloz.LEKTOR / f"{klucz}.wav"
            if not wav.exists():
                raise SystemExit(f"brak nagrania lektora: {wav}")
            s = t + zloz.okno_kwestii(snd, klucz in zloz.HAK)[0]
            v = wczytaj(wav) * zloz.LEKTOR_GLOSNOSC
            a = int(round(s * SR))
            v, a = v[max(0, -a):], max(0, a)   # głos może zacząć się przed pierwszą klatką filmu
            b = min(len(glos), a + len(v))
            if b > a:
                glos[a:b] += v[:b - a]
            kwestie.append((klucz, s, len(v) / SR))
        t += rest[2]
    lg, lt = poziomy(glos), poziomy(tlo)
    n = min(len(lg), len(lt))
    lg, lt = lg[:n], lt[:n]
    srodek = np.arange(n) * KROK + OKNO / 2
    mowa = lg > np.percentile(lg[lg > -100], 95) - 15  # chwile, w których lektor naprawdę mówi (nie oddech, nie cisza)
    roz = lg[mowa] - lt[mowa]
    na_kwestie = []
    for klucz, s, d in kwestie:
        w = mowa & (srodek >= s) & (srodek <= s + d)
        if w.any():
            na_kwestie.append((float(np.median(lg[w] - lt[w])), klucz, s))
    na_kwestie.sort()
    return {
        "film": film.name,
        "mediana": float(np.median(roz)), "p10": float(np.percentile(roz, 10)),
        "glos": float(np.median(lg[mowa])), "tlo_pod_glosem": float(np.median(lt[mowa])),
        "tlo_bez_glosu": float(np.median(lt[~mowa & (lt > -90)])) if (~mowa & (lt > -90)).any() else None,
        "najgorsze": na_kwestie[:6],
        "glosnosci": {"lektor": round(20 * np.log10(zloz.LEKTOR_GLOSNOSC), 2), "muzyka": zloz.MUZYKA, "efekty": zloz.EFEKTY},
    }


def main():
    r = zmierz(sys.argv[1])
    ok = r["mediana"] >= PROG_MEDIANA and r["p10"] >= PROG_P10
    linia = (f"{r['film']}: lektor nad muzyką i efektami w chwilach mowy — mediana {r['mediana']:.1f} dB "
             f"(próg {PROG_MEDIANA:.0f}), 10. centyl {r['p10']:.1f} dB (próg {PROG_P10:.0f}) → {'OK' if ok else 'ZA CICHO'}")
    print(linia)
    if "--cicho" not in sys.argv:
        print(f"  głos {r['glos']:.1f} dB, tło pod głosem {r['tlo_pod_glosem']:.1f} dB, tło bez głosu "
              f"{r['tlo_bez_glosu']:.1f} dB (poziomy względne, filtr ważenia)")
        print(f"  głośności ścieżek: {json.dumps(r['glosnosci'])}")
        print("  najsłabiej słyszalne kwestie (mediana różnicy, klucz, sekunda filmu):")
        for d, k, s in r["najgorsze"]:
            print(f"    {d:5.1f} dB  {k:<22} {int(s // 60)}:{s % 60:04.1f}")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
