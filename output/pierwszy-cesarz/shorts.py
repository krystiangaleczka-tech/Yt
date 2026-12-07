"""Shortsy z „The First Emperor”: pion 1080 × 1920 wycięty z gotowego renderu końcowego (nic nie rysuje się od nowa).

  python3 -I output/pierwszy-cesarz/shorts.py zamach               → output/pierwszy-cesarz/shorts/zamach.mp4
  python3 -I output/pierwszy-cesarz/shorts.py armia                → output/pierwszy-cesarz/shorts/armia.mp4
  python3 -I output/pierwszy-cesarz/shorts.py zamach --proba 3 25  → same klatki PNG w tych sekundach Shortsa (układ)

Dlaczego z renderu, a nie ze Studio: silnik teatru rysuje tylko kadr 16:9 (geometria 1280 × 720), więc pion ze Studio
dałby ten sam wycinek, tylko z nowym renderem. Tu obraz, lektor, muzyka i efekty są dokładnie takie jak w filmie.

Kurtyna (`kurtyna`): Shorts zaczyna się od zasuniętej kurtyny teatru, która się rozsuwa, i kończy jej zasunięciem,
więc w pętli YouTube widz ogląda go w kółko bez szwu. Kurtyna to ta sama połowa z filmu (zestaw.kurtyna) z tym samym
ruchem co render.kurtyna, a dźwięk to ta sama synteza (efekty.kurtyna_nowa).

Układ: u góry zaczepka na papierowej zawieszce jak w filmie; pośrodku pas filmu: wycinek 1600 × 1224 z kadru
2560 × 1440, bez paska wypalonych napisów, który zaczyna się na y = 1228. Kadr jedzie za akcją według `kadr`
(środek wycinka jako ułamek szerokości, czas od początku ujęcia), a na cięciach filmu przeskakuje. Pod pasem
duże napisy w stylu napisów filmu, zgrane z pauzami w nagraniach lektora. Tło to ten sam kadr, rozmyty i ciemny.
Czasy ujęć i kwestii pochodzą z rozpiski (dane.py, tak samo jak w publikacja.py i w renderze końcowym FILM=1).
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
sys.path.insert(0, str(ROOT / "docs/filmy/pierwszy-cesarz/ujecia"))
sys.path.insert(0, str(HERE))
from dane import kwestia, okno_kwestii, ujecia  # noqa: E402
import zestaw as Z  # noqa: E402

SRC = ROOT / "The_First_Emperor_1440p_YouTube.mp4"
OUT = HERE / "shorts"
LEKTOR = HERE / "lektor_en"
FPS = 24
SW, SH = 2560, 1440  # kadr renderu końcowego
CW, CH = 1600, 1224  # wycinek pasa: pełna wysokość sceny nad paskiem napisów filmu (y0 = 1228 przy dwóch wierszach)
W, H = 1080, 1920
BAND_Y = 450
BAND_H = round(CH * W / CW)  # 826
CAP_Y = BAND_Y + BAND_H + 40  # górna krawędź napisu
CAP_W = 820  # szerokość tekstu napisu (prawy brzeg z dala od przycisków Shortsa)
FONT = (Z.FONT_PL, Z.PL_IDX)  # Baskerville SemiBold na macOS, jak napisy i zawieszki w filmie

KURTYNA_ZYSK = 0.8  # synteza kurtyny (efekty.kurtyna_nowa) w miksie: tyle dokłada kurtyna w miksie filmu (pomiar 20.11)

# czesci: kawałki filmu (od ujęcia, do ujęcia włącznie), sklejone jeden za drugim
# kurtyna: "start" = Shorts zaczyna się od zasuniętej kurtyny, która się rozsuwa; "koniec" = kurtyna zasuwa się na
# końcu. Oba końce zasunięte = pętla bez szwu: YouTube puszcza Shortsa w kółko, kurtyna się zasuwa i znów rozsuwa.
SHORTS = {
    "zamach": dict(
        czesci=[("poselstwo", "pretekst")],
        koniec=-0.75,  # ostatnia klatka: kurtyna z filmu zasunięta (k5818), klatkę później zjeżdża tytuł aktu IV
        kurtyna=("start",),  # zasuwa się już w filmie (koniec aktu III)
        tytul=["A DAGGER HIDDEN", "IN A MAP"],
        kadr={
            "poselstwo": [(0, .50), (4.9, .50), (5.9, .43)],  # wóz spod chorągwi Yan → król wskazuje „KILL THE KING!”
            "dary": [(0, .40), (0.9, .40), (2.3, .62)],  # król, potem stół z darami i wchodzący Jing Ke
            "sztylet": [(0, .56)],
            "atak": [(0, .62), (0.3, .62), (1.1, .44)],  # zamachowiec rzuca się z prawej, kadr jedzie z nim do króla
            "kolumna": [(0.4, .45), (1.4, .36), (2.4, .36), (3.0, .46), (4.0, .50), (4.6, .53), (5.9, .60),
                        (6.4, .58), (7.4, .44), (8.4, .37), (9.4, .34), (9.9, .41), (10.4, .46)],  # pościg za królem
            "lekarz": [(0, .6875), (2.0, .6875), (3.0, .36)],  # lekarz z tabliczką, potem za torbą do zamachowca
            "cios": [(0, .47)],
            "pretekst": [(0, .50)],  # środek: kurtyna z filmu schodzi się tam, gdzie nakładka rozsuwa się na starcie
        }),
    "armia": dict(
        czesci=[("kopiec", "rzeki"), ("studnia", "grobowiec")],  # 8:36.9–9:12.9 i 10:41.5–10:59.0
        koniec=0.0,
        kurtyna=("start", "koniec"),
        tytul=["THE TOMB", "NO ONE HAS OPENED"],
        kadr={
            "kopiec": [(0, .42), (3.0, .42), (5.0, .62)],  # cesarz i miasto, potem kopiec z posągiem po prawej
            "armia": [(0, .50)],
            "twarze": [(0, .50)],  # z lewej wchodzi szata cesarza — poza kadrem
            "rzeki": [(0, .50)],
            "studnia": [(0, .56)],  # chłopi, „OH!”, wyrastający żołnierz i zawieszka „1974”
            "grobowiec": [(0, .66)],  # kopiec grobowca z sosną na szczycie
        }),
}


# ---------- czas ----------

def siatka(t):
    return math.floor(t * FPS + 0.5) / FPS


def plan(cfg):
    """Części Shortsa, każda to lista ujęć: (klucz, start w filmie, koniec w filmie, tekst kwestii, start i długość
    kwestii w ujęciu)."""
    t, wszystkie = 0.0, []
    for u in ujecia():
        a, t = siatka(t), t + u[5]
        vs, vl = okno_kwestii(u[7])
        wszystkie.append((u[2], a, siatka(t), kwestia(u[7]), vs, vl))
    klucze = [w[0] for w in wszystkie]
    return [wszystkie[klucze.index(od):klucze.index(do) + 1] for od, do in cfg["czesci"]]


def wysokosc_wycinka(txt):
    """Wysokość wycinka nad wypalonym napisem filmu w tym ujęciu (render.subtitle: wiersze po 60 znaków, 72 px każdy,
    pasek od y = 1400 − 72 × wiersze − 28). Przy trzech wierszach pasek zaczyna się na 1156, więc wycinek jest niższy,
    a pas pokazuje go trochę bliżej."""
    if not txt:
        return CH
    wiersze, cur = 1, ""
    for w in txt.split():
        if cur and len(cur) + len(w) + 1 > 60:
            wiersze, cur = wiersze + 1, w
        else:
            cur = f"{cur} {w}".strip()
    return min(CH, SH - 40 - 72 * wiersze - 28 - 4)


def sciezka_kadru(cfg, uj, k0, n):
    """Środek wycinka (ułamek szerokości kadru) i jego wysokość dla każdej klatki: łamana przez punkty `kadr`,
    wygładzona w obrębie ujęcia."""
    c, ch = np.zeros(n), np.full(n, float(CH))
    for key, a, b, txt, *_ in uj:
        i0, i1 = max(0, round(a * FPS) - k0), min(n, round(b * FPS) - k0)
        if i1 <= i0:
            continue
        ch[i0:i1] = wysokosc_wycinka(txt)
        half = ch[i0] * CW / CH / 2 / SW
        pts = cfg["kadr"][key]
        tt = (np.arange(i0, i1) + k0) / FPS - a
        seg = np.interp(tt, [p[0] for p in pts], [p[1] for p in pts])
        sig = 0.35 * FPS  # wygładzenie: ruszenie i hamowanie kamery zamiast szarpnięć na punktach
        r = int(3 * sig)
        g = np.exp(-0.5 * (np.arange(-r, r + 1) / sig) ** 2)
        seg = np.convolve(np.pad(seg, r, mode="edge"), g / g.sum(), mode="valid")
        c[i0:i1] = np.clip(seg, half, 1 - half)
    return np.stack([c, ch], 1)


def mowa(key):
    """Nagranie lektora: (środki pauz, odcinki mowy) w s od początku nagrania; pauza = cisza co najmniej 0,15 s."""
    with wave.open(str(LEKTOR / f"{key}.wav")) as w:
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
        sr, ch = w.getframerate(), w.getnchannels()
    x = x.reshape(-1, ch).mean(1)
    hop = sr // 100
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
         "in", "on", "at", "by", "for", "from", "who", "he", "she", "it", "had", "could", "would"}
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


def wpisy(uj):
    """Napisy Shortsa: (od, do, tekst) w czasie filmu; granice kawałków dociągnięte do pauz lektora."""
    f, out = font(CAP_SIZE), []
    for key, a, b, txt, vs, vl in uj:
        if not txt:
            continue
        czesci = kawalki(txt, f)
        p, odc = mowa(key) if (LEKTOR / f"{key}.wav").exists() else ([], [(0.0, vl)])
        granice, acc, razem = [0.0], 0, sum(len(c) for c in czesci)
        for c in czesci[:-1]:
            acc += len(c)
            g = czas_w_mowie(odc, acc / razem)
            blisko = [q for q in p if abs(q - g) < 0.8]
            granice.append(min(blisko, key=lambda q: abs(q - g)) if blisko else g)
        granice.append(vl + 0.35)  # jak w filmie: napis zostaje 0,35 s po kwestii
        for c, g0, g1 in zip(czesci, granice, granice[1:]):
            out.append((a + vs + g0, min(b, a + vs + g1), c))
    return out


CAP_SIZE = 50


def obraz_napisu(txt):
    """Napis jak w filmie (pasek kremowego papieru, ciemny tekst), tylko większy."""
    f = font(CAP_SIZE)
    lines = zawin(txt, f, CAP_W)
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
    """Zaczepka na papierowej zawieszce z filmu (zestaw.stack: ten sam papier i ta sama czcionka co „KILL THE KING!”)."""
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
    im = Image.new("RGBA", (W, tag.height + 40), (0, 0, 0, 0))
    cien = Image.new("RGBA", tag.size, (20, 12, 8, 0))
    cien.putalpha(tag.getchannel("A").point(lambda v: v * 0.55))
    x = (W - tag.width) // 2
    im.alpha_composite(cien.filter(ImageFilter.GaussianBlur(6)), (x + 6, 14))
    im.alpha_composite(tag, (x, 4))
    return im


def cien_pasa():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(im).rectangle([0, BAND_Y + 6, W, BAND_Y + BAND_H + 16], fill=(0, 0, 0, 170))
    return im.filter(ImageFilter.GaussianBlur(14))


# ---------- składanie ----------

def klatka(src, c, ch=CH):
    cw = ch * CW / CH
    x0 = c * SW - cw / 2
    band = src.resize((W, BAND_H), Image.LANCZOS, box=(x0, 0, x0 + cw, ch))
    bx = min(max(c * SW - 405, 0), SW - 810)
    small = src.resize((54, 96), Image.BILINEAR, box=(bx, 0, bx + 810, SH)).filter(ImageFilter.GaussianBlur(2.5))
    tlo = small.point(lambda v: int(v * 0.42)).resize((W, H), Image.BICUBIC).convert("RGBA")
    return tlo, band


# ---------- kurtyna ----------

KURTYNA_RUCH = (0.1, 0.85, 0.8)  # start: zasunięta przez 0,1 s, rozsuwa się 0,85 s; koniec: zasuwa się 0,8 s (render.KURTYNA)
_kurtyna_img = {}


def kurtyna_obraz(strona):
    """Połowa kurtyny z filmu (zestaw.kurtyna), zwykła alfa zamiast wymnożonej."""
    if strona not in _kurtyna_img:
        m = Z.kurtyna(strona).mips[0]
        _kurtyna_img[strona] = Image.frombytes("RGBa", m.size, m.tobytes()).convert("RGBA")
    return _kurtyna_img[strona]


def kurtyna_k(i, n, cfg):
    """Jak bardzo zasunięta jest kurtyna w klatce i (0 otwarta, 1 zasunięta)."""
    czekaj, otw, zam = KURTYNA_RUCH
    t, T, k = i / FPS, n / FPS, 0.0
    if "start" in cfg.get("kurtyna", ()):
        k = max(k, 1 - min(1.0, max(0.0, (t - czekaj) / otw)))
    if "koniec" in cfg.get("kurtyna", ()):
        k = max(k, min(1.0, max(0.0, (t - (T - zam - 2 / FPS)) / zam)))  # dwie ostatnie klatki: zasunięta
    return k


def kurtyna_na_pasie(band, k):
    """Kurtyna przed pasem jak render.kurtyna: połowy po 700 px kadru wzorcowego, zakładka 60 px na środku, przy
    otwieraniu zsuwają się na boki i ściskają (0,86 szerokości). Środek kurtyny = środek pasa, więc pętla jest bez szwu
    bez względu na to, gdzie stoi wycinek."""
    if k <= 0.001:
        return band
    s = 2 * W / CW  # piksele pasa na piksel kadru wzorcowego 1280 × 720 (kadr filmu = 2 × wzorcowy)
    e = Z.ease(k)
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


def dzwiek_kurtyny(n, cfg, path):
    """Szelest kurtyny (synteza z filmu, efekty.kurtyna_nowa) w chwilach ruchu nakładki; WAV 44,1 kHz mono."""
    import efekty as E
    czekaj, _otw, zam = KURTYNA_RUCH
    x = np.zeros(int(n / FPS * E.SR) + 1)
    zdarzenia = []
    if "start" in cfg.get("kurtyna", ()):
        zdarzenia.append((czekaj, E.kurtyna_nowa(False)))
    if "koniec" in cfg.get("kurtyna", ()):
        zdarzenia.append((n / FPS - zam - 2 / FPS, E.kurtyna_nowa(True)))
    for t, s in zdarzenia:
        i = int(t * E.SR)
        s = s[:len(x) - i]
        x[i:i + len(s)] += s * KURTYNA_ZYSK
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(E.SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


# ---------- składanie ----------

def main():
    nazwa = sys.argv[1] if len(sys.argv) > 1 else "zamach"
    cfg = SHORTS[nazwa]
    czesci = plan(cfg)
    okna, sciezka, caps, n = [], [], [], 0  # okna: (pierwsza klatka w filmie, liczba klatek) każdej części
    for j, uj in enumerate(czesci):
        t0, t1 = uj[0][1], uj[-1][2] + (cfg["koniec"] if j == len(czesci) - 1 else 0.0)
        k0, nj = round(t0 * FPS), round(t1 * FPS) - round(t0 * FPS)
        okna.append((k0, nj))
        sciezka.append(sciezka_kadru(cfg, uj, k0, nj))
        caps += [(round(a * FPS) - k0 + n, round(b * FPS) - k0 + n, obraz_napisu(txt)) for a, b, txt in wpisy(uj)]
        print(f"  część {j + 1}: film {t0:.3f}–{t1:.3f} s ({nj / FPS:.2f} s)")
        n += nj
    sciezka = np.concatenate(sciezka)
    tytul, cien = obraz_tytulu(cfg["tytul"]), cien_pasa()
    tyt_y = max(150, (BAND_Y - tytul.height) // 2 + 10)
    proba = [float(x) for x in sys.argv[sys.argv.index("--proba") + 1:]] if "--proba" in sys.argv else None
    OUT.mkdir(exist_ok=True)
    print(f"{nazwa}: {n / FPS:.2f} s, {n} klatek, {len(okna)} części, {len(caps)} napisów, kurtyna: {cfg.get('kurtyna')}")

    enc, kwav = None, OUT / f".{nazwa}_kurtyna.wav"
    if proba is None:
        T = n / FPS
        wej, fil = [], ""
        for j, (k0, nj) in enumerate(okna):  # dźwięk filmu z każdej części; na sklejeniach krótkie wyciszenie
            wej += ["-ss", f"{k0 / FPS:.4f}", "-t", f"{nj / FPS:.4f}", "-i", str(SRC)]
            f = [] if j == len(okna) - 1 else [f"afade=t=out:st={nj / FPS - 0.15:.4f}:d=0.15"]
            f += [] if j == 0 else ["afade=t=in:d=0.15"]
            fil += f"[{j + 1}:a]{','.join(f + ['aformat=sample_rates=48000:channel_layouts=stereo'])}[s{j}];"
        fil += "".join(f"[s{j}]" for j in range(len(okna))) + f"concat=n={len(okna)}:v=0:a=1,"
        fil += f"afade=t=in:d=0.12,afade=t=out:st={T - 0.6:.4f}:d=0.6[m];"
        if cfg.get("kurtyna"):
            dzwiek_kurtyny(n, cfg, kwav)
            wej += ["-i", str(kwav)]
            fil += (f"[{len(okna) + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo[k];"
                    "[m][k]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[a]")
        else:
            fil += "[m]anull[a]"
        enc = subprocess.Popen(
            ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
             *wej, "-filter_complex", fil, "-map", "0:v", "-map", "[a]",
             "-c:v", "libx264", "-preset", "slow", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "192k", "-t", f"{T:.4f}", "-movflags", "+faststart", str(OUT / f"{nazwa}.mp4")],
            stdin=subprocess.PIPE)
    rozmiar = SW * SH * 3
    i = 0
    for k0, nj in okna:
        dec = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{k0 / FPS - 0.005:.4f}", "-i", str(SRC),
                                "-frames:v", str(nj), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        for _ in range(nj):
            buf = dec.stdout.read(rozmiar)
            if len(buf) < rozmiar:
                raise SystemExit(f"za mało klatek w źródle: klatka {i} z {n}")
            if proba is None or any(abs(i / FPS - p) < 0.5 / FPS for p in proba):
                src = Image.frombuffer("RGB", (SW, SH), buf)
                tlo, band = klatka(src, *sciezka[i])
                band = kurtyna_na_pasie(band, kurtyna_k(i, n, cfg))
                tlo.alpha_composite(cien)
                tlo.paste(band, (0, BAND_Y))
                tlo.alpha_composite(tytul, (0, tyt_y))
                for a, b, im in caps:
                    if a <= i < b:
                        tlo.alpha_composite(im, (0, CAP_Y))
                if proba is not None:
                    tlo.convert("RGB").save(OUT / f"{nazwa}_proba_{i / FPS:05.2f}.png")
                else:
                    enc.stdin.write(tlo.convert("RGB").tobytes())
            if i % 240 == 0:
                print(f"  {i / FPS:5.1f} s", flush=True)
            i += 1
        dec.stdout.close()
        dec.wait()
    if enc:
        enc.stdin.close()
        enc.wait()
        kwav.unlink(missing_ok=True)
        print("gotowe:", OUT / f"{nazwa}.mp4")


if __name__ == "__main__":
    main()
