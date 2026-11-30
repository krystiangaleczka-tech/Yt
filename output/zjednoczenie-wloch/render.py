"""Shorts „Italy Didn't Exist — How 7 States Became One”: teatr papierowy rysowany kodem w pionie
(720 × 1280 geometria, 24 kl./s). Wzór: output/szamil-diuna/render.py (te same polecenia), silnik papier.py w pionie.

Rozpiska: docs/filmy/zjednoczenie-wloch/ujecia/dane.py. Ujęcia: ujecia.py (`s_<klucz>(st, t, T)`). Świat: scena_it.py. Wycinki: zestaw_it.py.

  python3 -I render.py arkusz [1,2,3] [plik]     — arkusz klatek ujęć (numery od 1)
  python3 -I render.py klatka 12.5 [plik]        — jedna klatka Shortsa (czas w sekundach)
  python3 -I render.py klipy [1,2,3] <katalog>   — klip mp4 na ujęcie (obraz, bez dźwięku) — do Studio
  python3 -I render.py probka [1,2,3] <plik.mp4> — ciągły kawałek Shortsa z lektorem (jeśli nagrany) do obejrzenia
  ROZDZIELCZOSC=1920 …                            — klatka 1080 × 1920 (ta sama geometria); bez tego 720 × 1280
  PROCESY=3 …                                     — kilka procesów (fork) przy klipach i próbce

Kadr: scena w otworze ramy (zestaw_it.OTWOR), na niej stała nakładka ramy z lambrekinem i zaczepką, kurtyna na starcie
i na końcu (pętla Shortsa), duże napisy pod rampą (kremowy pasek papieru jak w Shortsach z filmów).
"""
import json
import math
import os
import subprocess
import sys
import wave
from itertools import combinations
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parents[1] / "docs/filmy/zjednoczenie-wloch/ujecia"))

import papier  # noqa: E402
import scena_it as S  # noqa: E402
import ujecia  # noqa: E402
import zestaw_it as J  # noqa: E402
from dane import LEKTOR, PRZEJSCIE, kwestia, okno_kwestii, ujecia as rozpiska  # noqa: E402
import mapa_it  # noqa: E402
from papier import FPS, H, W, Stage, ease  # noqa: E402

if os.environ.get("ROZDZIELCZOSC"):
    papier.Q = int(os.environ["ROZDZIELCZOSC"]) / H
Q = papier.Q
CRF = os.environ.get("CRF", "20")

UJ = rozpiska()
KOL = [u[2] for u in UJ]
FNS = [getattr(ujecia, "s_" + k, None) for k in KOL]
ODN = [f"d{a:02d}_{k:02d}" for a, k, *_ in UJ]
SCENES, _t = [], 0.0
for _akt, _k, _klucz, _kadr, _ruch, _sec, _opis, _snd in UJ:
    SCENES.append((_t, _t + _sec, kwestia(_snd), *okno_kwestii(_snd)))
    _t += _sec
DUR = _t
# zimne otwarcie (reżyser 30.11, wyniki: 41–48 % przesuwało w pierwszej sekundzie): kurtyna uchylona od klatki 0 i rozsuwa
# się w 0,35 s; na końcu uchyla się z powrotem do tej samej szczeliny — ostatnia klatka = pierwsza (pętla bez szwu)
KURTYNA_START = 0.35
KURTYNA_KONIEC = 0.45
KURTYNA_UCHYL = 0.4  # jak bardzo kurtyna zasłania otwór w pierwszej i ostatniej klatce
ODLOT = 1.4  # ostatnie sekundy: obraz ujęcia maleje w kropkę nad Włochami, kamera odlatuje na mapę świata (jak start)


def slowa(klucz):
    """Znaczniki słów nagrania (slowa.py: Whisper, word_timestamps) albo None."""
    f = LEKTOR / f"{klucz}.slowa.json"
    if f.exists():
        return json.loads(f.read_text(encoding="utf-8"))
    return None


def ktore(t):
    for i, (a, b, *_) in enumerate(SCENES):
        if a <= t < b:
            return i
    return len(SCENES) - 1


def uloz(t, i=None):
    i = ktore(t) if i is None else i
    a, b, txt, vs, vl = SCENES[i]
    u, T = t - a, b - a
    st = Stage(u, seed=i)
    st.T = T
    S.KWESTIA.update(klucz=KOL[i], start=vs, dl=vl, txt=txt, slowa=slowa(KOL[i]))
    if FNS[i] is None:
        st.put(J.tag(f"[{KOL[i]}]", 40), 360, 480, 0.8, h=60, anchor=(0.5, 0.5))
    else:
        FNS[i](st, u, T)
    return st, i, u


# ---------- napisy ----------

CAP_SIZE, CAP_W = 42, 610
FONT = (J.FONT_PL, J.BOLD_IDX)  # grube napisy (reżyser 29.11: „muszą być grubsze napisy i większe… na telefonie”)


def font(size):
    return ImageFont.truetype(FONT[0], size, index=FONT[1])


def zawin(txt, f, maks):
    lines, cur = [], ""
    for w_ in txt.split():
        nxt = f"{cur} {w_}".strip()
        if cur and f.getlength(nxt) > maks:
            lines.append(cur)
            cur = w_
        else:
            cur = nxt
    return lines + [cur]


SLABE = {"a", "an", "the", "of", "to", "and", "so", "his", "her", "its", "their", "that", "was", "were", "which", "with", "in", "on",
         "at", "by", "for", "from", "who", "he", "she", "it", "had", "could", "would", "under", "before"}
ZDANIE = {"that", "because", "so", "and", "but", "while", "when", "which", "who", "before", "after", "until", "then"}


_KAW = {}


def kawalki(txt, f):
    if txt not in _KAW:
        _KAW[txt] = _kawalki(txt, f)
    return _KAW[txt]


def _kawalki(txt, f):
    """Kwestia na kawałki po najwyżej dwa wiersze; cięcie najchętniej po przecinku, nigdy po słowie, które ciągnie zdanie."""
    sl_ = txt.split()
    if len(zawin(txt, f, CAP_W)) <= 2:
        return [txt]
    best = None
    for k in range(2, 6):
        for cuts in combinations(range(1, len(sl_)), k - 1):
            cz = [" ".join(sl_[a:b]) for a, b in zip((0,) + cuts, cuts + (len(sl_),))]
            if any(len(zawin(c, f, CAP_W)) > 2 for c in cz):
                continue
            kara = sum(0 if sl_[c - 1][-1] in ",;:." else 5 if sl_[c - 1].lower() in SLABE else 1 if sl_[c].lower() in ZDANIE else 3
                       for c in cuts)
            sr = len(txt) / k
            koszt = kara + 1.5 * sum(abs(len(c) - sr) for c in cz) / len(txt) + 0.5 * (k - 2)
            if best is None or koszt < best[0]:
                best = (koszt, cz)
        if best:
            break
    return best[1]


def napis_teraz(i, u):
    """Kawałek kwestii widoczny w chwili u ujęcia i (pojawia się z głosem, znika 0,3 s po nim)."""
    a, b, txt, vs, vl = SCENES[i]
    if not txt or not (vs - 0.05 <= u < min(b - a - 0.02, vs + vl + 0.3)):
        return None
    cz = kawalki(txt, font(CAP_SIZE))
    if len(cz) == 1:
        return cz[0]
    sw = slowa(KOL[i])
    n_sl = [len(c.split()) for c in cz]
    granice = []
    acc = 0
    for n in n_sl[:-1]:
        acc += n
        if sw and len(sw) >= acc:
            granice.append(vs + sw[acc - 1][2] + 0.05)
        else:
            granice.append(vs + vl * sum(len(c) for c in cz[:len(granice) + 1]) / len(txt))
    for c, g in zip(cz, granice):
        if u < g:
            return c
    return cz[-1]


def obraz_napisu(txt):
    f = font(int(CAP_SIZE * Q))
    lines = zawin(txt, font(CAP_SIZE), CAP_W)
    lh, pad = int(52 * Q), int(16 * Q)
    tw = max(f.getlength(ln) for ln in lines)
    bw, bh = int(tw + 2 * 24 * Q), int(lh * len(lines) + 2 * pad)
    ow = int(round(W * Q))
    im = Image.new("RGBA", (ow, bh + int(10 * Q)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (ow - bw) // 2
    d.rounded_rectangle([x0 + 5 * Q, 7 * Q, x0 + bw + 5 * Q, bh + 7 * Q], int(8 * Q), fill=(20, 12, 8, 120))
    d.rounded_rectangle([x0, 0, x0 + bw, bh], int(8 * Q), fill=(238, 224, 192, 245))
    for n, ln in enumerate(lines):
        d.text((ow / 2, pad + lh * n + lh / 2 - 2 * Q), ln, font=f, fill=(44, 28, 22, 255), anchor="mm")
    return im, bh




# ---------- klatka ----------

def kurtyna_k(t):
    """Jak daleko kurtyna jest zasunięta (1 — zakrywa otwór, 0 — rozsunięta); start i koniec w szczelinie KURTYNA_UCHYL."""
    if t < KURTYNA_START:
        return KURTYNA_UCHYL * (1 - ease(t / KURTYNA_START))
    if t > DUR - KURTYNA_KONIEC:
        return KURTYNA_UCHYL * ease((t - (DUR - KURTYNA_KONIEC)) / KURTYNA_KONIEC)
    return 0.0


# ---------- przejścia „à la After Effects” (reżyser 30.11: „szczególnie przejść”) ----------

PRZ = {i: PRZEJSCIE[k] for i, k in enumerate(KOL) if k in PRZEJSCIE}  # indeks ujęcia wchodzącego → (rodzaj, długość)
_SZUM = {}


def obraz_ujecia(i, t):
    """Klatka ujęcia i w chwili t Shortsa (przycięta do jego czasu) — do przejść między ujęciami."""
    a, b = SCENES[i][:2]
    tt = min(max(t, a), b - 1e-3)
    st, _, _ = uloz(tt, i)
    return np.asarray(st.render(), np.float32) * (1 / 255.0)


def _szum(h, w):
    """Gładki szum (kilka oktaw) w 0..1 do spalania papieru — liczony raz na rozmiar klatki."""
    if (h, w) not in _SZUM:
        rng = np.random.default_rng(1860)
        acc = np.zeros((h, w), np.float32)
        for k, amp in ((8, 0.5), (24, 0.3), (70, 0.2)):
            n = rng.random((max(2, h * k // 1280), max(2, w * k // 1280))).astype(np.float32)
            acc += amp * np.asarray(Image.fromarray(n).resize((w, h), Image.BICUBIC), np.float32)
        acc = (acc - acc.min()) / (acc.max() - acc.min())
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        brzeg = np.minimum(np.minimum(xx, w - xx) / w, np.minimum(yy, h - yy) / h) * 2  # spala się od brzegów
        _SZUM[(h, w)] = np.clip(0.55 * acc + 0.45 * np.clip(brzeg * 1.6, 0, 1), 0, 1)
    return _SZUM[(h, w)]


def _skala(img, s, cx, cy):
    """Obraz powiększony s razy wokół punktu (cx, cy) w pikselach."""
    h, w = img.shape[:2]
    im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
    a = 1 / s
    out = im.transform((w, h), Image.AFFINE, (a, 0, cx - cx * a, 0, a, cy - cy * a), resample=Image.BILINEAR)
    return np.asarray(out, np.float32) * (1 / 255.0)


def przejscie(rodzaj, A, B, k):
    """Złożenie klatek A (wychodzące) i B (wchodzące) w chwili k = 0..1 przejścia."""
    h, w = A.shape[:2]
    cx, cy = J.SRODEK[0] * Q, J.SRODEK[1] * Q
    if rodzaj == "zoom":  # przelot w głąb: A rośnie z rozmyciem ruchu, błysk, B wyjeżdża z powiększenia
        if k < 0.5:
            u = (k / 0.5) ** 2
            img = sum(_skala(A, 1 + 1.6 * u * f, cx, cy) for f in (1.0, 0.9, 0.8)) / 3
        else:
            u = ((1 - k) / 0.5) ** 2
            img = sum(_skala(B, 1 + 1.2 * u * f, cx, cy) for f in (1.0, 0.92, 0.84)) / 3
        return img + math.exp(-((k - 0.5) / 0.12) ** 2) * 0.55
    if rodzaj == "spal":  # papier pali się od brzegów: żarzący się pas, zwęglony brzeg, pod spodem nowe ujęcie
        n = _szum(h, w)
        th = k * 1.15 - 0.08
        m = (n < th).astype(np.float32)[..., None]
        zar = np.clip(1 - np.abs(n - th) / 0.035, 0, 1)[..., None] * (n >= th)[..., None]
        wegiel = np.clip(1 - (n - th) / 0.09, 0, 1)[..., None] * (n >= th)[..., None]
        img = A * (1 - 0.75 * wegiel) * (1 - m) + B * m
        return img + zar * np.array([1.0, 0.55, 0.15], np.float32) * 1.3
    if rodzaj == "pierscien":  # pierścień światła rozszerza się ze środka, w środku nowe ujęcie
        yy, xx = np.ogrid[0:h, 0:w]
        d = np.sqrt((xx - cx) ** 2 + ((yy - cy) * 0.9) ** 2)
        R = ease(k) * math.hypot(w, h) * 0.62
        m = np.clip((R - d) / (6 * Q), 0, 1).astype(np.float32)[..., None]
        ring = np.exp(-((d - R) / (14 * Q)) ** 2).astype(np.float32)[..., None] * (1 - k * 0.6)
        return A * (1 - m) + B * m + ring * np.array([1.0, 0.92, 0.7], np.float32)
    if rodzaj == "przetarcie":  # przetarcie w bok z rozmyciem ruchu
        e = ease(k)
        off = int(round(e * w))
        img = np.empty_like(A)
        img[:, :w - off] = A[:, off:]
        img[:, w - off:] = B[:, :off]
        sila = int(60 * Q * math.sin(math.pi * k)) + 1
        if sila > 2:
            c = np.cumsum(np.pad(img, ((0, 0), (sila, 0), (0, 0)), mode="edge"), axis=1)
            img = (c[:, sila:] - c[:, :-sila]) / sila
        return img
    return B if k > 0.5 else A


def obraz_sceny(t):
    """Obraz sceny w chwili t (bez ramy i napisów): ujęcie, a na granicy ujęć — przejście."""
    i = ktore(t)
    for j in (i, i + 1):
        if j in PRZ and 0 < j < len(SCENES):
            rodzaj, d = PRZ[j]
            aj = SCENES[j][0]
            if aj - d / 2 <= t < aj + d / 2:
                k = (t - (aj - d / 2)) / d
                return przejscie(rodzaj, obraz_ujecia(j - 1, t), obraz_ujecia(j, t), k)
    if t > DUR - ODLOT:
        return odlot(t)
    st, _, _ = uloz(t)
    return np.asarray(st.render(), np.float32) * (1 / 255.0)


def odlot(t):
    """Koniec Shortsa: obraz ostatniego ujęcia maleje jak zdjęcie w kropkę nad Włochami, kamera mapy odlatuje na świat
    (do kadru z pierwszej klatki) — pętla bez szwu."""
    k = (t - (DUR - ODLOT)) / ODLOT
    A = obraz_ujecia(len(SCENES) - 1, min(t, DUR - ODLOT + 0.02))
    a0 = ujecia.KAM_SWIAT[0]
    lon, lat, z = mapa_it.lot(k, [(0.0, 12.5, 42.2, 70.0), (0.35, 12.5, 42.2, 40.0), (1.0, a0[1], a0[2], a0[3])])
    km = mapa_it.MapaKam(lon, lat, z)
    st = Stage(t, seed=99)
    kolory = {n: mapa_it.BLEKIT for n in ujecia.WSZYSTKIE}
    ujecia.mapa(st, t, km, kolory, unia=(ujecia.WSZYSTKIE, mapa_it.BLEKIT, 1.0))
    M = np.asarray(st.render(), np.float32) * (1 / 255.0)
    s = max(0.0, 1 - ease(min(1.0, k / 0.5)))
    if s > 0.005:
        h, w = A.shape[:2]
        x, y = km.xy(12.5, 42.2)
        im = Image.fromarray((np.clip(A, 0, 1) * 255).astype(np.uint8))
        x0, y0, x1, y1 = (int(v * Q) for v in J.OTWOR)
        im = im.crop((x0, y0, x1, y1))
        ww, hh = max(2, int(im.size[0] * s)), max(2, int(im.size[1] * s))
        im = im.resize((ww, hh), Image.BILINEAR)
        ramka = Image.new("RGB", (ww + int(12 * Q * s) + 2, hh + int(12 * Q * s) + 2), (244, 238, 220))
        ramka.paste(im, ((ramka.size[0] - ww) // 2, (ramka.size[1] - hh) // 2))
        base = Image.fromarray((np.clip(M, 0, 1) * 255).astype(np.uint8))
        px = int(x * Q - ramka.size[0] / 2)
        py = int(y * Q - ramka.size[1] / 2)
        base.paste(ramka, (px, py))
        M = np.asarray(base, np.float32) * (1 / 255.0)
    return M


def frame(t):
    i = ktore(t)
    u = t - SCENES[i][0]
    img = Image.fromarray((np.clip(obraz_sceny(t), 0, 1) * 255 + 0.5).astype(np.uint8)).convert("RGBA")
    k = kurtyna_k(t)
    if k > 0:
        x0, y0, x1, y1 = (v * Q for v in J.OTWOR)
        for strona in (-1, 1):
            kt = J.kurtyna(strona, Q)
            szer = kt.size[0]
            if strona < 0:
                x = x0 - szer + (szer) * k - 20 * Q * (1 - k) + 2 * Q
            else:
                x = x1 - szer * k + 20 * Q * (1 - k) - 2 * Q
            img.alpha_composite(kt, (int(round(x)), int(round(y0 - 4 * Q))))
    img.alpha_composite(J.rama(Q))
    txt = napis_teraz(i, u)
    if txt:
        im, bh = obraz_napisu(txt)
        img.alpha_composite(im, (0, int(round(J.NAPIS_SRODEK * Q - bh / 2))))
    return img.convert("RGB")


def arkusz(only=None, out=None, cols=5, tw=216):
    rows = [i for i in range(len(SCENES)) if not only or i + 1 in only]
    th = tw * H // W
    sheet = Image.new("RGB", (tw * cols, th * len(rows)))
    for r, i in enumerate(rows):
        a, b = SCENES[i][:2]
        for c in range(cols):
            f = 0.04 + 0.92 * c / (cols - 1)
            t = a + (b - a) * f
            im = frame(t).resize((tw, th), Image.LANCZOS)
            ImageDraw.Draw(im).text((5, 3), f"{i + 1} {KOL[i]} {t - a:.1f}s", fill=(255, 255, 0))
            sheet.paste(im, (c * tw, r * th))
    out = out or HERE / "arkusz.png"
    sheet.save(out)
    return out


def _ffmpeg(path, ow, oh):
    return subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ow}x{oh}", "-r", str(FPS),
                             "-i", "-", "-c:v", "libx264", "-crf", CRF, "-preset", "medium", "-pix_fmt", "yuv420p", str(path)],
                            stdin=subprocess.PIPE)


def _klip(arg):
    i, out = arg
    a, b = SCENES[i][:2]
    n = math.ceil((b - a) * FPS - 1e-6)
    ow, oh = int(round(W * Q)), int(round(H * Q))
    part = out.with_name(out.stem + ".part.mp4")
    proc = _ffmpeg(part, ow, oh)
    for f in range(n):
        proc.stdin.write(frame(min(a + f / FPS, b - 1e-3)).tobytes())
    proc.stdin.close()
    if proc.wait():
        raise SystemExit(f"ffmpeg: {out}")
    os.replace(part, out)
    return i, n


PROCESY = int(os.environ.get("PROCESY", "1"))


def rozgrzej(idx):
    """Wycinki powstają w procesie głównym przed rozwidleniem (wspólna pamięć, 8 GB RAM)."""
    for i in idx:
        a, b = SCENES[i][:2]
        for f in (0.1, 0.5, 0.95):
            uloz(a + (b - a) * f)
    J.rama(Q), J.kurtyna(-1, Q), J.kurtyna(1, Q)


def rownolegle(fn, args):
    if PROCESY <= 1:
        for a in args:
            yield fn(a)
        return
    import multiprocessing as mp
    with mp.get_context("fork").Pool(PROCESY, maxtasksperchild=4) as pool:
        yield from pool.imap_unordered(fn, args)


def klipy(out, only=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    idx = [i for i in range(len(SCENES)) if not only or i + 1 in only]
    if PROCESY > 1:
        rozgrzej(idx)
    done = {}
    for i, n in rownolegle(_klip, [(i, out / f"{ODN[i]}.mp4") for i in idx]):
        done[i] = (out / f"{ODN[i]}.mp4", n)
        print(f"{ODN[i]} {KOL[i]}: {n} klatek", flush=True)
    return done


def probka(out, only):
    """Ciągły kawałek Shortsa (ujęcia `only`, po kolei) z lektorem z lektor_en/<klucz>.wav w oknach kwestii."""
    out = Path(out)
    tmp = out.with_suffix("")
    idx = sorted(i for i in range(len(SCENES)) if i + 1 in only)
    done = klipy(tmp, {i + 1 for i in idx})
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{done[i][0].name}'\n" for i in idx))
    obraz = tmp / "obraz.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(obraz)], check=True)
    t0 = SCENES[idx[0]][0]
    wejscia, filtry = [], []
    for i in idx:
        wav = LEKTOR / f"{KOL[i]}.wav"
        if not wav.exists():
            continue
        start = SCENES[i][0] - t0 + SCENES[i][3]
        n = len(filtry)
        wejscia += ["-i", str(wav)]
        filtry.append(f"[{n + 1}:a]adelay={int(start * 1000)}:all=1,aresample=48000[a{n}]")
    dl = sum(SCENES[i][1] - SCENES[i][0] for i in idx)
    if wejscia:
        mix = "".join(f"[a{n}]" for n in range(len(filtry)))
        fc = ";".join(filtry) + f";{mix}amix=inputs={len(filtry)}:normalize=0,apad,atrim=0:{dl:.3f}[a]"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(obraz)] + wejscia +
                       ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", str(out)], check=True)
    else:
        os.replace(obraz, out)
    print(f"próbka: {out} ({dl:.1f} s, lektor: {len(filtry)} kwestii)")
    return out


def _pustka(i):
    """Najgorsza klatka ujęcia i (co 4. klatka): ile pikseli nienarysowanego płótna widać w otworze sceny (koniec świata)."""
    a, b = SCENES[i][:2]
    x0, y0, x1, y1 = (int(v * Q) for v in J.OTWOR)
    worst, when = 0, a
    for f in range(0, int((b - a) * FPS), 4):
        st, _, _ = uloz(a + f / FPS)
        st.void = papier.VOID
        arr = np.asarray(st.render(post=False)).astype(np.int16)[y0:y1, x0:x1]
        n = int(((arr[..., 0] > 250) & (arr[..., 1] < 6) & (arr[..., 2] > 250)).sum())
        if n > worst:
            worst, when = n, a + f / FPS
    return i, worst, when


def calosc(out, only=None):
    """Cały Short do obejrzenia: klipy wszystkich ujęć + miks lektora, muzyki i efektów (efekty_bd.py →
    dzwiek_en/podglad_z_lektorem.wav); obok lżejsza kopia *_lekki.mp4 (ok. 3,2 Mb/s) na telefon."""
    out = Path(out)
    tmp = out.with_suffix("")
    klipy(tmp, only)  # only: tylko zmienione ujęcia (numery od 1), reszta klipów zostaje z poprzedniego rysunku
    lista = tmp / "lista.txt"
    lista.write_text("".join(f"file '{ODN[i]}.mp4'\n" for i in range(len(SCENES))))
    obraz = tmp / "obraz.mp4"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-c", "copy", str(obraz)], check=True)
    mix = HERE / "dzwiek_en" / "podglad_z_lektorem.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(obraz), "-i", str(mix), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", str(out)], check=True)
    lekki = out.with_name(out.stem + "_lekki.mp4")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(out), "-c:v", "libx264", "-b:v", "3000k", "-maxrate", "3200k",
                    "-bufsize", "6400k", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", str(lekki)], check=True)
    print(f"całość: {out} i {lekki} ({DUR:.1f} s)")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "arkusz"
    only = ({int(x) for x in sys.argv[2].split(",")} if cmd != "klatka" and len(sys.argv) > 2 and sys.argv[2][0].isdigit() else None)
    if cmd == "klatka":
        frame(float(sys.argv[2])).save(sys.argv[3] if len(sys.argv) > 3 else str(HERE / "klatka.png"))
    elif cmd == "klipy":
        klipy(sys.argv[-1], only)
    elif cmd == "probka":
        probka(sys.argv[-1], only)
    elif cmd == "calosc":
        calosc(sys.argv[-1], only)
    elif cmd == "kontrola":
        idx = [i for i in range(len(SCENES)) if not only or i + 1 in only]
        if PROCESY > 1:
            rozgrzej(idx)
        bad = 0
        for i, n, when in sorted(rownolegle(_pustka, idx)):
            bad += n > 0
            print(f"{ODN[i]} {KOL[i]}: {'OK' if n == 0 else f'PUSTKA {n} px w {when - SCENES[i][0]:.2f} s'}")
        sys.exit(1 if bad else 0)
    else:
        print(arkusz(only, sys.argv[3] if len(sys.argv) > 3 and not sys.argv[3][0].isdigit() else None))
