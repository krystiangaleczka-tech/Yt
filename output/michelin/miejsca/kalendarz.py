"""Ściana z kalendarzem: cztery grube miesiące czekania i rok, który spada szybciej, niż zdąży go policzyć zegar w oponie."""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, sl

MIES = ("SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER", "JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY", "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER")


@KL.klocek
def kartka_kal(i=0, gruba=False, seed=3001):
    """Kartka kalendarza z nazwą miesiąca i kratką dni."""
    w, h = 240, 250
    im = KL.sklej(w, h, ([(KL.R(8, 10, w, h), (214, 204, 184), dict(edge=2))] if gruba else []) + [(KL.R(3, 3, w - 6, h - 6), (248, 244, 234), dict(edge=2, kind="gladki")), (KL.R(3, 3, w - 6, 58), (192, 57, 43), dict(edge=1))], seed + i)

    def rys(d):
        naz = MIES[i % len(MIES)]
        KL.napis(d, (w / 2 - 2, 31), naz, min(34, 250 / len(naz)), (250, 242, 226), waga=900)
        for r in range(5):
            for c in range(7):
                x, y = 22 + c * 28, 76 + r * 32
                d.rectangle([x, y, x + 20, y + 22], outline=(170, 160, 146, 255), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def rama_kal(seed=3003):
    w, h = 320, 340
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (138, 100, 74), dict(edge=3, shade=0.1)), (KL.R(24, 24, w - 24, h - 24), (236, 230, 218), dict(edge=2, kind="gladki"))], seed)
    return im


@KL.klocek
def deska_zawiesia(seed=3005):
    return KL.sklej(320, 40, [(KL.R(3, 3, 317, 37), (138, 100, 74), dict(edge=3))] + [(KL.E(x, 20, 7, 7), (206, 168, 94), dict(edge=1)) for x in (80, 160, 240)], seed)


PORY = ((214, 180, 150), (186, 204, 226), (204, 222, 186), (240, 222, 170), (207, 195, 216))


def s_b_pozwolenie(st, w, t, T):
    tf, to = sl("b_pozwolenie", "four"), sl("b_pozwolenie", "one")
    A.kadr(st, t, T, "Z", na=(640, 334), do=(640, 392), typ_do="PS", ruch_="przejazd", od=0.0, przez=T, seed=49, wejscie=(0, -30, 0.8))
    W.wnetrze(st, (207, 195, 216), wzor="gladka", gzyms=(-20, (150, 132, 160)), boaz=(500, (170, 154, 180), "plyciny"), cokol=(574, (130, 114, 140)), podl=("deski", (166, 146, 150)), seed=3007)
    # światło czterech pór roku przebiega przez ścianę
    f = t / to * 4 if t < to else 4.0
    i0 = min(3, int(f))
    kol = KL.mix(PORY[i0], PORY[i0 + 1], A.gladko(W.clamp(f - i0))) if f < 4 else PORY[4]
    W.poswiata(st, 640, 330, 1300, W.P_SC + 0.002, 0.34, tuple(c / 255 for c in kol))
    st.put(KL.spr("okno na ścianie", KL.sklej(200, 260, [(KL.P([(0, 0), (92, 0), (92, 124), (0, 124)]), (255, 255, 255), dict(cien=0.0, edge=0)), (KL.P([(106, 0), (200, 0), (200, 124), (106, 124)]), (255, 255, 255), dict(cien=0.0, edge=0)), (KL.P([(0, 138), (92, 138), (92, 260), (0, 260)]), (255, 255, 255), dict(cien=0.0, edge=0)), (KL.P([(106, 138), (200, 138), (200, 260), (106, 260)]), (255, 255, 255), dict(cien=0.0, edge=0))], 3009), rim=0), 200 + 900 * ((f * 0.5) % 1.0) if f < 4 else 1010, 330, W.P_SC + 0.003, w=230, anchor=(0.5, 0.5), rot=8, alpha=0.24, tint=tuple(c / 255 for c in kol), shadow=None)
    kx, ky = 640, 262  # środek górnej krawędzi kartek
    # zegar w oponie
    zx, zy = 640, 158
    W.rz(st, t, "tarcza zegara", KL.zegar_tarcza(150, (60, 50, 44), (244, 240, 232), seed=3011), zx, zy, w=90, p=W.P_SC + 0.012, anchor=(0.5, 0.5), rodzaj="dekoracja")
    W.opona(st, t, "opona rama zegara", zx, zy, 136, p=W.P_SC + 0.014, felga="pusta")
    ob = (9.0 * min(t, to) + 0.35 * max(0.0, t - to))
    tyk = math.floor(ob * 4) / 4 if t > to else ob
    for a, L, gr in ((tyk, 29, 4), (tyk / 12 + 1.0, 19, 6)):
        W.nitka(st, t, "wskazówki zegara", [(zx, zy), (zx + L * math.sin(a), zy - L * math.cos(a))], W.P_SC + 0.016, width=gr, color=(60, 46, 42), alpha=1.0)
    p = W.P_SC + 0.02
    W.rz(st, t, "rama kalendarza", rama_kal(), kx, ky - 22, w=258, p=p, anchor=(0.5, 0.0), rodzaj="dekoracja")
    # harmonogram: 4 grube miesiące do „four”, potem 12 cienkich kartek roku do „one”
    CZ = [-0.1, 0.24, 0.5, tf] + [tf + 0.55 + (to - tf - 1.0) * (i / 11) ** 0.85 for i in range(11)]
    n = sum(1 for c in CZ if t >= c)
    if n < 15:
        W.rz(st, t, "kartka na wierzchu", kartka_kal(n, gruba=n < 4), kx + 2, ky, w=196, p=p + 0.002, anchor=(0.5, 0.0), rodzaj="rzecz")
    # kartki w locie i na zaspie
    def zaspa_y(x):  # noqa: E306
        return 676 - 62 * math.exp(-((x - 640) / 210) ** 2)
    W.rz(st, t, "zaspa z papieru", zaspa_papier(), 640, 704, w=640, p=W.P_LALKI - 0.012, rodzaj="dekoracja")
    for i, c in enumerate(CZ):
        if t < c:
            continue
        r = KL.random.Random(300 + i)
        dl = 0.62 if i < 4 else 0.85
        q = (t - c) / dl
        x1 = 640 + (r.uniform(-190, 190) if i != 3 else 30)
        y1 = zaspa_y(x1) + r.uniform(-10, 8)
        img = kartka_kal(i, gruba=i < 4)
        if q < 1:
            x = kx + (x1 - kx) * q + 46 * math.sin(q * 6 + i) * (1 - q) * (i > 3)
            y = ky + 110 + (y1 - ky - 110) * q ** (1.9 if i < 4 else 1.3)
            W.rz(st, t, f"kartka {i + 1}", img, x, y, w=196 - 26 * q, p=W.P_LALKI - 0.02 + 0.03 * min(1, q * 2) + 0.0002 * i, anchor=(0.5, 0.5), rot=(r.uniform(-60, 60)) * q, sy=max(0.3, abs(math.cos(q * (2.2 if i < 4 else 5)))))
        else:
            os_ = 7 * math.exp(-9 * (t - c - dl)) * (i == 3)
            W.rz(st, t, f"kartka {i + 1}", img, x1, y1 - os_, w=170, p=W.P_LALKI - 0.010 + 0.0003 * i, anchor=(0.5, 0.5), rot=r.uniform(-60, 60), sy=0.42)
    # ostatnia kartka wolności: zwija się w rulon i chowa za ramę
    if n >= 15:
        k = A.gladko(A.okno(t, to - 0.35, to + 0.55))
        ch = A.gladko(A.okno(t, to + 0.6, to + 0.95))
        if ch < 1:
            W.rz(st, t, "ostatnia kartka", kartka_kal(15), kx + 2, ky, w=196, p=p + 0.002, anchor=(0.5, 0.0), sy=max(0.03, 1 - k))
            yr = ky + 196 * 250 / 240 * (1 - k) - 30 * ch
            W.rz(st, t, "rulon kartki", rulonik(), kx + 2, yr, w=204, p=p + 0.0024 if ch <= 0 else p - 0.001, anchor=(0.5, 0.5), sy=0.6 + 0.4 * k)
    W.rz(st, t, "deska kalendarza", deska_zawiesia(), kx, ky - 26, w=264, p=p + 0.004, anchor=(0.5, 0.0), rodzaj="dekoracja")
    # cisza: jedna zapomniana kartka
    c = T - 2.55
    if t > c:
        q = W.clamp((t - c) / 1.75)
        x = 470 + 60 * math.sin(q * 9) * (1 - q) + 70 * q
        y = 30 + (zaspa_y(560) - 14 - 30) * q
        W.rz(st, t, "kartka w ciszy", kartka_kal(4), x, y, w=130 - 14 * q, p=W.P_LALKI + 0.004, anchor=(0.5, 0.5), rot=26 * math.sin(q * 9) * (1 - q) - 12 * q, sy=1 - 0.55 * q)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.04 - 0.08 * A.okno(t, to + 0.6, to + 1.2), extra=(1.0, 1.0, 1.0))


@KL.klocek
def rulonik(seed=3021):
    return KL.sklej(250, 36, [(KL.R(8, 4, 242, 32), (240, 234, 220), dict(edge=2, shade=0.3)), (KL.E(9, 18, 7, 14), (192, 57, 43), dict(edge=1)), (KL.E(241, 18, 7, 14), (192, 57, 43), dict(edge=1))], seed)


@KL.klocek
def zaspa_papier(seed=3023):
    """Zaspa ze zgniecionych, białych kartek."""
    w, h = 700, 120
    r = KL.random.Random(seed)
    parts = [(KL.P([(0, h)] + [(w * i / 20, h - 6 - 96 * math.exp(-((i - 10) / 5.2) ** 2) + r.uniform(-4, 4)) for i in range(21)] + [(w, h)]), (232, 226, 214), dict(edge=2, contrast=0.8))]
    for i in range(26):
        x = r.uniform(110, w - 110)
        y = h - 100 * math.exp(-((x / w * 20 - 10) / 5.2) ** 2) * r.uniform(0.2, 0.95)
        a = r.uniform(0, 3)
        parts.append((KL.P([(x + 32 * math.cos(a + g), y + 15 * math.sin(a + g)) for g in (0, 1.4, 3.14, 4.6)]), r.choice(((248, 244, 234), (240, 234, 222), (252, 250, 244))), dict(edge=1, cien=0.3)))
    return KL.sklej(w, h, parts, seed)
