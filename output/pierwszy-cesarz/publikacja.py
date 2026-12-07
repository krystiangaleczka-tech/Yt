"""Materiały do publikacji wersji angielskiej na YouTube, liczone z rozpiski — rozdziały i napisy zgadzają się
z filmem z renderu końcowego (pc/renderuj_en.bat, FILM=1: ujęcia na siatce 24 kl./s).

  JEZYK=en python3 output/pierwszy-cesarz/publikacja.py   → output/pierwszy-cesarz/publikacja/
      opis_en.txt    opis filmu z rozdziałami (akty) — do wklejenia w YouTube Studio
      napisy_en.srt  napisy angielskie z nagrań lektora (czas kwestii jak w filmie)

Uruchom ponownie po każdej zmianie długości ujęć albo lektora, zanim wkleisz opis i wgrasz napisy.
Tytuły, tagi, przypięty komentarz i ustawienia: publikacja/PUBLIKACJA.md.
"""
import math
import os
import sys
from pathlib import Path

os.environ.setdefault("JEZYK", "en")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/pierwszy-cesarz/ujecia"))
from dane import AKTY, kwestia, nagranie, okno_kwestii, ujecia  # noqa: E402
from kwestie_en import ETYKIETY  # noqa: E402

FPS = 24
OUT = HERE / "publikacja"
ROZDZIAL_1 = "The Hostage"  # akt 1 nie ma kurtyny z tytułem (film otwiera teatr)

OPIS = """\
A boy born as a hostage in an enemy city grew up to swallow six kingdoms, burn books, chase immortality, and probably give China its name. This is the story of Qin Shi Huang, the First Emperor, told in paper theatre.

At thirteen, Zheng became King of Qin while a merchant ruled in his place. Twenty-six years later he ruled all of China: one script, one coin, one measure, a Great Wall in the north and a clay army under Mount Li. Then he tried to defeat his last enemy, death itself, and his dynasty fell just fifteen years after his triumph.

CHAPTERS
{rozdzialy}

SOURCES
• Sima Qian, Records of the Grand Historian (Shiji), ch. 6 "Basic Annals of the First Emperor of Qin"; ch. 85 (Lü Buwei), ch. 86 (Jing Ke), ch. 87 (Li Si), ch. 88 (Meng Tian), ch. 29 (Zhengguo Canal), ch. 68 (Lord Shang)
• English translation: Burton Watson, Records of the Grand Historian: Qin Dynasty (Columbia University Press, 1993)
• The Terracotta Army: Emperor Qinshihuang's Mausoleum Site Museum, Xi'an
Where the chronicles report legends (the mercury rivers, the immortality pills), the narration says so.

HOW THIS VIDEO WAS MADE
Every set, puppet and camera move in this paper theatre is drawn and animated in code. Music and sound effects are synthesized in code. Narration: my own voice, partly recorded and partly an AI clone of my voice.

#QinShiHuang #AncientChina #History
"""


def siatka(t):
    """Czas na siatce klatek filmu (render końcowy FILM=1: ujęcie zaczyna się na klatce najbliższej startowi)."""
    return math.floor(t * FPS + 0.5) / FPS


def mmss(t):
    t = int(t)
    return f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def srt_czas(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def kawalki(txt, maks=84):
    """Kwestia na kawałki po najwyżej dwa wiersze (ok. 42 znaki), cięte na granicy słów, najchętniej po przecinku."""
    k = max(1, math.ceil(len(txt) / maks))
    if k == 1:
        return [txt]
    slowa, out, cur = txt.split(), [], ""
    cel = len(txt) / k
    for i, w in enumerate(slowa):
        cur = f"{cur} {w}".strip()
        reszta = len(slowa) - i - 1
        if reszta and len(out) < k - 1 and (len(cur) >= cel or (len(cur) >= cel * 0.7 and w[-1] in ",;:")):
            out.append(cur)
            cur = ""
    out.append(cur) if cur else None
    return out


def dwa_wiersze(txt, maks=42):
    if len(txt) <= maks:
        return txt
    slowa = txt.split()
    best = min(range(1, len(slowa)), key=lambda i: abs(len(" ".join(slowa[:i])) - len(" ".join(slowa[i:]))))
    return " ".join(slowa[:best]) + "\n" + " ".join(slowa[best:])


def main():
    OUT.mkdir(exist_ok=True)
    UJ = ujecia()
    starty, t = [], 0.0
    for u in UJ:
        starty.append(siatka(t))
        t += u[5]
    dlugosc = siatka(t)

    rozdzialy = []
    for n, tytul, _, _ in AKTY:
        i = next(j for j, u in enumerate(UJ) if u[0] == n)
        nazwa = ETYKIETY.get(f"Akt {n} · {tytul}", "").split(" · ")[-1] or ROZDZIAL_1
        rozdzialy.append(f"{mmss(math.floor(starty[i]))} {nazwa}")
    (OUT / "opis_en.txt").write_text(OPIS.format(rozdzialy="\n".join(rozdzialy)), encoding="utf-8")

    cues, szacunek = [], []
    for u, s in zip(UJ, starty):
        txt = kwestia(u[7])
        if not txt:
            continue
        if not nagranie(u[7]):
            szacunek.append(u[2])
        start, dl = okno_kwestii(u[7])
        czesci = kawalki(txt)
        t0, razem = s + start, sum(len(c) for c in czesci)
        for c in czesci:
            t1 = t0 + dl * len(c) / razem
            cues.append((t0, t1, dwa_wiersze(c)))
            t0 = t1
    (OUT / "napisy_en.srt").write_text(
        "\n".join(f"{n}\n{srt_czas(a)} --> {srt_czas(b)}\n{txt}\n" for n, (a, b, txt) in enumerate(cues, 1)),
        encoding="utf-8")

    print(f"film {mmss(dlugosc)} ({dlugosc:.1f} s), {len(UJ)} ujęć; rozdziały:")
    print("  " + "\n  ".join(rozdzialy))
    print(f"napisy: {len(cues)} wpisów z {sum(1 for u in UJ if kwestia(u[7]))} kwestii → {OUT / 'napisy_en.srt'}")
    if szacunek:
        print("UWAGA: kwestie bez nagrania (czas napisu szacowany):", ", ".join(szacunek))


if __name__ == "__main__":
    main()
