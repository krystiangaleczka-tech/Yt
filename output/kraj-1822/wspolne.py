"""Wspólne części ujęć filmu „Kraj 1822”: szybkie kładzenie wycinków, bohater z obiema rękami, wykończenie kadru, pamięć arkuszy na moduł."""
import hashlib
import inspect
import math
import os
import pickle
from functools import lru_cache, wraps
from pathlib import Path

import numpy as np
import rysunki_kraj as D
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter
from rysunki_kraj import R

import bohater_wersje as B3
from silnik import BAZA, FPS, H, INK, Q, W, Z0, Kamera, Spr, back, cien, clamp, drga, ease, lerp, lokiec, obrys, pr, szum, tor, wej, wyh, zrob  # noqa: F401

HERE = Path(__file__).resolve().parent
OW, OH, SK = int(W * Q), int(H * Q), R.SK
LU, LF = R.L.LU * SK, R.L.LF * SK
Arkusz, krzywa, sh, elipsa, rura = B3.Arkusz, B3.krzywa, B3.sh, B3.elipsa, B3.rura
SK3 = B3.SK3


SUCHO = None  # lista: próba na sucho zbiera potrzebne arkusze (film.rozgrzej), nic nie rysuje
PUSTY = Spr(Image.new("RGBA", (4, 4)), 1.0, 2, 2)


_m = HERE.parent / "milioner-1945"
KAT = HERE / "build" / ("ark_" + hashlib.md5(b"".join((_m / f).read_bytes() for f in ("silnik.py", "lalka_baza.py", "bohater_wersje.py"))).hexdigest()[:8])  # bez Q: wycinki nie zależą od rozdzielczości


def arkusz(zalezy=""):
    """Pamięć arkuszy: klucz = kod rysunku + argumenty + `zalezy` (dane, z których rysunek korzysta), więc poprawka jednego nie przelicza reszty."""
    kat = KAT

    def deko(f):
        kod = inspect.getsource(f) + zalezy

        @wraps(f)
        def h(*a):
            return g(*a) if SUCHO is None else g.__wrapped__(*a)

        @lru_cache(None)
        def g(*a):
            if SUCHO is not None:
                SUCHO.append((f.__module__, f.__name__, a))
                return PUSTY
            p = kat / (f.__name__ + "_" + hashlib.md5((kod + repr(a)).encode()).hexdigest()[:10] + ".pkl")
            if p.exists():
                return pickle.loads(p.read_bytes())
            w = f(*a)
            kat.mkdir(parents=True, exist_ok=True)
            t = p.with_suffix(f".{os.getpid()}")
            t.write_bytes(pickle.dumps(w))
            os.replace(t, p)
            return w
        return h
    return deko


_pre = {}


def klad(can, s, x, y, kam, par=1.0, rot=0.0, sx=1.0, sy=1.0, alfa=1.0):
    """Jak silnik.klad, tylko szybciej: wycinek raz przeliczony na barwy z przezroczystością, próbkowanie dwuliniowe."""
    if SUCHO is not None:
        return
    if isinstance(s, list):
        s = s[0]
    X, Y = kam.pkt(x, y, par)
    k = kam.zp(par) * Q / s.ppu
    r = math.radians(rot)
    c, si = math.cos(r), math.sin(r)
    kx, ky = k * sx, k * sy
    if abs(kx) < 1e-3 or abs(ky) < 1e-3 or alfa <= 0:
        return
    a, b, d, e = c * kx, -si * ky, si * kx, c * ky
    w, h = s.im.size
    xs, ys = zip(*((X + a * (u - s.ax) + b * (v - s.ay), Y + d * (u - s.ax) + e * (v - s.ay)) for u, v in ((0, 0), (w, 0), (0, h), (w, h))))
    x0, y0, x1, y1 = max(0, int(min(xs))), max(0, int(min(ys))), min(can.size[0], int(max(xs)) + 1), min(can.size[1], int(max(ys)) + 1)
    if x1 <= x0 or y1 <= y0:
        return
    det = a * e - b * d
    ia, ib, id_, ie = e / det, -b / det, -d / det, a / det
    ox, oy = x0 - X, y0 - Y
    p = _pre.get(id(s))
    if p is None:
        p = _pre[id(s)] = (s, s.im.convert("RGBa"))
    t = p[1].transform((x1 - x0, y1 - y0), Image.AFFINE, (ia, ib, s.ax + ia * ox + ib * oy, id_, ie, s.ay + id_ * ox + ie * oy), Image.BILINEAR).convert("RGBA")
    if alfa < 1:
        t.putalpha(t.getchannel("A").point(lambda q: int(q * alfa)))
    can.alpha_composite(t, (x0, y0))


warstwa = lambda can: Image.new("RGBA", can.size, (0, 0, 0, 0))


def wklej(im, mal, x, y, c=0.3):
    """Mały wycinek (własny arkusz) z cieniem w punkcie (x, y) dużego arkusza; dla wielu drobnych rzeczy, bo kawalek liczy cały arkusz."""
    X, Y, k = int(x * 3), int(y * 3), 6
    z = Image.new("RGBA", mal.size, (14, 12, 20, 0))
    z.putalpha(mal.getchannel("A").point(lambda q: int(q * c)))
    for w, dx in ((z, k), (mal, 0)):
        x0, y0 = X + dx, Y + dx
        if x0 < 0 or y0 < 0:
            w = w.crop((max(0, -x0), max(0, -y0), w.size[0], w.size[1]))
            x0, y0 = max(0, x0), max(0, y0)
        if w.size[0] > 0 and w.size[1] > 0 and x0 < im.size[0] and y0 < im.size[1]:
            im.alpha_composite(w, (x0, y0))
    return im


# ---------- ręka bohatera z otwartą dłonią ----------
RY = arkusz()


@RY
def przed_otwarta():
    """Przedramię bohatera zakończone otwartą dłonią. Zawias jak w czesc3('przed')."""
    A = Arkusz(160, 300, 80, 45)
    d, w0, w1 = B3.LF3 - 34, 45, 36
    B3.otwarta(A, 0, B3.LF3 - 4, 0, 1.3, B3.SKORA, n=4)
    rek = krzywa([(-w0 / 2, 0), (-w0 * 0.36, -w0 * 0.4), (0, -w0 / 2), (w0 * 0.36, -w0 * 0.4), (w0 / 2, 0), ((w0 + w1) / 4, d / 2), (w1 / 2, d), (-w1 / 2, d), (-(w0 + w1) / 4, d / 2)], 8)
    m = A.wyc(rek, sh(B3.BLUZA, 0.97), 2.4, 3, "gnieciony", bez=(0, 0, 36))
    A.kreski([[(w0 * 0.42 - j * 0.4, 34 + j * 11), (w0 * 0.10 - j * 0.3, 41 + j * 11)] for j in range(7)], 2.2, sh(B3.BLUZA, 0.4), m, 210)
    A.wyc([(-22, d - 8), (22, d - 8), (21, d + 12), (-21, d + 12)], sh(B3.BLUZA, 0.78), 2.2, 2)
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


@RY
def nogi_siedzi():
    """Nogi siedzącego bohatera od przodu (uda w skrócie, buty na ziemi). Kotwica: środek pasa."""
    A = Arkusz(420, 330, 210, 40)
    for z in (-1, 1):
        q = [(z * 6, -16), (z * 66, -18), (z * 92, 30), (z * 104, 84), (z * 96, 116), (z * 46, 118), (z * 30, 60), (z * 4, 34)]
        m = A.wyc(krzywa(q, 6), B3.CZARNE, 2.4, 3, "gnieciony")
        A.kreski([[(z * (62 + j * 4), 20 + j * 13), (z * (82 + j * 3), 14 + j * 13)] for j in range(6)], 2.2, sh(B3.CZARNE, 0.4), m, 210)
        m = A.wyc([(z * 48, 96), (z * 100, 94), (z * 96, 226), (z * 60, 228)], sh(B3.CZARNE, 1.15), 2.4, 3, "gnieciony")
        A.kreski([[(z * 74, 120 + j * 14), (z * 92, 114 + j * 14)] for j in range(7)], 2.2, sh(B3.CZARNE, 0.4), m, 210)
        A.wyc(krzywa([(z * 50, 224), (z * 74, 214), (z * 104, 222), (z * 124, 250), (z * 116, 270), (z * 52, 270), (z * 42, 250)], 7), B3.BUT, 2.4, 3)
        A.linia([(z * 50, 260), (z * 118, 260)], 2.4, sh(B3.BUT, 0.55))
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


@RY
def nogi_ziemia():
    """Nogi człowieka, który siedzi na ziemi, wyciągnięte do widza: podeszwy na wierzchu. Kotwica: środek pasa."""
    A = Arkusz(460, 230, 230, 60)
    for z in (-1, 1):
        m = A.wyc(krzywa([(z * 4, -20), (z * 70, -30), (z * 128, 20), (z * 150, 76), (z * 96, 108), (z * 40, 60)], 7), B3.CZARNE, 2.4, 3, "gnieciony")
        A.kreski([[(z * (84 + j * 8), 0 + j * 10), (z * (104 + j * 7), -4 + j * 10)] for j in range(7)], 2.2, sh(B3.CZARNE, 0.4), m, 210)
        q = B3.obrot(krzywa([(0, -50), (26, -40), (30, 0), (24, 44), (0, 54), (-24, 44), (-30, 0), (-26, -40)], 7), z * 14, z * 134, 88)
        A.wyc(q, sh(B3.BUT, 0.92), 2.6, 3)
        A.linia(B3.obrot([(-22, 18), (22, 18)], z * 14, z * 134, 88), 2.6, sh(B3.BUT, 0.5))
        for j in range(4):
            A.linia(B3.obrot([(-17, -30 + j * 11), (17, -30 + j * 11)], z * 14, z * 134, 88), 2.2, sh(B3.BUT, 0.62))
    return zrob(A.im, (A.ox, A.oy), SK3, kontur=0, cien_=False)[0]


def gl(*a):
    """Głowa bohatera (arkusz z rysunki.py), widoczna też dla próby na sucho."""
    if SUCHO is not None:
        SUCHO.append(("wspolne", "gl", a))
        return PUSTY
    return R.bohater("glowa", *a)


# ---------- łokieć ----------
SPOCZ = lambda x, y, znak, s: (x + znak * 124 * s, y + 38 * s)  # dłoń w spoczynku: luźno przy biodrze
ZGIECIA = []  # (lalka, ręka, wygięcie −1…1 po stronie zewnętrznej) z ostatniej klatki; czyta to kontrola_rak.py


def reka_ik(kto, bark, cel, lu, lf, znak):
    """Łokieć zawsze na zewnątrz albo w dół, nigdy do środka ciała (reżyser 31.12.2026: „nigdy nie wygina ręki do środka”). znak: 1 ręka z prawej strony kadru, −1 z lewej.
    Ręka opuszczona: łokieć na zewnątrz; podniesiona albo wyciągnięta w bok: łokieć w dół. Stronę wyznacza kierunek dłoni, ujęcie jej nie podaje. Przejście jest płynne i trwa ok. 20 stopni."""
    dx, dy = cel[0] - bark[0], cel[1] - bark[1]
    d = max(1e-3, math.hypot(dx, dy))
    kat = math.atan2(dy, dx * znak)  # kierunek dłoni: 0 = na zewnątrz, dodatni = w dół
    e = min(d, (lu + lf) * 0.999)
    ugi = math.acos(clamp((lu * lu + e * e - lf * lf) / (2 * lu * e), -1, 1))
    # łokieć w dole tylko wtedy, gdy nie wchodzi przy tym pod bark, do tułowia; inaczej zostaje na zewnątrz
    k = clamp(min((dx * znak - dy) / d / 0.25, (math.cos(kat + ugi) + 0.05) / 0.12), -1, 1)
    lok, dlon, k1, k2 = lokiec(bark, cel, lu, lf, znak * k)
    ux, uy = (dlon[0] - bark[0]) / d, (dlon[1] - bark[1]) / d
    w = (lok[1] - bark[1]) * ux - (lok[0] - bark[0]) * uy  # odchylenie łokcia w poprzek linii bark–dłoń
    px, py = -uy * w * znak, ux * w
    ZGIECIA.append((kto, "P" if znak > 0 else "L", abs(k), (px > -2 if uy > 0.72 else py > -2 or px > 0) and (lok[0] - bark[0]) * znak > min(0, (dlon[0] - bark[0]) * znak) - 0.05 * (lu + lf), d / (lu + lf)))
    return lok, dlon, k1, k2


# ---------- bohater ----------
def bohater(can, t, v, kam, x, y, p, pomiedzy=None, cienie=True):
    """Bohater z pasem w (x, y). p: dy, sq, lean, grot, mina, wz, mrug, P / L = (punkt dłoni, …) albo brak = spoczynek, dP / dL = "piesc" | "otwarta",
    tyl = ręce schowane za rzeczą z `pomiedzy`, zza = przedramię za rzeczą, a na wierzchu sama pięść (trzyma brzeg),
    cala = na wierzchu cała ręka od barku (obejmuje rzecz z `pomiedzy`),
    s = skala, kap = czupryna pod kapeluszem, nogi = siedzi. pomiedzy(w, info): rysuje rzeczy między tułowiem a przedramionami."""
    dy, sq, lean, grot, s = (p.get(k, d) for k, d in (("dy", 0), ("sq", 0), ("lean", 0), ("grot", 0), ("s", 1.0)))
    y += dy
    sx, sy, r = s * (1 - 0.7 * sq), s * (1 + sq), math.radians(lean)

    def pk(u, w):
        a, b = u * sx, w * sy
        return x + a * math.cos(r) - b * math.sin(r), y + a * math.sin(r) + b * math.cos(r)

    bl, bp, szy = pk(-98, -300), pk(98, -300), pk(0, -416)
    w = warstwa(can)
    if p.get("nogi"):
        klad(w, {"siedzi": nogi_siedzi, "ziemia": nogi_ziemia}[p["nogi"]](), x, y, kam, 1, 0, s, s)
    klad(w, R.bohater("tulow"), x, y, kam, 1, lean, sx, sy)
    rece = {}
    for znak, bark, kl, dl in ((1, bp, "P", p.get("dP", "piesc")), (-1, bl, "L", p.get("dL", "piesc"))):
        cel = (p.get(kl) or (SPOCZ(x, y, znak, s),))[0]
        lok, dlon, k1, k2 = reka_ik("bohater", bark, cel, LU * s, LF * s, znak)
        if kl not in p.get("cala", ""):
            klad(w, R.bohater("ramie"), *bark, kam, 1, k1, znak * s, s)
        rece[kl] = dict(bark=bark, k1=k1, lok=lok, dlon=dlon, kat=k2, dl=dl, znak=znak, przod=bool(p.get(kl)) and kl not in p.get("tyl", "") + p.get("zza", ""))  # tyl: "L", "P" albo "LP" = ręka za tym, co przed nim
        if not rece[kl]["przod"]:
            klad(w, R.bohater("przed", "piesc") if dl == "piesc" or not p.get(kl) else przed_otwarta(), *lok, kam, 1, k2, znak * s, s)
    klad(w, R.bohater("kaptur"), x, y, kam, 1, lean, sx, sy)
    klad(w, gl(p.get("mina", "neutral"), p.get("wz", (0, 0)), p.get("mrug", False), p.get("kap", False)), *szy, kam, 1, lean + grot, s * (1 - 0.5 * sq), s * (1 + 0.9 * sq))
    w = obrys(w, 2.5 * Q * s, v)
    can.alpha_composite(cien(w, (9 * Q * s, 13 * Q * s), 9 * Q * s, 0.40) if cienie else w)
    rl = math.radians(lean + grot)
    info = dict(rece=rece, szyja=szy, czub=(szy[0] + math.sin(rl) * 266 * sy, szy[1] - math.cos(rl) * 266 * sy, lean + grot))
    if pomiedzy:
        pomiedzy(can, info)
    for kl in ("L", "P"):
        q = rece[kl]
        if not q["przod"] and kl not in p.get("zza", ""):
            continue
        w = warstwa(can)
        if kl in p.get("cala", ""):
            klad(w, R.bohater("ramie"), *q["bark"], kam, 1, q["k1"], q["znak"] * s, s)
        klad(w, R.bohater("przed", "piesc") if q["dl"] == "piesc" else przed_otwarta(), *q["lok"], kam, 1, q["kat"], q["znak"] * s, s)
        m = Image.new("L", can.size, 255)
        X, Y = kam.pkt(*q["lok"])
        rr = 62 * Q * kam.zp(1) * s
        if kl in p.get("cala", ""):
            rr = 0
        if not q["przod"]:  # sama pięść: przedramię do mankietu wycięte
            rr = (LF - 34) * Q * kam.zp(1) * s
            mm = Image.new("L", can.size, 255)
            ImageDraw.Draw(mm).ellipse([X - rr, Y - rr, X + rr, Y + rr], fill=0)
            w.putalpha(ImageChops.multiply(w.getchannel("A"), mm))
            rr = 0
        ImageDraw.Draw(m).ellipse([X - rr, Y - rr, X + rr, Y + rr], fill=0)
        can.alpha_composite(cien(obrys(w, 2.5 * Q * s, v, maska=m.filter(ImageFilter.GaussianBlur(9 * Q))), (6 * Q * s, 9 * Q * s), 6 * Q * s, 0.34))
    return info


# ---------- kadr ----------
def sznur(can, kam, a, b, gr=3.4, kol=(228, 206, 160), par=1.0, ugiecie=0.0):
    p = [kam.pkt(lerp(a[0], b[0], j / 12) + ugiecie * math.sin(math.pi * j / 12), lerp(a[1], b[1], j / 12), par) for j in range(13)]
    d = ImageDraw.Draw(can)
    d.line(p, fill=INK + (255,), width=round((gr + 3.4) * Q * 0.8), joint="curve")
    d.line(p, fill=kol + (255,), width=max(1, round(gr * Q * 0.8)), joint="curve")


def plotno(kol, seed):
    """Niebo albo ściana z gniecionego papieru na cały kadr."""
    can = Image.new("RGBA", (OW, OH), kol + (255,))
    can.paste(R.tlo_papier(kol, seed).crop((60, 60, 60 + OW, 60 + OH)), (0, 0))
    return can


@lru_cache(None)
def _winieta(kol, sila):
    y, x = np.mgrid[0:OH, 0:OW]
    r = np.hypot((x / OW - 0.5) * 1.05, (y / OH - 0.5) * 0.95)
    w = Image.new("RGBA", (OW, OH), kol + (0,))
    w.putalpha(Image.fromarray((np.clip((r - 0.34) / 0.42, 0, 1) ** 1.6 * sila).astype(np.uint8)))
    return w


def winieta(can, kol=(26, 14, 34), sila=150):
    can.alpha_composite(_winieta(kol, sila))


def rampa(can, kam):
    klad(can, D.rampa(), 400 + max(-180, min(180, 0.3 * (400 - kam.x))), 1000, Kamera(), 1, 0, 1.2)


def koniec(can, kam, jasn=1.0):
    rampa(can, kam)
    im = ImageEnhance.Color(can.convert("RGB")).enhance(1.14)
    return im if jasn >= 1 else ImageEnhance.Brightness(im).enhance(jasn)


mrugniecie = lambda t, *kiedy: any(a <= t < a + 0.125 for a in kiedy)
