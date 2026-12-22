"""Render filmu „The Repairman Who Saved Nintendo” — teatr papierowy 2.5D.

  python3 -I render.py arkusz [1,2,3] [plik]   — arkusz klatek ujęć do obejrzenia
  python3 -I render.py klatka 12.5 [plik]      — jedna klatka filmu (czas w sekundach)
  python3 -I render.py kontrola [1,2,3]        — test „końca świata” (płótno magenta)
  python3 -I render.py klipy [1,2,3] <katalog> — klipy mp4 (FILM=1 dla renderu końcowego)
"""
import importlib
import math
import os
import re
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/nintendo/ujecia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))
sys.path.insert(0, str(HERE / "miejsca"))
sys.path.insert(0, str(HERE.parent / "pracownia"))

import dane  # noqa: E402
import papier  # noqa: E402
import scena as swiat  # noqa: E402
import uklad_nt  # noqa: E402,F401
import zestaw_nt as Z  # noqa: E402
from dane import AKTY, HAK, kwestia, okno_kwestii, ujecia  # noqa: E402
from papier import FPS, H, W, Stage, back, ease  # noqa: E402

NAPISY = os.environ.get("NAPISY", "0") == "1"
SZKIC = os.environ.get("SZKIC", "0") == "1"
if SZKIC:
    papier.Q, FPS = 0.5, 12
elif os.environ.get("ROZDZIELCZOSC"):
    papier.Q = int(os.environ["ROZDZIELCZOSC"]) / H

UJ = ujecia()
KOL = swiat.KOL
# miejsca szybkiej pracowni (Podręcznik rozdz. 15): jeden plik na dekorację w miejsca/, ujęcia s_<klucz>; zapowiedzi
# zap_* odtwarzają klatki innych ujęć; ujęcie jeszcze nienarysowane daje planszę z opisem (nienarysowane())
MIEJSCA = sorted(p.stem for p in (HERE / "miejsca").glob("*.py") if p.stem != "wspolne")
_MIEJSCA = [importlib.import_module(m) for m in MIEJSCA]


def _fn(k):
    for m in _MIEJSCA:
        f = getattr(m, "s_" + k, None)
        if f is not None:
            return f
    return None


FNS = [_fn(k) for k in KOL]
ODN = [f"d{a:02d}_{k:02d}" for a, k, *_ in UJ]

SCENES, _t = [], 0.0
for _akt, _k, _klucz, _kadr, _ruch, _sec, _opis, _snd in UJ:
    SCENES.append((_t, _t + _sec, _ruch, kwestia(_snd), *okno_kwestii(_snd, _klucz in HAK)))
    _t += _sec
DUR = _t

FILM = os.environ.get("FILM", "0") == "1"
CRF = os.environ.get("CRF", "21" if FILM else "23")
PRESET = os.environ.get("PRESET", "medium")

# skróty zapowiedzi (Wytyczne 1.26: żaden nie jest sceną haka): klucz → (ujęcie źródłowe, sekunda startu)
WYCINEK = {
    "zap_1": ("plan_ryz", 3.0),
    "zap_2": ("reka_nazwa", 3.6),
    "zap_5": ("d_drzwi", 3.4),
}
CIEMNO_KONIEC = {"zap_5"}  # klamka gaśnie w czerń, z której zapala się magazyn
CIEMNO_START = set()

SZKIC_CZAS = [(b - a, s, d) for a, b, _, _, s, d in SCENES]


def klatki_ujecia(i):
    a, b = SCENES[i][:2]
    if FILM:
        return math.floor(b * FPS + 0.5) - math.floor(a * FPS + 0.5)
    return math.ceil((b - a) * FPS - 1e-9)


def czas_akcji(i, dt):
    """Przekłada chwilę na osi ujęcia (po nagraniu lektora) na czas akcji w funkcji ujęcia."""
    a, b, _, _, st0, dl = SCENES[i]
    T = b - a
    T0, st_s, dl_s = SZKIC_CZAS[i]
    if abs(T - T0) < 0.05 or dl <= 0 or dl_s <= 0:
        return dt
    if dt <= st0:
        return dt * (st_s / max(1e-6, st0))
    if dt <= st0 + dl:
        return st_s + (dt - st0) * (dl_s / dl)
    return st_s + dl_s + (dt - st0 - dl) * ((T0 - st_s - dl_s) / max(1e-6, T - st0 - dl))


def opis_na_osi(klucz, opis):
    return opis


_BRAK = {}


def nienarysowane(st, idx):
    """Plansza zamiast ujęcia, którego jeszcze nie narysowano: papierowa kartka z numerem i nazwą (tylko robocza)."""
    if idx not in _BRAK:  # jedna plansza na ujęcie, nie nowa w każdej klatce
        import klocki as KL
        im = KL.sklej(900, 200, [(KL.R(4, 4, 896, 196), (232, 224, 204), dict(edge=2))], 77)
        KL.warstwa(im, lambda d: KL.napis(d, (450, 100), f"{ODN[idx]} {KOL[idx]} — jeszcze bez rysunku", 34, (70, 60, 54)))
        _BRAK[idx] = papier.Sprite(im, f"brak-{KOL[idx]}", rim=0, clean=False)
    st.put(_BRAK[idx], 640, 360, 0.8, w=900, anchor=(0.5, 0.5))


def uloz(t, void=None):
    """Układa klatkę filmu w chwili t (s): zwraca (Stage, napis_albo_None)."""
    t = float(t)
    idx = len(SCENES) - 1
    for i, (a, b, *_) in enumerate(SCENES):
        if t < b or i == len(SCENES) - 1:
            idx = i
            break
    a, b = SCENES[idx][:2]
    dt = max(0.0, min(b - a, t - a))
    T = b - a
    klucz = KOL[idx]
    st = Stage(dt, seed=idx)
    uklad_nt.uk(st, dt)
    st.void = void

    if klucz in WYCINEK:
        src_k, od = WYCINEK[klucz]
        si = swiat.I[src_k]
        T_src = SCENES[si][1] - SCENES[si][0]
        st = Stage(od + dt, seed=si)
        st.T = T_src
        st.skrot = klucz  # ujęcie może w zapowiedzi czegoś jeszcze nie zdradzać (pudełko ULTRA HAND)
        uklad_nt.uk(st, od + dt)
        st.void = void
        if FNS[si] is None:
            nienarysowane(st, idx)
        else:
            FNS[si](st, swiat.stan(si), min(T_src - 0.05, od + dt), T_src)
    elif FNS[idx] is None:
        nienarysowane(st, idx)
    else:
        ta = czas_akcji(idx, dt)
        st.T = SZKIC_CZAS[idx][0]
        FNS[idx](st, swiat.stan(idx), ta, SZKIC_CZAS[idx][0])

    if klucz in CIEMNO_KONIEC and dt > T - 0.45:
        st.dim = min(getattr(st, "dim", 1.0), max(0.0, (T - dt) / 0.45))
    if klucz in CIEMNO_START and dt < 0.35:
        st.dim = min(getattr(st, "dim", 1.0), max(0.0, dt / 0.35))
    napis = SCENES[idx][3] if NAPISY else None
    return st, napis


def frame(t, void=None):
    st, _ = uloz(float(t), void=void)
    if void is not None:
        return st.render(post=False)
    return st.render()


def arkusz(only=None, out=None, cols=4, tw=320):
    idx = [i for i in range(len(SCENES)) if (FNS[i] is not None or (KOL[i] in WYCINEK and FNS[swiat.I[WYCINEK[KOL[i]][0]]] is not None)) and (not only or i + 1 in only)]
    th = round(tw * H / W)
    sheet = Image.new("RGB", (cols * tw, len(idx) * th), (16, 18, 22))
    for r, i in enumerate(idx):
        a, b = SCENES[i][:2]
        for c in range(cols):
            f = 0.04 + 0.92 * c / max(1, cols - 1)
            t = a + (b - a) * f
            im = frame(t).resize((tw, th), Image.LANCZOS)
            ImageDraw.Draw(im).text((5, 3), f"{i + 1} {ODN[i]} {KOL[i]} · {t - a:.1f}s", fill=(255, 255, 0))
            sheet.paste(im, (c * tw, r * th))
    out = Path(out) if out else HERE / "arkusz.png"
    sheet.save(out)
    return out


def _pustka(i):
    from papier import VOID
    a, b = SCENES[i][:2]
    worst, when = 0, a
    for f in range(0, max(1, int((b - a) * FPS)), 4):
        arr = np.asarray(frame(a + f / FPS, void=VOID)).astype(np.int16)
        n = int(((arr[..., 0] > 250) & (arr[..., 1] < 6) & (arr[..., 2] > 250)).sum())
        if n > worst:
            worst, when = n, a + f / FPS
    return i, worst, when


def _klip(arg):
    import subprocess
    i, out = arg
    a, b = SCENES[i][:2]
    n = klatki_ujecia(i)
    if FILM:
        a = math.floor(a * FPS + 0.5) / FPS
    ow, oh = int(round(W * papier.Q)), int(round(H * papier.Q))
    part = out.with_name(out.stem + ".part.mp4")
    proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{ow}x{oh}",
                             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", CRF, "-preset", PRESET, "-pix_fmt", "yuv420p",
                             str(part)], stdin=subprocess.PIPE)
    for f in range(n):
        proc.stdin.write(frame(min(a + f / FPS, b - 1e-3)).tobytes())
    proc.stdin.close()
    if proc.wait():
        raise SystemExit(f"ffmpeg: {out}")
    os.replace(part, out)
    return i, n


def klipy(out, only=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    idx = [i for i in range(len(SCENES)) if (FNS[i] is not None or (KOL[i] in WYCINEK and FNS[swiat.I[WYCINEK[KOL[i]][0]]] is not None)) and (not only or i + 1 in only)]
    for i in idx:
        p = out / f"{ODN[i]}.mp4"
        if p.exists() and os.environ.get("NADPISZ") != "1":
            continue
        _, n = _klip((i, p))
        print(f"{ODN[i]} {KOL[i]}: {n} klatek", flush=True)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "arkusz"
    only = ({int(x) for x in sys.argv[2].split(",")} if cmd != "klatka" and len(sys.argv) > 2 and sys.argv[2][0].isdigit() else None)
    if cmd == "klatka":
        frame(float(sys.argv[2])).save(sys.argv[3] if len(sys.argv) > 3 else str(HERE / "klatka.png"))
    elif cmd == "kontrola":
        idx = [i for i in range(len(SCENES)) if not only or i + 1 in only]
        bad = 0
        for i in idx:
            _, n, when = _pustka(i)
            bad += n > 0
            print(f"{ODN[i]} {KOL[i]}: {'OK' if n == 0 else f'PUSTKA {n} px w {when - SCENES[i][0]:.2f} s'}")
        sys.exit(1 if bad else 0)
    elif cmd == "klipy":
        klipy(sys.argv[-1], only)
    else:
        print(arkusz(only, sys.argv[3] if len(sys.argv) > 3 else None))
