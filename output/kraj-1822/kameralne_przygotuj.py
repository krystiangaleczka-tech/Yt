"""Nagrania składu kameralnego (kameralna.py): pobranie i pocięcie na pojedyncze nuty ze zmierzoną wysokością.

python3 kameralne_przygotuj.py pobierz   → ok. 5 GB do $KAMERALNE (domyślnie ~/kameralne, poza repo)
python3 kameralne_przygotuj.py potnij    → $KAMERALNE/gotowe: nuty (.npy, 48 kHz stereo) i spis.json

Skąd i na jakich warunkach (wszystko wolno użyć w filmie, który zarabia, bez podpisu):
  kontrabas  Karoryfer Meatbass, 1958 Otto Rubner, palcami i smyczkiem   CC0   github.com/sfzinstruments/karoryfer.meatbass
  miotełki   Karoryfer Swirly Drums, werbel miotełkami                   CC0   github.com/sfzinstruments/karoryfer.swirly-drums
  klawesyn, pianino  Versilian Community Sample Library (Zuckermann, Knight)  CC0   github.com/sgossner/VCSL
  skrzypce, altówka, wiolonczela solo  University of Iowa, Musical Instrument Samples  „may be downloaded and used for any projects, without restrictions”  theremin.music.uiowa.edu
"""
import json
import os
import re
import subprocess
import sys
import urllib.parse
from multiprocessing import Pool
from pathlib import Path

import numpy as np

from orkiestra import SR, przestroj, wczytaj

KAT = Path(os.environ.get("KAMERALNE", Path.home() / "kameralne"))
GIT = {"meatbass": ("sfzinstruments/karoryfer.meatbass", ["Samples/pizz", "Samples/arco", "LICENSE"]),
       "swirly": ("sfzinstruments/karoryfer.swirly-drums", ["Samples/snare_main", "Samples/snare_stir", "license"]),
       "VCSL": ("sgossner/VCSL", ["Chordophones/Zithers/Harpsichord, English/Sustains", "Chordophones/Zithers/Upright Piano, Knight/Sustains", "LICENSE"])}
IOWA = "https://theremin.music.uiowa.edu/"
NAZWY = {"c": 0, "d": 2, "e": 4, "f": 5, "g": 7, "a": 9, "b": 11}
nr = lambda s: 12 * (int(re.search(r"-?\d+$", s)[0]) + 1) + NAZWY[s[0].lower()] + ("#" in s) - (s[1:2] == "b")


def _iowa(a):
    adres, plik = a
    if not plik.with_suffix(".wav").exists():
        subprocess.run(["curl", "-sS", "-m", "90", "-A", "Mozilla/5.0", "-o", str(plik), adres], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(plik), "-ar", "48000", "-c:a", "pcm_s24le", str(plik.with_suffix(".wav"))], check=True)
        plik.unlink()


def pobierz():
    KAT.mkdir(parents=True, exist_ok=True)
    for k, (repo, co) in GIT.items():
        if not (KAT / k).exists():
            subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", f"https://github.com/{repo}", str(KAT / k)], check=True)
            subprocess.run(["git", "-C", str(KAT / k), "-c", "gc.auto=0", "checkout", "-q", "HEAD", "--", *co], check=True)
    (KAT / "iowa").mkdir(exist_ok=True)
    L = {}
    for i in ("cello", "viola", "violin"):
        s = subprocess.run(["curl", "-sSL", "-A", "Mozilla/5.0", f"{IOWA}MIS{i}2012.html"], capture_output=True, check=True).stdout.decode("utf8", "replace")
        for x in re.findall(r'href="([^"]+\.aif)"', s):
            b = re.sub(r"\s", "", x.split("/")[-1])
            if re.match(r"(Cello|Viola|Violin)\.(arco|pizz)\.", b) and re.search(r"\.(pp|mf)\.", b):
                L[IOWA + urllib.parse.quote(x)] = KAT / "iowa" / b
    with Pool(8) as p:
        p.map(_iowa, L.items(), 1)


def ton(x, sr, lo, hi):
    """Wysokość (MIDI z ułamkiem) z autokorelacji w zakresie lo…hi i pewność 0–1."""
    x = x[:int(0.5 * sr)] - x[:int(0.5 * sr)].mean()
    n = len(x)
    F = np.fft.rfft(x, 2 * n)
    r = np.fft.irfft(np.abs(F) ** 2)[:n]
    c = np.cumsum(np.r_[0, x**2])
    nsdf = 2 * r / (c[n - np.arange(n)] + c[-1] - c[np.arange(n)] + 1e-12)
    a, b = int(sr / (440 * 2 ** ((hi - 69) / 12))), min(n - 2, int(sr / (440 * 2 ** ((lo - 69) / 12))) + 1)
    naj = nsdf[a:b].max()
    L = [j for j in range(1, b - a - 1) if nsdf[a + j] > 0.88 * naj and nsdf[a + j] >= max(nsdf[a + j - 1], nsdf[a + j + 1])]
    if not L or naj <= 0:
        return 0.0, 0.0
    i = a + L[0]
    y0, y1, y2 = nsdf[i - 1:i + 2]
    i = i + 0.5 * (y0 - y2) / (y0 - 2 * y1 + y2 - 1e-12)
    return 69 + 12 * np.log2(sr / i / 440), float(naj)


def nuta(a, sr, dluga):
    """Początek nuty (połowa narastania) i poziom; wynik 48 kHz od 10 ms przed początkiem."""
    m = np.abs(a).mean(1)
    k = sr // 400
    e = np.sqrt((m[:len(m) // k * k].reshape(-1, k) ** 2).mean(1))
    sz = e[:int(1.2 * 400)].max()
    p = int(np.argmax(e > sz * (0.20 if dluga else 0.30))) * k
    a = a[max(0, p - int(0.010 * sr)):]
    return a if sr == SR else przestroj(np.pad(a, ((1, 4), (0, 0))), sr / SR, 10**9)


def _plik(z):
    """Jeden plik źródłowy → [(instrument, wysokość, warstwa, dźwięk, pewność, spodziewana)]."""
    ins, p, lo, hi, w = z
    dluga = ins in ("ska", "ala", "wca", "kba")
    a, sr = wczytaj(p)
    if p.name.startswith("Viola"):  # pliki altówki mają w nagłówku 44,1 kHz, a nagrano je w 96 kHz (bez tego grają 13,5 półtonu za nisko)
        sr = round(sr * 96000 / 44100)
    wy = []
    if "iowa" in str(p):  # kilkanaście nut po kolei, między nimi cisza
        m = np.abs(a).mean(1)
        k = sr // 50
        e = np.sqrt((m[:len(m) // k * k].reshape(-1, k) ** 2).mean(1))
        on = np.nonzero(e > max(np.sort(e)[-len(e) // 400 - 4] * (0.15 if dluga else 0.08), 3 * np.median(e) if not dluga else 0))[0]
        gr = np.split(on, np.nonzero(np.diff(on) > 60)[0] + 1)
        cz = [(max(0, g[0] * k - sr // 10), g[-1] * k + sr) for g in gr if len(g) > (30 if dluga else 1)]
    else:
        cz = [(0, len(a))]
    for i, (x, y) in enumerate(cz):
        n = nuta(a[x:y], sr, dluga)[:int((6.0 if dluga or ins in ("kl", "kll", "pi") else 3.0) * SR)]
        if len(n) < 0.2 * SR:
            continue
        mm, pew = ton(n[int(0.06 * SR):].mean(1), SR, lo - 1.5, hi + 1.5)
        wy.append((ins, mm, w, n.astype(np.float32), pew, lo if lo == hi else None))
    return wy


def potnij():
    Z = []
    for p in sorted((KAT / "iowa").glob("*.wav")):
        c = p.name.split(".")
        ins = {"Violin": "sk", "Viola": "al", "Cello": "wc"}[c[0]] + {"arco": "a", "pizz": "p"}[c[1]]
        g = re.fullmatch(r"([A-G]b?\d)([A-G]b?\d)?", c[4])
        if ("mono" in p.name and p.with_name(p.name.replace("mono", "stereo")).exists()) or not g:
            continue
        Z.append((ins, p, nr(g[1]), nr(g[2] or g[1]), 1 if "mf" in c else 0))
    for p in sorted((KAT / "meatbass/Samples/pizz").glob("*_rr?.wav")):
        g = re.fullmatch(r"([a-g]b?#?\d)_vl(\d)_rr\d", p.stem)
        if g:
            Z.append(("kbp", p, nr(g[1]), nr(g[1]), int(g[2]) - 1))
    for p in sorted((KAT / "meatbass/Samples/arco").glob("*_vl[1-3]_*.wav")):
        g = re.match(r"([a-g]b?#?\d)_vl(\d)", p.stem)
        Z.append(("kba", p, nr(g[1]), nr(g[1]), int(g[2]) - 1))
    for ins, k in (("kl", "Normal"), ("kll", "Lute")):
        for p in sorted((KAT / "VCSL/Chordophones/Zithers/Harpsichord, English/Sustains" / k).glob("*.wav")):
            m = nr(p.stem.split("_")[-2]) + 12  # paczka liczy oktawy o jedną niżej
            Z.append((ins, p, m, m, 0))
    for p in sorted((KAT / "VCSL/Chordophones/Zithers/Upright Piano, Knight/Sustains").glob("*.wav")):
        m = nr(p.stem.split("_")[-1]) + 12
        Z.append(("pi", p, m, m, int("vl2" in p.stem)))
    G = KAT / "gotowe"
    G.mkdir(exist_ok=True)
    spis, zle = {}, []
    with Pool(4) as po:
        for L in po.imap(_plik, Z, 2):
            for ins, m, w, d, pew, sp in L:
                if pew < 0.6 or (sp is not None and abs(m - sp) > 0.6):
                    zle.append((ins, round(m, 2), sp, round(pew, 2)))
                    if sp is None or ins in ("skp", "alp", "wcp"):
                        continue
                    m = sp  # wysokość z nazwy, gdy pomiar niepewny (skrajne struny)
                S = spis.setdefault(ins, [])
                pl = f"{ins}_{len(S):03d}.npy"
                np.save(G / pl, d)
                okno = d[:int((1.2 if ins in ("ska", "ala", "wca", "kba") else 0.25) * SR)]
                S.append(dict(plik=pl, m=round(float(m), 3), w=w, rms=float(np.sqrt((okno**2).mean()))))
    (G / "spis.json").write_text(json.dumps(spis))
    for k, S in spis.items():
        M = sorted({round(s["m"]) for s in S})
        print(f"{k}: {len(S)} nut, {M[0]}–{M[-1]}, największa dziura {max(b - a for a, b in zip(M, M[1:]))} półt.; rozstrojenie mediana {np.median([abs(s['m'] - round(s['m'])) for s in S]):.2f}")
    print(len(zle), "odrzuconych albo niepewnych:", zle[:40])


if __name__ == "__main__":
    {"pobierz": pobierz, "potnij": potnij}[sys.argv[1]]()
