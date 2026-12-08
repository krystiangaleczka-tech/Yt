"""Scenografie, światło, kamera, efekty wizualne i stan świata filmu o firmie NVIDIA.

16 własnych dekoracji (3 podejścia dla każdej powtarzającej się scenerii, paleta chłodno-szmaragdowo-neonowa),
0 obcych arkuszy ani funkcji z poprzednich filmów (Wytyczne 1.33).
"""
import math
import sys
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/nvidia/ujecia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))

import dane  # noqa: E402
import papier  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_nv as J  # noqa: E402
from papier import CX, CY, H, W, Cam, Sprite, back, clamp, ease, ease_out, noise, settle  # noqa: E402,F401

P = J.P
STOPY = 682
BUDOWA = [0.0]

UJ = dane.ujecia()
KOL = [u[2] for u in UJ]
I = {k: i for i, k in enumerate(KOL)}


def lerp(a, b, k):
    return a + (b - a) * k


def pr(t, a, b):
    return clamp((t - a) / max(1e-6, b - a))


def _off(du, dv, rot):
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    return c * du - s * dv, s * du + c * dv


def _rnd(seed):
    return (seed * 2654435761 % 1000) / 1000.0


def wejscie(k=1.0):
    return k


def stan(i):
    """Stan świata na wejściu ujęcia i."""
    k = KOL[i]
    return SimpleNamespace(
        klucz=k,
        idx=i,
        kurtka=(k in ("hak_pytanie", "buck_rekrutacja", "cuda_pomysl") or i >= I["buck_rekrutacja"]),
        zegar_wisi=(i >= I["nv1_polki"]),
        powaga=(k in dane.POWAGA),
        zawieszki=[],
    )


def kam(st, t, seed, x=CX, y=CY, m=1.0, pf=0.80, drg=0.0):
    """Kamera wieloplanowa (trucky=0; żywy teatralny rozruch od 1. klatki + lekkie życie + opcjonalny wstrząs)."""
    wej = 1.0 - ease_out(pr(t, 0.0, 0.48))
    kier = 1.0 if seed % 2 == 0 else -1.0
    dx = math.sin(t * 0.9 + seed) * 2.4 + 26.0 * wej * kier + (math.sin(t * 58 + seed) * drg if drg else 0.0)
    dy = math.cos(t * 0.7 + seed * 1.3) * 1.8 - 8.0 * wej + (math.cos(t * 64 + seed) * drg * 0.8 if drg else 0.0)
    st.cam = Cam(x=x + dx, y=y + dy, m=m * (1.0 - 0.085 * wej), pf=pf, trucky=0.0)


def tlo_nv(st, nazwa, t=0.0, tint=None, extra_y=0.0):
    """Kładzie pełną dekorację 1760 × 980 na planie tła (zapas poza 1280 × 720, zero końca świata)."""
    spr = J.dekoracja(nazwa)
    kw = dict(h=980, anchor=(0.5, 0.5), z=-2.0)
    if tint is not None:
        kw["tint"] = tint
    st.put(spr, CX, CY + extra_y, P.miasto - 0.02, **kw)


def sc_toronto09(st, t):
    tlo_nv(st, "toronto09", t)
    # migający kursor / poświata lampy na biurku
    mig = 0.65 + 0.35 * math.sin(t * 6.5)
    st.put(J.glow((118, 224, 64), 180), 640, 445, P.miasto - 0.005, h=140, alpha=0.22 * mig, z=-1.5)


def sc_biuro08(st, t, czerwien=0.0):
    tlo_nv(st, "biuro08", t)
    if czerwien > 0:
        st.put(J.glow((220, 50, 45), 320), CX, 310, P.miasto - 0.004, h=360, alpha=0.35 * czerwien, z=-1.4)


def sc_sypialnia12(st, t, topnieje=0.0):
    tlo_nv(st, "sypialnia12", t)
    # padający śnieg w oknie (x 320..820, y 170..510 w układzie dekoracji → offset -240, -130)
    ox, oy = CX - 880, CY - 490
    snieg_spr = _kropka((235, 245, 255), 14)
    for k in range(18):
        px = ox + 350 + ((k * 73 + int(t * 28)) % 440)
        py = oy + 190 + ((k * 41 + int(t * (65 + 45 * topnieje))) % 300)
        st.put(snieg_spr, px, py, P.miasto - 0.008, h=8 if topnieje < 0.5 else 6, alpha=0.85, z=-1.4)
    # zielony blask z otwartego komputera na ciemnej ścianie (jasne na ciemnym!)
    st.put(J.glow(J.NEON_ZIEL, 240), 790, 520, P.miasto - 0.005, h=220, alpha=0.32 + 0.12 * math.sin(t * 9), z=-1.3)


def sc_detal_wykres(st, t):
    tlo_nv(st, "detal_wykres", t)
    st.put(J.glow(J.SZMARAGD, 360), CX, CY, P.miasto - 0.005, h=420, alpha=0.18 + 0.05 * math.sin(t * 3), z=-1.4)


def sc_hala12(st, t, napis_tab="AI COMPANY", skresl="GAMING ONLY", postep=1.0):
    tlo_nv(st, "hala12", t)
    # napis na białej tablicy (środek tablicy na scenie = CX, CY - 120)
    spr = _tablica_tekst(napis_tab, skresl, postep > 0.5)
    st.put(spr, CX, 285, P.miasto - 0.006, h=220, z=-1.3)
    # przesuwające się zielone smugi reflektorów (ruch od 0.0 s!)
    st.put(J.glow(J.NEON_ZIEL, 260), CX + math.sin(t * 1.4) * 260, 140, P.miasto - 0.004, h=260, alpha=0.18, z=-1.2)


def sc_dennys93(st, t, dzien=False):
    tlo_nv(st, "dennys23" if dzien else "dennys93", t)
    if not dzien:
        puls = 0.72 + 0.28 * math.sin(t * 5.2)
        st.put(J.glow(J.BURSZTYN, 300), CX, 200, P.miasto - 0.005, h=240, alpha=0.36 * puls, z=-1.3)


def sc_sequoia93(st, t):
    tlo_nv(st, "sequoia93", t)


def sc_detal_nv1(st, t):
    tlo_nv(st, "detal_nv1", t)
    st.put(J.glow((110, 210, 160), 280), CX + math.sin(t * 1.5) * 90, 240, P.miasto - 0.005, h=260, alpha=0.16, z=-1.3)


def sc_biuro96(st, t):
    tlo_nv(st, "biuro96", t)


def sc_tokio96(st, t, swit=False):
    tlo_nv(st, "tokio96_swit" if swit else "tokio96", t)
    st.put(J.glow((245, 206, 128) if not swit else (150, 198, 245), 260), CX, 250, P.miasto - 0.005,
           h=240, alpha=0.22 + 0.06 * math.sin(t * 2.2), z=-1.3)


def sc_nasdaq99(st, t):
    tlo_nv(st, "nasdaq99", t)
    st.put(J.glow(J.NEON_ZIEL, 280), 340 + math.sin(t * 2.0) * 50, 220, P.miasto - 0.005, h=280, alpha=0.24, z=-1.3)
    st.put(J.glow((176, 86, 220), 280), 940 + math.cos(t * 1.8) * 50, 220, P.miasto - 0.005, h=280, alpha=0.24, z=-1.3)


def sc_stanford04(st, t):
    tlo_nv(st, "stanford04", t)
    st.put(J.glow((240, 246, 212), 260), CX, 260, P.miasto - 0.005, h=220, alpha=0.14 + 0.04 * math.sin(t * 2.5), z=-1.3)


def sc_detal_cuda(st, t):
    tlo_nv(st, "detal_cuda", t)
    st.put(J.glow(J.NEON_ZIEL, 320), CX + math.sin(t * 2.2) * 140, CY, P.miasto - 0.005, h=340, alpha=0.20, z=-1.3)


def sc_openai16(st, t):
    tlo_nv(st, "openai16", t)
    st.put(J.glow((255, 250, 232), 340), CX, 200, P.miasto - 0.005, h=300, alpha=0.20, z=-1.3)


def sc_tatuaz17(st, t):
    tlo_nv(st, "tatuaz17", t)
    puls = 0.72 + 0.28 * math.sin(t * 6.0)
    st.put(J.glow((244, 96, 166), 300), CX, 180, P.miasto - 0.005, h=260, alpha=0.34 * puls, z=-1.3)


# ─── POMOCNICZE ELEMENTY TEATRU (dym na ciemnym tle, iskry, wykresy, podpisy, zawieszki) ───
@lru_cache(None)
def _kropka(col, r=24):
    im = Image.new("RGBA", (r * 2 + 4, r * 2 + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([2, 2, r * 2 + 2, r * 2 + 2], fill=col + (235,))
    return Sprite(im, f"nv-kr-{col[0]}-{col[1]}-{col[2]}-{r}", rim=0, clean=False, crop=False)


@lru_cache(None)
def _tablica_tekst(napis, skresl, po):
    im = Image.new("RGBA", (620, 240), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if po:
        J._txt(im, 310, 66, skresl, sz=34, fill=(92, 98, 108))
        d.line([(120, 66), (500, 66)], fill=J.CZERWIEN, width=9)
        J._txt(im, 310, 156, napis, sz=52, fill=(22, 118, 48))
    else:
        J._txt(im, 310, 118, skresl, sz=46, fill=(32, 40, 52))
    return Sprite(im, f"nv-tab-{abs(hash((napis, skresl, po))) % 99999}", rim=0, clean=False, crop=False)


@lru_cache(None)
def _baner(txt, col=(244, 240, 228), fg=(22, 26, 36), obrys=(70, 185, 100)):
    w = max(180, min(680, len(txt) * 18 + 64))
    h = 68
    im = J.paper(w, h, col, seed=700 + abs(hash(txt)) % 200)
    d = ImageDraw.Draw(im)
    d.rectangle([4, 4, w - 5, h - 5], outline=obrys, width=5)
    J._txt(im, w // 2, h // 2, txt, sz=26 if len(txt) < 28 else 21, fill=fg)
    return Sprite(im, f"nv-ban-{abs(hash((txt, col, fg))) % 99999}", rim=2, clean=False, crop=False)


@lru_cache(None)
def _slupek(w, h, col, txt="", top_txt=""):
    im = Image.new("RGBA", (max(40, int(w)), max(40, int(h))), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, im.size[0] - 5, im.size[1] - 5], radius=6, fill=col + (255,), outline=(238, 246, 240, 255), width=4)
    if txt:
        J._txt(im, im.size[0] // 2, im.size[1] // 2, txt, sz=22, fill=J.GRANAT if col[1] > 150 else J.KREM, stroke=2)
    if top_txt:
        J._txt(im, im.size[0] // 2, 24, top_txt, sz=20, fill=J.KREM, stroke=2)
    return Sprite(im, f"nv-sl-{int(w)}-{int(h)}-{col[0]}-{abs(hash((txt, top_txt))) % 9999}", rim=1, clean=False, crop=False)


def dym(st, t, x, y, p=P.rekwizyty - 0.01, skala=1.0, seed=1, ile=6):
    """Jasny dym / para na ciemnym tle (Kontrast z 8.12)."""
    sp = _kropka((226, 234, 244), 28)
    for k in range(ile):
        f = ((t * 0.75 + k / ile + _rnd(seed + k)) % 1.0)
        yy = y - f * 150 * skala
        xx = x + math.sin(f * 5.0 + k * 1.7 + seed) * 26 * skala
        sz = (24 + 44 * f) * skala
        al = math.sin(f * math.pi) * 0.72
        st.put(sp, xx, yy, p, h=sz, alpha=al, z=0.12 + k * 0.001)


def iskry(st, t, t0, x, y, p=P.rekwizyty, seed=1, col=(255, 220, 92)):
    dt = t - t0
    if not (0.0 <= dt <= 0.75):
        return
    sp = _kropka(col, 12)
    for k in range(10):
        ang = k * (math.tau / 10) + _rnd(seed + k) * 0.5
        spd = 130 + 110 * _rnd(seed * 3 + k)
        xx = x + math.cos(ang) * spd * dt
        yy = y + math.sin(ang) * spd * dt + 190 * dt * dt
        al = max(0.0, 1.0 - dt / 0.75)
        st.put(sp, xx, yy, p, h=14 * (1 - 0.4 * dt), alpha=al, z=0.4)


def lzy(st, t, t0, x, y, p=P.rekwizyty):
    """Komiczna fontanna papierowych łez z oczu (salon tatuażu 2017)."""
    dt = t - t0
    if dt < 0:
        return
    sp = _kropka((116, 198, 255), 14)
    for strona in (-1, 1):
        for k in range(7):
            f = (dt * 1.6 + k / 7.0) % 1.0
            xx = x + strona * (18 + f * 135)
            yy = y - 35 * f + 150 * f * f
            st.put(sp, xx, yy, p, h=16, alpha=math.sin(f * math.pi), z=0.35)


def zawieszka_czas(st, t, tekst, t0=0.0, trwanie=2.8, x=280, y=108):
    """Zawieszka miejsca i czasu na dwóch nitkach z bezpiecznym marginesem (Wytyczne 1.27/1.35)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.55:
        return
    k = back(pr(dt, 0.0, 0.42), 1.3) if dt < 0.45 else (1.0 - ease(pr(dt, trwanie, trwanie + 0.45)))
    if k <= 0.01:
        return
    spr = _baner(tekst, col=(24, 34, 52), fg=J.NEON_ZIEL, obrys=J.SZMARAGD)
    yy = lerp(-80, max(96, y), k)
    xx = clamp(x, 190, W - 190)
    rot = math.sin(dt * 4.2) * 3.0 * math.exp(-dt * 1.4)
    st.line([(xx - 56, -40), (xx - 56, yy - 26)], P.rekwizyty + 0.01, width=1.6, color=(220, 224, 232), z=0.42)
    st.line([(xx + 56, -40), (xx + 56, yy - 26)], P.rekwizyty + 0.01, width=1.6, color=(220, 224, 232), z=0.42)
    st.put(spr, xx, yy, P.rekwizyty + 0.012, h=52, rot=rot, z=0.45)


def podpis(st, t, tekst, x, y, t0=0.4, trwanie=2.4):
    """Podpis postaci zjeżdżający na nitce z marginesem 64 px (Wytyczne 1.15, 1.35)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.45:
        return
    k = back(pr(dt, 0.0, 0.35), 1.2) if dt < 0.38 else (1.0 - ease(pr(dt, trwanie, trwanie + 0.38)))
    if k <= 0.01:
        return
    spr = _baner(tekst, col=J.KREM, fg=J.GRANAT, obrys=J.SZMARAGD)
    xx = clamp(x, 175, W - 175)
    yy = lerp(-70, clamp(y, 96, 520), k)
    st.line([(xx, -40), (xx, yy - 24)], P.rekwizyty + 0.01, width=1.4, color=(215, 220, 226), z=0.42)
    st.put(spr, xx, yy, P.rekwizyty + 0.015, h=46, rot=math.sin(dt * 4.5) * 2.5 * math.exp(-dt * 1.5), z=0.46)


def okrzyk(st, t, tekst, x, y, t0, trwanie=1.6, col=(255, 240, 200), fg=(180, 38, 34)):
    """Tabliczka-okrzyk rodząca się w kadrze (Wytyczne 1.35)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.3:
        return
    k = back(pr(dt, 0.0, 0.25), 1.4) if dt < 0.28 else (1.0 - ease(pr(dt, trwanie, trwanie + 0.25)))
    if k <= 0.02:
        return
    spr = _baner(tekst, col=col, fg=fg, obrys=fg)
    xx = clamp(x, 175, W - 175)
    yy = clamp(y, 100, 520)
    st.put(spr, xx, yy, P.rekwizyty + 0.02, h=max(4.0, 48 * k), rot=math.sin(dt * 7) * 3.0, z=0.52)


def zegar_na_nitce(st, t, x=1040, y=130, napis="30 DAYS", zjazd=1.0):
    """Mechaniczny zegar 30 DAYS na nitce — motyw przewodni filmu!"""
    yy = lerp(-90, y, clamp(zjazd))
    rot = math.sin(t * 2.8) * 3.2
    st.line([(x, -50), (x, yy - 42)], P.rekwizyty, width=2.0, color=(210, 214, 222), z=0.32)
    st.put(J.rek("zegar_30", tekst=napis), x, yy, P.rekwizyty + 0.002, h=86, rot=rot, z=0.35)


def swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.0)):
    """Końcowe światło rampy i nastrój sceny."""
    st.vignette = 0.24 if not w.powaga else 0.36
    st.dim = dim
    st.tint = extra
