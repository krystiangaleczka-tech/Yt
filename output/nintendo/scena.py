"""Świat filmu „The Repairman Who Saved Nintendo”: stan ujęcia, rampa, światło, papierowe tabliczki, para, dym, iskry.

Dekoracje i ujęcia są w miejsca/<dekoracja>.py; lalki w zestaw_nt.py; rekwizyty filmu w miejsca/wspolne.py.
"""
import math
import sys
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/nintendo/ujecia"))
sys.path.append(str(HERE.parent / "pierwszy-cesarz"))
sys.path.insert(0, str(HERE.parent / "pracownia"))

import dane  # noqa: E402
import klocki as KL  # noqa: E402
import zestaw as Z0  # noqa: E402
import zestaw_nt as J  # noqa: E402
from papier import CX, CY, H, W, Sprite, clamp, ease, ease_out, noise  # noqa: E402,F401

P = J.P
RAMPA = 676
STOPY = 708
KL.ustaw(HERE / "build" / "klocki", "nt")

UJ = dane.ujecia()
KOL = [u[2] for u in UJ]
I = {k: i for i, k in enumerate(KOL)}


def stan(i):
    """Stan świata na wejściu ujęcia i — liczony z kolejności rozpiski, nie z pamięci (Wytyczne 0, punkt 2)."""
    k = KOL[i]
    od = lambda klucz: i >= I[klucz]  # noqa: E731
    return SimpleNamespace(
        klucz=k, idx=i, od=od,
        powaga=k in dane.POWAGA,
    )


def lerp(a, b, k):
    return a + (b - a) * k


def pr(t, a, b):
    return clamp((t - a) / max(1e-6, b - a))


def _rnd(seed):
    return (seed * 2654435761 % 1000) / 1000.0


def rampa(st, k=1.0):
    """Drewniana rampa na dole sceny (P.rampa): chowają się za nią stopy lalek i spody mebli."""
    if k <= 0:
        return
    u = getattr(st, "uklad", None)
    yy = RAMPA + (1.0 - ease_out(k)) * 90.0
    if u is not None:
        u.put("rampa", J.stage_floor(), CX, yy, P.rampa, w=2200, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))
    else:
        st.put(J.stage_floor(), CX, yy, P.rampa, w=2200, anchor=(0.5, 0.0), shadow=(0, -7, 9, 0.45))


def _w_kadrze(st, x, y, p, szer, wys=46, m=6):
    """Tabliczka na nitce w strefie bezpiecznej (Wytyczne 1.36): 64 px od boków, 48 px od góry, dół najwyżej y = 576,
    także przy najeździe kamery. (x, y) — środek górnej krawędzi; m — zapas na kołysanie."""
    for _ in range(3):
        sx, sy = st.cam.screen(x, y, p)
        kx = (st.cam.screen(x + 1, y, p)[0] - sx) or 1.0
        ky = (st.cam.screen(x, y + 1, p)[1] - sy) or 1.0
        hw = szer * kx / 2 + m
        hh = wys * ky + m
        dx = clamp(sx, 64 + hw, W - 64 - hw) - sx
        dy = clamp(sy, 48 + m, 576 - hh) - sy
        x, y = x + dx / kx, y + dy / ky
    return x, y


def zawies(st, spr, x, y, p, k, t, seed, nazwa, **kw):
    """Z0.hang, a wycinek (bez nitki) należy w układzie do napisu `nazwa`: po zjeździe (k ≥ 0,98) to „tekst” i kontrola
    pilnuje strefy bezpiecznej; w trakcie zjazdu — znak wjeżdżający zza kadru."""
    if k <= 0:
        return
    Z0.hang(st, spr, x, y, p, k, t, seed, **kw)
    u = getattr(st, "uklad", None)
    if u is not None and u.st is st and st.items:
        u.wl[len(st.items) - 1] = nazwa
        u.obiekty.setdefault(nazwa, {}).update(rodzaj="tekst" if k >= 0.98 else "znak", p=p)


@lru_cache(None)
def tabliczka(txt, styl="czerwony", size=34):
    """Papierowy kartonik okrzyku: czerwony, zielony albo ciemny (Wytyczne 1.20)."""
    tlo, kol = {"czerwony": ((192, 52, 46), (252, 242, 224)), "zielony": ((36, 98, 62), (236, 248, 228)),
                "ciemny": ((44, 40, 44), (246, 236, 214))}[styl]
    tw = int(KL.font(size, 800).getlength(txt))
    w, h = tw + 64, size + 38
    im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), tlo, dict(edge=3))], 810 + len(txt))
    KL.warstwa(im, lambda d: KL.napis(d, (w / 2, h / 2), txt, size, kol, waga=800))
    return Sprite(im, f"nt-tab-{styl}-{txt}", rim=2, clean=False)


def zawieszka_czas(st, t, tekst, t0=0.0, trwanie=2.8, x=280, y=92):
    """Kremowa papierowa zawieszka miejsca i czasu na nitkach (Z0.tag + Z0.hang, Wytyczne 1.27)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.65:
        return
    k = pr(dt, 0.0, 0.55) * (1.0 - pr(dt, trwanie, trwanie + 0.5))
    if k <= 0.01:
        return
    spr = Z0.tag(tekst, 34)
    p = P.rekwizyty + 0.02
    x_, y_ = _w_kadrze(st, x, y, p, spr.w * 46 / spr.h, wys=46)
    zawies(st, spr, x_, y_, p, k, t, 90 + len(tekst), f"zawieszka „{tekst}”", drop=420, sway=1.5, h=46,
           shadow=(4, 6, 6, 0.4), blur=0)


def podpis(st, t, tekst, x, y, t0=0.4, trwanie=2.4):
    """Papierowa tabliczka z imieniem postaci zjeżdżająca na nitce (Wytyczne 1.15)."""
    zawieszka_czas(st, t, tekst, t0=t0, trwanie=trwanie, x=x, y=y)


def okrzyk(st, t, tekst, x, y, t0, trwanie=1.6, styl="czerwony"):
    """Papierowa tabliczka reakcji/okrzyku zawieszona na nitce (Wytyczne 1.20, 1.35)."""
    dt = t - t0
    if dt < 0 or dt > trwanie + 0.45:
        return
    k = pr(dt, 0.0, 0.35) * (1.0 - pr(dt, trwanie, trwanie + 0.4))
    if k <= 0.02:
        return
    spr = Z0.tag(tekst, 36) if styl == "kremowy" else tabliczka(tekst, styl)
    p = P.rekwizyty + 0.025
    x_, y_ = _w_kadrze(st, x, y, p, spr.w * 48 / spr.h, wys=48)
    zawies(st, spr, x_, y_, p, k, t, 140 + len(tekst), f"okrzyk „{tekst}”", drop=360, sway=1.8, h=48,
           shadow=(4, 6, 6, 0.45), blur=0)


def para(st, t, x, y, p=P.rekwizyty, n=5, wys=120, szer=24, okres=2.2, alpha=0.55, seed=1, h=28, tint=(0.94, 0.94, 0.92)):
    """Papierowe obłoczki pary z kółek bibuły (Z0.prop('kulka'))."""
    spr = Z0.prop("kulka")
    for j in range(n):
        f = (t / okres + j / n + _rnd(seed + j)) % 1.0
        yy = y - wys * f
        xx = x + math.sin(f * 6.0 + seed + j) * szer
        st.put(spr, xx, yy, p, h=h * (0.6 + 0.9 * f), anchor=(0.5, 0.5),
               alpha=alpha * math.sin(math.pi * f), tint=tint, shadow=None, z=0.04 + j * 0.001)


def dym(st, t, x, y, p=P.rekwizyty - 0.01, skala=1.0, seed=1, ile=6):
    """Gęste jasne papierowe obłoczki dymu na ciemnym tle z miękkim cieniem."""
    para(st, t, x, y, p=p, n=ile, wys=150 * skala, szer=26 * skala, okres=1.8, alpha=0.82, seed=seed,
         h=46 * skala, tint=(0.94, 0.96, 0.98))


def iskry(st, t, t0, x, y, p=P.rekwizyty, seed=1, col=(1.0, 0.86, 0.35)):
    """Rozbłysk papierowych gwiazdek z bibuły po uderzeniu lub zdarzeniu."""
    dt = t - t0
    if not (0.0 <= dt <= 0.78):
        return
    sp = Z0.prop("gwiazdka")
    for k in range(8):
        ang = k * (math.tau / 8) + _rnd(seed + k) * 0.5
        spd = 130 + 110 * _rnd(seed * 3 + k)
        xx = x + math.cos(ang) * spd * dt
        yy = y + math.sin(ang) * spd * dt + 190 * dt * dt
        al = max(0.0, 1.0 - dt / 0.78)
        st.put(sp, xx, yy, p, h=20 * (1 - 0.35 * dt), anchor=(0.5, 0.5),
               rot=dt * 240 + k * 40, alpha=al, tint=col, shadow=(2, 3, 3, 0.35), z=0.4)


def swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.0)):
    """Końcowe światło sceny (barwa i jasność całej klatki z lekkim migotaniem lampy); w scenach poważnych chłodniejsze."""
    pw = 0.45 if w.powaga else 0.0
    st.grade = (extra[0] * lerp(1.0, 0.92, pw), extra[1] * lerp(1.0, 0.94, pw), extra[2])
    st.dim = dim * (1.0 + 0.012 * noise(t, 5, 5.0))
