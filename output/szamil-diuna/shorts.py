"""Shortsy z „The Imam Who Fought Russia for 25 Years — and Ended Up in Dune” (EN): pion 1080 × 1920 złożony z klipów
renderu końcowego (nic nie rysuje się od nowa). Wzór: output/bonnie-i-clyde/shorts.py (gałąź bonnie-i-clyde) — ten sam
układ, przestawiony na render 1080p bez wypalonych napisów.

  python3 -I output/szamil-diuna/shorts.py skok               → output/szamil-diuna/shorts/skok.mp4
  python3 -I output/szamil-diuna/shorts.py skok --proba 3 25  → same klatki PNG w tych sekundach Shortsa
                                                                (build/shorts_proba/, układ)
  python3 -I output/szamil-diuna/shorts.py skok --plan        → tylko plan części, napisy i czasy

Źródło: render końcowy filmu (build/imam-diuna-1080p.mp4) nie leży już na dysku, ale są jego klipy
(build/klipy_1080p, FILM=1: wspólna siatka czasu filmu) i ścieżki, z których zloz.py go złożył (lektor_en/, muzyka.wav
i efekty.wav w dzwiek_en/). Shorts bierze obraz prosto z klipów, a dźwięk miesza tak samo jak zloz.py (muzyka 0,8,
efekty 1,0, lektor 1,0, suma bez normalizacji, ogranicznik 0,95) — obraz i miks są te same co w filmie.

Lektor ze ścieżek pozwala wziąć z kwestii jedno pełne zdanie (`glos`: klucz → (od, do, przesunięcie) w sekundach
nagrania) i napisać tylko jego (`tekst`), a `lektor` kładzie kawałek nagrania jednego ujęcia na obraz innego (klucz ujęcia
→ (klucz nagrania, od, do, sekunda ujęcia)) — kiedy obraz ujęcia, z którego pochodzi kwestia, nie pokazuje jej treści.
`plansza` (tekst, sekunda ujęcia, x, y) wpuszcza w pas papierową tabliczkę na nitkach, jak zawieszki filmu.

Koniec: twarde cięcie pod pętlę (`kurtyna=()`, 0,12 s wyciszenia) albo kurtyna (`kurtyna`: „start” — uchylona do
szczeliny `szpara` w pierwszej klatce, rozsuwa się w 0,35 s; „koniec” — zasuwa się do tej samej szczeliny, szelest).
Shorts „skok” w wersji 2 ma twarde cięcie (ocena Gemini 2.12.2026: kurtyna wchodziła powoli, bez domknięcia).

Układ: u góry zaczepka na papierowej zawieszce jak w filmie; pośrodku pas filmu: wycinek 1412 × 1080 z kadru
1920 × 1080 (pełna wysokość sceny, lalki stoją na samym dole). Kadr jedzie za akcją według `kadr` (środek wycinka jako
ułamek szerokości, czas od początku ujęcia), a na cięciach przeskakuje. Pod pasem duże napisy w stylu tabliczek filmu,
zgrane z pauzami w nagraniach lektora. Tło to ten sam kadr, rozmyty i ciemny. Czasy ujęć i kwestii pochodzą z rozpiski
(dane.py, tak samo jak w zloz.py).
"""
import math
import os
import subprocess
import sys
import wave
from itertools import combinations
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

os.environ["JEZYK"] = "en"
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "docs/filmy/szamil-diuna/ujecia"))
sys.path.insert(0, str(ROOT / "output/pierwszy-cesarz"))  # silnik teatru: zestaw.py (kurtyna, papier, czcionka)
sys.path.insert(0, str(HERE))
from dane import HAK, kwestia, okno_kwestii, ujecia  # noqa: E402
import zestaw as Z  # noqa: E402
from papier import ease  # noqa: E402

KLIPY = HERE / "build/klipy_1080p"
DZWIEK = HERE / "dzwiek_en"
LEKTOR = HERE / "lektor_en"
OUT = HERE / "shorts"
PROBA = HERE / "build/shorts_proba"
FPS = 24
SR = 44100  # muzyka.wav, efekty.wav i nagrania lektora: 44,1 kHz mono
SW, SH = 1920, 1080  # kadr renderu końcowego (render.py: ROZDZIELCZOSC=1080 → Q = 1,5)
Q = SH / 720  # kadr renderu na kadr wzorcowy 1280 × 720
W, H = 1080, 1920
BAND_Y = 450
BAND_H = 826  # wysokość pasa na ekranie (jak w Shortsach „Pierwszego cesarza”, „Syna słońca” i „Bonnie and Clyde”)
CH = SH  # wycinek pasa: pełna wysokość kadru (film nie ma wypalonych napisów)
CW = CH * W / BAND_H  # 1412
CAP_Y = BAND_Y + BAND_H + 40  # górna krawędź napisu
CAP_W = 820  # szerokość tekstu napisu (prawy brzeg z dala od przycisków Shortsa)
FONT = (Z.FONT_PL, Z.PL_IDX)  # Baskerville SemiBold na macOS, jak tabliczki w filmie
MUZYKA, EFEKTY, GLOS = 0.8, 1.0, 1.0  # jak zloz.py i montaż w Studio (prj_738d7663d85e4b2d)
KURTYNA_ZYSK = 1.0  # synteza kurtyny (efekty.kurtyna_nowa) jak w efekty.py

# czesci: kawałki filmu (od ujęcia, do ujęcia włącznie) sklejone jeden za drugim; od_w / do_w = sekunda w pierwszym /
# ostatnim ujęciu części. Cięcia w pauzach lektora (odcinki mowy zmierzone w lektor_en/*.wav 2.12.2026). Każdy Shorts
# ≤ 60 s (reżyser 24.11: „przecież to na YT”).
SHORTS = {
    # 1. Skok z wieży w Gimrach (1832), wersja 2 (2.12.2026, po ocenie Gemini, ChatGPT i reżysera: „nudny”). Liniowo, bez
    # dublowania skoku: śmierć Ghaziego i bagnety pod drzwiami → skok → ucieczka z raną (koza „SHH!”) → most do Diuny
    # („A century later, that war turned up in a novel”, robak z Diuny) → nagrane pytanie filmu „So what is a war fought
    # in the snow doing on a desert planet?” na obrazie, w którym pustynia zapada się w śnieżne góry, a fremen marznie
    # („BRRR!”, maszynista ściąga go hakiem) → plansza DUNE → twarde cięcie pod pętlę (bez kurtyny). 30 s.
    # Wersja 1 (45 s, zimne otwarcie od skoku, Gimry, przedstawienie, kurtyna) jest w karcie Shortsa.
    "skok": dict(
        czesci=[
            # z kwestii tylko drugie zdanie (nagranie od pauzy 3,70–4,38 s); papacha spada z okna na „killed” (ok. 6,1 s)
            dict(od="wieza", do="wieza", od_w=4.6, do_w=9.3,
                 glos={"wieza": (4.05, None, 0.0)},
                 tekst={"wieza": "Ghazi Muhammad was killed, and soldiers with bayonets waited at the door."}),
            dict(od="skok", do="skok", do_w=6.9),  # mowa do 6,39 s, potem żołnierze z „?!” i Szamil biegnie w wąwóz
            # ujęcie kończy scenę filmu ściemnieniem (render.CIEMNO = 0,35 s) → najpóźniej 7,75 s; „SHH!” od ok. 7 s
            dict(od="rana", do="rana", od_w=0.5, do_w=7.75),
            # początek sceny zapala się z ciemności → od 0,15 s; robak z Diuny ok. 1–4,5 s; tylko pierwsze zdanie
            # (nagranie do pauzy 3,35–3,98 s)
            dict(od="arrakis", do="arrakis", od_w=0.15, do_w=4.2,
                 glos={"arrakis": (0.0, 3.5, 0.0)},
                 tekst={"arrakis": "A century later, that war turned up in a novel."}),
            # „zamiana”: 2 s wydmy zapadają się, 2,5 s wyrastają śnieżne góry, ok. 5,3 s „BRRR!”, ok. 8,2 s hak ściąga
            # fremena (8,8–9,0 s, potem pusta scena). Na ten obraz pytanie z ujęcia „pytanie” (nagranie 0–3,25 s) od 2,6 s — „a war fought in the snow”
            # na śnieżnych górach, a „desert planet” na zmarzniętym fremenie; własna kwestia „zamiany” odpowiada na
            # pytanie, więc jej tu nie ma. Plansza DUNE zjeżdża na „desert planet”.
            dict(od="zamiana", do="zamiana", od_w=2.0, do_w=9.05,
                 lektor={"zamiana": ("pytanie", 0.0, 3.25, 2.6)},
                 tekst={"zamiana": "So what is a war fought in the snow doing on a desert planet?"},
                 plansza=("DUNE", 4.9, 760, 150)),
        ],
        kurtyna=(),
        podzial={"wieza": ["Ghazi Muhammad was killed,", "and soldiers with bayonets waited at the door."],
                 "rana": ["He escaped into the gorge", "with a bayonet wound through his chest,",
                          "and hid in the mountains until he could fight again."]},
        tytul=["HE JUMPED BAYONETS", "AND LANDED IN DUNE?"],
        kadr={
            "wieza": [(0, .55)],  # wieża 0,37, szereg żołnierzy do prawej krawędzi
            "skok": [(0, .58)],  # wieża po lewej, żołnierze pośrodku, Szamil ląduje po prawej (ok. 0,70)
            "rana": [(0, .40), (1.2, .45), (3.2, .632)],  # Szamil idzie od żołnierzy do szałasu po prawej, koza „SHH!”
            "arrakis": [(0, .45)],  # robak 0,18, fremeni 0,40 i 0,62
            "zamiana": [(0, .48)],  # fremen 0,42, auł z prawej
        }),
}


# ---------- czas ----------

def siatka(t):
    return math.floor(t * FPS + 0.5) / FPS


def plan(cfg):
    """Części Shortsa, każda to lista ujęć: (klucz, start w filmie, koniec w filmie, tekst kwestii, start i długość
    kwestii w ujęciu) — tak jak zloz.py kładzie lektora (w haku krótszy oddech)."""
    t, wszystkie = 0.0, []
    for u in ujecia():
        a, t = siatka(t), t + u[5]
        vs, vl = okno_kwestii(u[7], u[2] in HAK)
        wszystkie.append((u[2], a, siatka(t), kwestia(u[7]), vs, vl))
    klucze = [w[0] for w in wszystkie]
    return [(wszystkie[klucze.index(c["od"]):klucze.index(c["do"]) + 1], c) for c in cfg["czesci"]]


def sciezka_kadru(cfg, uj, k0, n):
    """Środek wycinka (ułamek szerokości kadru) dla każdej klatki: łamana przez punkty `kadr`, wygładzona w obrębie
    ujęcia."""
    c = np.full(n, np.nan)
    half = CW / SW / 2
    for key, a, b, *_ in uj:
        i0, i1 = max(0, round(a * FPS) - k0), min(n, round(b * FPS) - k0)
        if i1 <= i0:
            continue
        pts = cfg["kadr"][key]
        tt = (np.arange(i0, i1) + k0) / FPS - a
        seg = np.interp(tt, [p[0] for p in pts], [p[1] for p in pts])
        sig = 0.35 * FPS  # wygładzenie: ruszenie i hamowanie kamery zamiast szarpnięć na punktach
        r = int(3 * sig)
        g = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2)
        seg = np.convolve(np.pad(seg, r, mode="edge"), g / g.sum(), mode="valid")
        c[i0:i1] = np.clip(seg, half, 1 - half)
    ok = np.flatnonzero(~np.isnan(c))
    return np.interp(np.arange(n), ok, c[ok])


def wczytaj(p):
    with wave.open(str(p)) as w:
        assert w.getframerate() == SR and w.getsampwidth() == 2, f"{p}: oczekiwano 44,1 kHz, 16 bitów"
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return x.reshape(-1, w.getnchannels()).mean(1)


def mowa(key):
    """Nagranie lektora: (środki pauz, odcinki mowy) w s od początku nagrania; pauza = cisza co najmniej 0,15 s."""
    x = wczytaj(LEKTOR / f"{key}.wav") * 32768
    hop = SR // 100
    rms = np.sqrt(np.convolve(x ** 2, np.ones(hop * 2) / (hop * 2), mode="same")[::hop])
    glos = rms >= 0.08 * np.percentile(rms, 95)
    odc, i = [], 0
    while i < len(glos):  # odcinki mowy, sklejone przez przerwy krótsze niż 0,15 s
        if glos[i]:
            j = i
            while j < len(glos) and (glos[j] or glos[j:j + 15].any()):
                j += 1
            odc.append((i / 100, j / 100))
            i = j
        else:
            i += 1
    return [(a[1] + b[0]) / 2 for a, b in zip(odc, odc[1:])], odc


def czas_w_mowie(odc, frac):
    """Moment, w którym pada ułamek `frac` tekstu: tekst rozłożony równo na sam czas mowy, bez pauz."""
    cel = frac * sum(b - a for a, b in odc)
    for a, b in odc:
        if cel <= b - a:
            return a + cel
        cel -= b - a
    return odc[-1][1]


def kwestie(uj, c):
    """Kwestie części: (klucz nagrania, tekst, start nagrania w czasie filmu, od, do w nagraniu). `glos` bierze
    z nagrania kawałek (od, do) przesunięty o tyle sekund; `tekst` to jego napis. `lektor` kładzie na obraz ujęcia
    kawałek nagrania innego ujęcia: klucz ujęcia → (klucz nagrania, od, do, sekunda ujęcia, w której pada „od”)."""
    out = []
    for key, a, b, txt, vs, vl in uj:
        if key in c.get("lektor", {}):
            rec, w0, w1, kiedy = c["lektor"][key]
            out.append((rec, c["tekst"][key], a + kiedy - w0, w0, w1))
            continue
        if not txt:
            continue
        w0, w1, przes = c.get("glos", {}).get(key, (0.0, None, 0.0))
        w1 = vl if w1 is None else min(w1, vl)
        out.append((key, c.get("tekst", {}).get(key, txt), a + vs + przes, w0, w1))
    return out


# ---------- napisy ----------

def font(size):
    return ImageFont.truetype(FONT[0], size, index=FONT[1])


def zawin(txt, f, maks):
    lines, cur = [], ""
    for w in txt.split():
        nxt = f"{cur} {w}".strip()
        if cur and f.getlength(nxt) > maks:
            lines.append(cur)
            cur = w
        else:
            cur = nxt
    return lines + [cur]


SLABE = {"a", "an", "the", "of", "to", "and", "so", "his", "her", "its", "their", "that", "was", "were", "which", "with",
         "in", "on", "at", "by", "for", "from", "who", "he", "she", "it", "had", "could", "would", "two", "one", "every"}
ZDANIE = {"that", "because", "so", "and", "but", "while", "when", "which", "who", "before", "after", "until"}  # cięcie przed nimi


def kawalki(txt, f):
    """Kwestia na kawałki po najwyżej dwa wiersze: najmniej kawałków, cięcie najchętniej po przecinku,
    nigdy po słowie, które ciągnie zdanie dalej („so | long”, „the | king”), długości możliwie równe."""
    slowa = txt.split()
    if len(zawin(txt, f, CAP_W)) <= 2:
        return [txt]
    best = None
    for k in range(2, 8):
        for cuts in combinations(range(1, len(slowa)), k - 1):
            czesci = [" ".join(slowa[a:b]) for a, b in zip((0,) + cuts, cuts + (len(slowa),))]
            if any(len(zawin(c, f, CAP_W)) > 2 for c in czesci):
                continue
            kara = sum(0 if slowa[c - 1][-1] in ",;:." else 5 if slowa[c - 1].lower() in SLABE
                       else 1 if slowa[c].lower() in ZDANIE else 3 for c in cuts)
            sr = len(txt) / k
            koszt = kara + 1.5 * sum(abs(len(c) - sr) for c in czesci) / len(txt) + 0.5 * (k - 2)
            if best is None or koszt < best[0]:
                best = (koszt, czesci)
        if best and k >= 3:
            break
    return best[1]


def wpisy(kw, podzial=None):
    """Napisy części: (od, do, tekst) w czasie filmu; granice kawałków dociągnięte do pauz lektora, napis zostaje
    0,35 s po kwestii (jak w filmie). `podzial` (klucz → kawałki) podmienia podział automatyczny."""
    f, out = font(CAP_SIZE), []
    for key, txt, t0, w0, w1 in kw:
        czesci = (podzial or {}).get(key) or kawalki(txt, f)
        assert " ".join(czesci) == txt, f"{key}: podział napisu nie składa się w kwestię"
        p, odc = mowa(key)
        odc = [(max(a, w0), min(b, w1)) for a, b in odc if b > w0 and a < w1]
        p = [q for q in p if w0 < q < w1]
        razem = sum(len(c) for c in czesci)

        def granica(fr):
            g = czas_w_mowie(odc, fr)
            blisko = [q for q in p if abs(q - g) < 0.8]
            return min(blisko, key=lambda q: abs(q - g)) if blisko else g

        granice, acc = [max(w0, odc[0][0] - 0.05)], 0
        for c in czesci[:-1]:
            acc += len(c)
            granice.append(granica(acc / razem))
        granice.append(odc[-1][1] + 0.35)
        for c, g0, g1 in zip(czesci, granice, granice[1:]):
            out.append((t0 + g0, t0 + g1, c))
    return out


CAP_SIZE = 50


def wiersze(txt, f):
    """Dwa wiersze możliwie równe zamiast zachłannego zawijania („Then, the story goes, Shamil | jumped.” zostawiało
    jedno słowo w drugim wierszu): najkrótszy dłuższy wiersz, chętnie po przecinku, nigdy po słowie, które ciągnie
    zdanie dalej („with a | bayonet”)."""
    lines = zawin(txt, f, CAP_W)
    if len(lines) != 2:
        return lines
    slowa, best = txt.split(), None
    for i in range(1, len(slowa)):
        a, b = " ".join(slowa[:i]), " ".join(slowa[i:])
        szer = max(f.getlength(a), f.getlength(b))
        if szer > CAP_W:
            continue
        koszt = szer - (90 if slowa[i - 1][-1] in ",;:." else 0) + (140 if slowa[i - 1].lower() in SLABE else 0)
        if best is None or koszt < best[0]:
            best = (koszt, [a, b])
    return best[1] if best else lines


def obraz_napisu(txt):
    """Napis jak tabliczki filmu (pasek kremowego papieru, ciemny tekst), tylko większy."""
    f = font(CAP_SIZE)
    lines = wiersze(txt, f)
    lh, pad = 64, 22
    tw = max(f.getlength(ln) for ln in lines)
    bw, bh = int(tw + 2 * 30), int(lh * len(lines) + 2 * pad)
    im = Image.new("RGBA", (W, bh + 12), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (W - bw) // 2
    d.rounded_rectangle([x0 + 5, 7, x0 + bw + 5, bh + 7], 8, fill=(20, 12, 8, 110))
    d.rounded_rectangle([x0, 0, x0 + bw, bh], 8, fill=(238, 224, 192, 242))
    for n, ln in enumerate(lines):
        d.text((W / 2, pad + lh * n + lh / 2 - 2), ln, font=f, fill=(44, 28, 22, 255), anchor="mm")
    return im


def obraz_tytulu(lines, size=74):
    """Zaczepka na papierowej zawieszce z filmu (zestaw.stack: ten sam papier i ta sama czcionka co tabliczki)."""
    f = font(size * 2)
    tw = max(f.getlength(ln) for ln in lines) / 2
    w, lh = int(tw + 96), size * 1.22
    h = int(lh * len(lines) + 56)
    parts = [(Z.poly([(4, 4), (w - 4, 4), (w - 4, h - 4), (4, h - 4)]), (240, 226, 194),
              dict(kind="gladki", edge=4, contrast=1.3))]
    for n, ln in enumerate(lines):
        parts.append((Z.glyphs(ln, size, FONT[0], FONT[1], (w / 2, 28 + lh * n + lh / 2 + 2), "mm"), (48, 30, 24),
                      dict(kind="gladki", rough=0.5)))
    tag = Z.stack(w, h, parts, seed=len(lines[0])).rotate(-1.5, resample=Image.BICUBIC, expand=True)
    assert tag.width <= W - 40, f"zaczepka za szeroka: {tag.width} px"
    im = Image.new("RGBA", (W, tag.height + 40), (0, 0, 0, 0))
    cien = Image.new("RGBA", tag.size, (20, 12, 8, 0))
    cien.putalpha(tag.getchannel("A").point(lambda v: v * 0.55))
    x = (W - tag.width) // 2
    im.alpha_composite(cien.filter(ImageFilter.GaussianBlur(6)), (x + 6, 14))
    im.alpha_composite(tag, (x, 4))
    return im


def obraz_planszy(txt, size=150):
    """Plansza na papierowej zawieszce z dwiema nitkami w górę (jak zawieszki filmu), do wpuszczenia w pas."""
    f = font(size * 2)
    w, h = int(f.getlength(txt) / 2 + 110), int(size * 1.25 + 50)
    parts = [(Z.poly([(4, 4), (w - 4, 4), (w - 4, h - 4), (4, h - 4)]), (240, 226, 194),
              dict(kind="gladki", edge=4, contrast=1.3)),
             (Z.glyphs(txt, size, FONT[0], FONT[1], (w / 2, h / 2 + 4), "mm"), (48, 30, 24), dict(kind="gladki", rough=0.5))]
    tag = Z.stack(w, h, parts, seed=7)
    nit = 900  # nitki sięgają ponad górny brzeg pasa
    im = Image.new("RGBA", (w + 30, h + nit + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for x in (w * 0.2, w * 0.8):
        d.line([(x, 0), (x, nit + 8)], fill=(60, 50, 40, 230), width=3)
    cien = Image.new("RGBA", tag.size, (20, 12, 8, 0))
    cien.putalpha(tag.getchannel("A").point(lambda v: v * 0.5))
    im.alpha_composite(cien.filter(ImageFilter.GaussianBlur(8)), (14, nit + 16))
    im.alpha_composite(tag, (0, nit))
    return im, nit


def plansza_na_pasie(band, pl, t, x, y):
    """Plansza zjeżdża z góry w 0,45 s z lekkim odbiciem i kołysze się; (x, y) to środek planszy w pasie."""
    im, nit = pl
    if t < 0:
        return band
    u = min(1.0, t / 0.45)
    odb = 1 + 2.7 * (u - 1) ** 3 + 1.7 * (u - 1) ** 2  # ease-out z przestrzeleniem ok. 10 %
    dy = (1 - odb) * (y + im.height - nit)
    kat = 1.2 * math.sin(t * 2.4) * math.exp(-t * 0.6) - 1.0
    r = im.rotate(kat, resample=Image.BICUBIC, center=(im.width / 2, 0))
    band = band.copy()
    band.alpha_composite(r, (round(x - im.width / 2), round(y - nit - (im.height - nit) / 2 - dy)))
    return band


def cien_pasa():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([0, BAND_Y + 6, W, BAND_Y + BAND_H + 16], fill=(0, 0, 0, 170))
    return im.filter(ImageFilter.GaussianBlur(14))


# ---------- obraz z klipów ----------

def klipy_filmu():
    """Klipy ujęć z pierwszą klatką każdego na siatce filmu (liczby klatek z klipów, jak zloz.py)."""
    out, k = [], 0
    for akt, nr, klucz, *_ in ujecia():
        p = KLIPY / f"d{akt:02d}_{nr:02d}.mp4"
        n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                                "stream=nb_read_packets", "-of", "csv=p=0", str(p)],
                               capture_output=True, text=True, check=True).stdout.strip())
        out.append((klucz, p, k, n))
        k += n
    return out


def klatki_z_filmu(klipy, k0, n):
    """Kolejne klatki filmu od klatki k0 (RGB, 1920 × 1080) — przez granice klipów."""
    rozmiar = SW * SH * 3
    k, koniec = k0, k0 + n
    for _klucz, p, a, dl in klipy:
        if k >= koniec:
            break
        if not a <= k < a + dl:
            continue
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(p), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                               stdout=subprocess.PIPE)
        for j in range(dl):
            buf = dec.stdout.read(rozmiar)
            if len(buf) < rozmiar:
                raise SystemExit(f"{p.name}: za mało klatek ({j} z {dl})")
            if a + j >= k and k < koniec:
                yield buf
                k += 1
        dec.stdout.close()
        dec.wait()
    if k < koniec:
        raise SystemExit(f"za mało klatek w klipach: {k - k0} z {n}")


def klatka(src, c):
    x0 = c * SW - CW / 2
    band = src.resize((W, BAND_H), Image.LANCZOS, box=(x0, 0, x0 + CW, CH))
    bw = SH * 9 / 16  # tło: pionowy wycinek pełnej wysokości kadru
    bx = min(max(c * SW - bw / 2, 0), SW - bw)
    small = src.resize((54, 96), Image.BILINEAR, box=(bx, 0, bx + bw, SH)).filter(ImageFilter.GaussianBlur(2.5))
    tlo = small.point(lambda v: int(v * 0.42)).resize((W, H), Image.BICUBIC).convert("RGBA")
    return tlo, band


# ---------- kurtyna ----------

KURTYNA_RUCH = (0.0, 0.35, 0.8)  # start: rozsuwa się od razu w 0,35 s (zimne otwarcie); koniec: zasuwa się 0,8 s
_kurtyna_img = {}


def kurtyna_obraz(strona):
    """Połowa kurtyny z filmu (zestaw.kurtyna — tę samą rysuje render.kurtyna „Imama”), zwykła alfa zamiast wymnożonej."""
    if strona not in _kurtyna_img:
        m = Z.kurtyna(strona).mips[0]
        _kurtyna_img[strona] = Image.frombytes("RGBa", m.size, m.tobytes()).convert("RGBA")
    return _kurtyna_img[strona]


def kurtyna_k(i, n, cfg):
    """Jak bardzo zasunięta jest kurtyna w klatce i (0 otwarta, 1 zasunięta). Start i koniec w tej samej szczelinie."""
    czekaj, otw, zam = cfg.get("kurtyna_ruch", KURTYNA_RUCH)
    s = cfg.get("szpara", 1.0)
    t, T, k = i / FPS, n / FPS, 0.0
    if "start" in cfg.get("kurtyna", ()):
        k = max(k, s * (1 - min(1.0, max(0.0, (t - czekaj) / otw))))
    if "koniec" in cfg.get("kurtyna", ()):
        k = max(k, s * min(1.0, max(0.0, (t - (T - zam - 2 / FPS)) / zam)))  # dwie ostatnie klatki: szczelina
    return k


def kurtyna_na_pasie(band, k):
    """Kurtyna przed pasem jak render.kurtyna: połowy po 700 px kadru wzorcowego, zakładka 60 px na środku, przy
    otwieraniu zsuwają się na boki i ściskają (0,86 szerokości). Środek kurtyny = środek pasa."""
    if k <= 0.001:
        return band
    s = Q * W / CW  # piksele pasa na piksel kadru wzorcowego 1280 × 720 (kadr filmu = Q × wzorcowy)
    e = ease(k)
    przes = (1 - e) * 760
    band = band.copy()
    for strona in (-1, 1):
        img = kurtyna_obraz(strona)
        w = 700 * (0.86 + 0.14 * e) * s
        h = 700 * img.height / img.width * s
        im = img.resize((max(1, round(w)), round(h)), Image.BILINEAR)
        brzeg = 640 - 30 * strona + strona * przes  # wewnętrzna krawędź połowy w kadrze wzorcowym
        xb = W / 2 + (brzeg - 640) * s
        x, y = round(xb - w if strona < 0 else xb), round(-70 * s)
        cien = im.getchannel("A").point(lambda v: int(v * 0.45)).filter(ImageFilter.GaussianBlur(7 * s))
        band.paste((20, 12, 8), (x + round(8 * strona * s), y), cien)
        band.paste(im.convert("RGB"), (x, y), im.getchannel("A"))
    return band


# ---------- dźwięk ----------

def dzwiek(cfg, okna, kw_czesci, n, path):
    """Miks Shortsa jak zloz.py: muzyka i efekty z czasu filmu każdej części (na sklejeniach 0,15 s wyciszenia),
    lektor ze swoich nagrań (`glos` — kawałek kwestii), szelest kurtyny na końcu; WAV 44,1 kHz mono, bez ogranicznika
    (ogranicznik 0,95 dokłada ffmpeg, jak eksport Studio)."""
    import efekty as E
    muz, efe = wczytaj(DZWIEK / "muzyka.wav"), wczytaj(DZWIEK / "efekty.wav")
    x = np.zeros(int(n / FPS * SR) + SR)
    fade = int(0.15 * SR)
    pos = 0
    for j, ((k0, nj), kw) in enumerate(zip(okna, kw_czesci)):
        s0, ns = round(k0 / FPS * SR), round(nj / FPS * SR)
        tlo = MUZYKA * muz[s0:s0 + ns] + EFEKTY * efe[s0:s0 + ns]
        if j:
            tlo[:fade] *= np.linspace(0, 1, fade)
        if j < len(okna) - 1:
            tlo[-fade:] *= np.linspace(1, 0, fade)
        x[pos:pos + len(tlo)] += tlo
        for key, _txt, t0, w0, w1 in kw:  # t0: czas filmu, w którym grałaby sekunda 0 nagrania
            g = wczytaj(LEKTOR / f"{key}.wav")
            a, b = round(w0 * SR), min(len(g), round(w1 * SR + 0.05 * SR))
            kaw = g[a:b].copy()
            r = int(0.01 * SR)
            kaw[:r] *= np.linspace(0, 1, r)
            kaw[-r:] *= np.linspace(1, 0, r)
            start = pos + round((t0 + w0 - k0 / FPS) * SR)
            assert start >= 0 and start + len(kaw) <= pos + ns, f"{key}: kwestia wychodzi poza część {j + 1}"
            x[start:start + len(kaw)] += GLOS * kaw
        pos += ns
    x = x[:round(n / FPS * SR)]
    x[:int(0.12 * SR)] *= np.linspace(0, 1, int(0.12 * SR))
    ost = int(0.6 * SR)
    if "koniec" not in cfg.get("kurtyna", ()):
        ost = int(0.12 * SR)  # twarde cięcie pod pętlę: tylko krótkie wyciszenie przeciw trzaskowi
    x[-ost:] *= np.linspace(1, 0, ost)
    if "koniec" in cfg.get("kurtyna", ()):
        _c, _o, zam = cfg.get("kurtyna_ruch", KURTYNA_RUCH)
        s = E.kurtyna_nowa(True)
        i = int((n / FPS - zam - 2 / FPS) * SR)
        s = s[:len(x) - i]
        x[i:i + len(s)] += s * KURTYNA_ZYSK
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


# ---------- składanie ----------

def main():
    nazwa = sys.argv[1] if len(sys.argv) > 1 else "skok"
    cfg = SHORTS[nazwa]
    czesci = plan(cfg)
    okna, sciezka, caps, kw_czesci, n = [], [], [], [], 0  # okna: (pierwsza klatka w filmie, liczba klatek) części
    plansze = []  # (pierwsza klatka Shortsa, ostatnia, tekst, x, y w pasie)
    for j, (uj, c) in enumerate(czesci):
        t0 = uj[0][1] + c.get("od_w", 0.0)
        t1 = uj[-1][1] + c["do_w"] if "do_w" in c else uj[-1][2]
        k0, nj = round(t0 * FPS), round(t1 * FPS) - round(t0 * FPS)
        okna.append((k0, nj))
        sciezka.append(sciezka_kadru(cfg, uj, k0, nj))
        kw = kwestie(uj, c)
        kw_czesci.append(kw)
        for a, b, txt in wpisy(kw, cfg.get("podzial")):
            fa, fb = max(round(a * FPS), k0), min(round(b * FPS), k0 + nj)
            if fb - fa >= FPS // 2:  # napis przycięty do części; okruchy krótsze niż 0,5 s odpadają
                caps.append((fa - k0 + n, fb - k0 + n, txt))
        if "plansza" in c:  # (tekst, sekunda pierwszego ujęcia części, x, y w pasie)
            ptxt, pw, px, py = c["plansza"]
            plansze.append((round((uj[0][1] + pw) * FPS) - k0 + n, n + nj, ptxt, px, py))
        print(f"  część {j + 1}: film {k0 / FPS:.3f}–{(k0 + nj) / FPS:.3f} s ({nj / FPS:.2f} s), Shorts od {n / FPS:.2f} s")
        n += nj
    print(f"{nazwa}: {n / FPS:.2f} s, {n} klatek, {len(okna)} części, {len(caps)} napisów, kurtyna: {cfg.get('kurtyna')}")
    for a, b, txt in caps:
        print(f"    {a / FPS:6.2f}–{b / FPS:6.2f}  {txt}")
    if n / FPS > 60:
        raise SystemExit(f"{nazwa}: {n / FPS:.2f} s — Shorts ma najwyżej 60 s")
    if "--plan" in sys.argv:
        return
    for a, b, txt, *_ in plansze:
        print(f"    {a / FPS:6.2f}–{b / FPS:6.2f}  plansza {txt}")
    caps = [(a, b, obraz_napisu(txt)) for a, b, txt in caps]
    plansze = [(a, b, obraz_planszy(txt), x, y) for a, b, txt, x, y in plansze]
    sciezka = np.concatenate(sciezka)
    tytul, cien = obraz_tytulu(cfg["tytul"]), cien_pasa()
    tyt_y = max(150, (BAND_Y - tytul.height) // 2 + 10)
    proba = [float(x) for x in sys.argv[sys.argv.index("--proba") + 1:]] if "--proba" in sys.argv else None
    OUT.mkdir(exist_ok=True)
    PROBA.mkdir(parents=True, exist_ok=True)
    klipy = klipy_filmu()

    enc, wav = None, OUT / f".{nazwa}_dzwiek.wav"
    if proba is None:
        dzwiek(cfg, okna, kw_czesci, n, wav)
        enc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
             "-i", str(wav), "-filter_complex", "[1:a]aformat=sample_rates=48000:channel_layouts=stereo,"
             "alimiter=limit=0.95[a]", "-map", "0:v", "-map", "[a]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "192k", "-t", f"{n / FPS:.4f}", "-movflags", "+faststart", str(OUT / f"{nazwa}.mp4")],
            stdin=subprocess.PIPE)
    i = 0
    for k0, nj in okna:
        if proba is not None and not any(i / FPS - 0.5 / FPS <= p < (i + nj) / FPS for p in proba):
            i += nj  # w próbie części bez żądanych sekund nie dekoduje się wcale
            continue
        for buf in klatki_z_filmu(klipy, k0, nj):
            if proba is None or any(abs(i / FPS - p) < 0.5 / FPS for p in proba):
                src = Image.frombuffer("RGB", (SW, SH), buf)
                tlo, band = klatka(src, sciezka[i])
                band = band.convert("RGBA")
                for a, b, pl, x, y in plansze:
                    if a <= i < b:
                        band = plansza_na_pasie(band, pl, (i - a) / FPS, x, y)
                band = kurtyna_na_pasie(band, kurtyna_k(i, n, cfg))
                tlo.alpha_composite(cien)
                tlo.paste(band, (0, BAND_Y))
                tlo.alpha_composite(tytul, (0, tyt_y))
                for a, b, im in caps:
                    if a <= i < b:
                        tlo.alpha_composite(im, (0, CAP_Y))
                if proba is not None:
                    tlo.convert("RGB").save(PROBA / f"{nazwa}_proba_{i / FPS:05.2f}.png")
                else:
                    enc.stdin.write(tlo.convert("RGB").tobytes())
            if i % 240 == 0:
                print(f"  {i / FPS:5.1f} s", flush=True)
            i += 1
    if enc:
        enc.stdin.close()
        enc.wait()
        wav.unlink(missing_ok=True)
        print("gotowe:", OUT / f"{nazwa}.mp4")


if __name__ == "__main__":
    main()
