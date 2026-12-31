"""Ludzie w tle i w kolejkach z gotowych wycinków oraz rzeczy wspólne dla ujęć 10–28: kapelusz z piórami, banknoty, monety, obligacja, licznik."""
import math

import ludzie as LD
import ruch as M
import rzeczy as RZ
from rysunki_kraj import ATRAMENT, CZERW, KREM, ZLOTO, hat, kawalek, klej, napis, nowy, pr_, px
from wspolne import Image, ImageDraw, Q, SK3, arkusz, back, clamp, klad, krzywa, lerp, obrys, pr, sh, warstwa, wej, wyh, zrob

RY = arkusz()


# ---------- papiery i pieniądze ----------
@RY
def funt():
    """Banknot £10. Kotwica: środek dolnej krawędzi."""
    im = kawalek(150, 92, [(8, 14), (142, 6), (144, 78), (10, 86)], (250, 246, 232), 321, "gladki", edge=3)
    RZ.kr(im, [((18, 22), (134, 15)), ((134, 15), (136, 70)), ((136, 70), (19, 77)), ((19, 77), (18, 22))], (70, 66, 80), 0.9, 2.4)
    napis(im, "£10", 77, 46, 42, (54, 50, 66))
    return zrob(im, (76, 80), 1.0, kontur=2.4)[0]


@RY
def moneta(v=0):
    """Złoty suweren. Kotwica: środek. v: 0 z przodu, 1 z boku."""
    rx = (17, 6)[v]
    im = kawalek(50, 50, RZ.elipsa_(25, 25, rx, 17), ZLOTO, 401 + v, "gladki", edge=3)
    if not v:
        im = klej(im, kawalek(50, 50, RZ.elipsa_(25, 25, 10, 10), (246, 210, 112), 403, "gladki", edge=1), 0.2)
    return zrob(im, (25, 25), 1.0, kontur=2.2)[0]


@RY
def kupka(v=0):
    """Kupka złotych monet. Kotwica: środek dołu."""
    w, h = 230, 120
    im = nowy(w, h)
    for j, (x, y) in enumerate(((40, 100), (76, 102), (114, 104), (152, 102), (190, 100), (58, 84), (96, 84), (134, 84), (172, 84), (78, 66), (116, 64), (152, 66), (98, 46), (134, 46), (116, 30))[:(15, 9)[v]]):
        im = klej(im, kawalek(w, h, RZ.elipsa_(x, y, 24, 12), (ZLOTO, (238, 196, 92))[j % 2], 411 + j, "gladki", edge=3), 0.35)
    return zrob(im, (115, 114), 1.0, kontur=2.6)[0]


@RY
def plik(n=5):
    """Plik banknotów Poyais przewiązany wstążką. Kotwica: środek dołu."""
    w, h = 240, 60 + 10 * n
    im = nowy(w, h)
    for j in range(n):
        y = h - 24 - 10 * j
        dx = (j * 7) % 9 - 4
        im = klej(im, kawalek(w, h, [(16 + dx, y - 26), (224 + dx, y - 26), (232 + dx, y + 14), (8 + dx, y + 14)], ((244, 234, 206), (232, 220, 188))[j % 2], 431 + j, "gladki", edge=2), 0.25)
    y = h - 24 - 10 * (n - 1)
    RZ.kr(im, [((26, y - 18), (214, y - 18)), ((214, y - 18), (220, y + 7)), ((220, y + 7), (20, y + 7)), ((20, y + 7), (26, y - 18))], (64, 118, 84), 1, 3)
    napis(im, "POYAIS", 106, y - 6, 23, (48, 84, 62))
    im = klej(im, kawalek(w, h, [(192, y - 28), (212, y - 28), (217, h - 8), (190, h - 8)], CZERW, 441, "gladki", edge=2), 0.25)
    return zrob(im, (w / 2, h - 8), 1.0, kontur=2.6)[0]


@RY
def obligacja():
    """Obligacja Poyais na 6 % z kuponami i pieczęcią. Kotwica: środek."""
    w, h, cx = 420, 330, 210
    im = kawalek(w, h, pr_(10, 10, w - 10, h - 10), (248, 238, 206), 451, "gladki", edge=5)
    for a in (22, 32):
        RZ.kr(im, [((a, a), (w - a, a)), ((w - a, a), (w - a, h - a)), ((w - a, h - a), (a, h - a)), ((a, h - a), (a, a))], (150, 92, 40), 0.9, 3)
    napis(im, "POYAIS", cx, 74, 62, (38, 78, 58))
    napis(im, "£100", 128, 142, 52, ATRAMENT)
    napis(im, "6%", 292, 142, 62, CZERW)
    RZ.kr(im, [((56, 192 + j * 18), (270 - 50 * (j == 4), 192 + j * 18)) for j in range(5)], ATRAMENT, 0.55, 3)
    s = RZ.pieczec(120)
    k = 0.40 * px(1000) / 1000 / s.ppu
    m = s.im.resize((round(s.im.size[0] * k), round(s.im.size[1] * k)), Image.LANCZOS)
    l = Image.new("RGBA", im.size, (0, 0, 0, 0))
    l.paste(m, (px(328) - m.size[0] // 2, px(242) - m.size[1] // 2))
    im.alpha_composite(l)
    return zrob(im, (cx, h / 2), 1.0, kontur=2.8)[0]


@RY
def karta(txt, r=74, kol=(250, 243, 222), farba=CZERW, w=270, h=130):
    """Karta z ceną albo hasłem. Kotwica: środek."""
    im = kawalek(w, h, pr_(8, 8, w - 8, h - 8), kol, 461 + len(txt), "gladki", edge=5)
    napis(im, txt, w / 2, h / 2 + 2, r, farba)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=2.8)[0]


# ---------- kapelusz z piórami ----------
@RY
def kapelusz():
    """Bikorn ze złotą lamówką, kokardą Poyais i trzema piórami. Kotwica: środek dolnej krawędzi (czoło)."""
    w, h, cx, y = 460, 420, 230, 380
    im = nowy(w, h)
    for j, (dx, a, dl, kol) in enumerate(((-34, -26, 236, (250, 246, 234)), (40, 22, 226, (64, 148, 84)), (4, -2, 268, (206, 58, 50)))):
        r = math.radians(a)
        c, z = math.sin(r), -math.cos(r)
        g, d = [], []
        for i in range(9):
            u = i / 8
            x0 = cx + dx + c * dl * u + 46 * (1 if a > 0 else -1) * u ** 3
            y0 = y - 84 + z * dl * u + 34 * u ** 3
            sz = 30 * math.sin(math.pi * min(1, 0.16 + u * 0.84)) + 3
            zz = 7 * (i % 2)
            g.append((x0 - sz - zz, y0 + 6))
            d.append((x0 + sz + zz, y0 - 6))
        im = klej(im, kawalek(w, h, krzywa(g + d[::-1], 3), kol, 471 + j, "gladki", edge=3))
        RZ.kr(im, [(((g[i][0] + d[i][0]) / 2, (g[i][1] + d[i][1]) / 2), ((g[i + 1][0] + d[i + 1][0]) / 2, (g[i + 1][1] + d[i + 1][1]) / 2)) for i in range(8)], sh(kol, 0.5), 0.9, 3.4)
        RZ.kr(im, [((g[i][0] + 8, g[i][1]), ((g[i][0] + d[i][0]) / 2, (g[i][1] + d[i][1]) / 2 + 12)) for i in range(1, 8)] + [((d[i][0] - 8, d[i][1]), ((g[i][0] + d[i][0]) / 2, (g[i][1] + d[i][1]) / 2 + 12)) for i in range(1, 8)], sh(kol, 0.62), 0.6, 2)
    q = krzywa([(cx - 206, y - 26), (cx - 150, y - 58), (cx - 92, y - 112), (cx, y - 136), (cx + 92, y - 112), (cx + 150, y - 58), (cx + 206, y - 26), (cx + 120, y - 6), (cx, y + 2), (cx - 120, y - 6)], 6)
    im = klej(im, kawalek(w, h, q, (44, 48, 74), 481, "gnieciony", edge=5))
    zl = krzywa([(cx - 204, y - 26), (cx - 150, y - 56), (cx - 92, y - 110), (cx, y - 134), (cx + 92, y - 110), (cx + 150, y - 56), (cx + 204, y - 26)], 6)[:-6]
    RZ.kr(im, list(zip(zl, zl[1:])), ZLOTO, 1, 9)
    hat(im, cx + 110, y - 92, 7, 6, 9, 14, -6, (20, 22, 38), 0.7, 2.2)
    for r_, k in ((30, (64, 148, 84)), (20, (250, 246, 232)), (9, ZLOTO)):
        im = klej(im, kawalek(w, h, RZ.elipsa_(cx, y - 62, r_, r_), k, 482 + r_, "gladki", edge=2), 0.3)
    return zrob(im, (cx, y), 1.0, kontur=2.8)[0]


def na_glowie(can, kam, info, s, wys=204, sk=0.62, rot=0.0, par=1.0, dy=0.0):
    """Kapelusz na głowie lalki; info z `M.cialo` / `M.cala`, s = skala lalki, rot = lean + grot."""
    x, y = info["szyja"]
    r = math.radians(rot)
    klad(can, kapelusz(), x + math.sin(r) * wys * s, y - math.cos(r) * wys * s + dy, kam, par, rot, sk * s, sk * s)


# ---------- ludzie z gotowych wycinków ----------
SW = 0.62
RECE = ("", "kasa", "gora", "walizka", "wor", "papier", "wskaz", "czolo", "machac")


@RY
def osoba(kto, faza=-1, mina="neutral", rece="", wz=0, mrug=False, lustro=1, q=Q):
    """Stojąca (faza −1) albo idąca w prawo (0–11) osoba z obsady. Kotwica: ziemia pod nią. lustro −1: osoba będzie odbita, więc napisy w dłoni odwrócone z góry."""
    s, x, zie = SW, 400, 1000
    KB = M._KB

    def rys(can):
        f = None if faza < 0 else faza / M.N_FAZ
        fa = 0 if f is None else 2 * math.pi * f
        y = zie - (M.BIODRO - 4) * s + (0 if f is None else 8 * s - 9 * s * abs(math.sin(fa)))
        wb = LD.OSOBY[kto]["w"] * SK3
        p = dict(s=s, mina=mina, mrug=mrug, wz=wz if wz else (1 if f is not None else 0), lean=0 if f is None else 4, grot=0 if f is None else 2.4 * math.sin(2 * fa) - 3)
        for kl, z in (("P", 1), ("L", -1)):
            m = math.sin(fa + (math.pi if z > 0 else 0))
            if f is not None:
                p[kl] = ((x + z * (wb + 30) * s + 58 * s * m, y + (20 - 30 * abs(m)) * s),)
        ust = lambda kl, a, b, d="piesc": p.update({kl: ((x + a * s, y + b * s),), "d" + kl: d})
        if rece == "gora":
            for kl, z in (("P", 1), ("L", -1)):
                ust(kl, z * (wb + 60), -500 + 40 * math.sin(fa + z), "otwarta")
        elif rece in ("kasa", "machac"):
            ust("P", wb + 72, -520, "piesc" if rece == "kasa" else "otwarta")
        elif rece == "walizka":
            ust("P", wb + 40, 34)
        elif rece == "wor":
            ust("P", 58, -120)
            ust("L", -58, -120)
        elif rece == "papier":
            ust("P", 70, -190)
            ust("L", -70, -190)
        elif rece == "wskaz":
            ust("P", wb + 236, -300, "otwarta")
        elif rece == "czolo":
            ust("P", wb + 30, -474, "otwarta")
        if LD.OSOBY[kto]["typ"] in ("szal", "toga") and kto != "dziecko":
            w = warstwa(can)
            for z in (1, -1):
                dx, dy, kb = M.krok((f or 0) + (0 if z < 0 else 0.5), 34, 18) if f is not None else (z * 26, 0, 0)
                klad(w, M.czesc_nogi(kto, "but"), x + dx * s, zie - M.KOST * s - dy * s, KB, 1, kb, s, s)
            klad(w, RZ.spodnica(kto), x, y, KB, 1, 0 if f is None else 3 * math.sin(fa), s, s)
            can.alpha_composite(obrys(w, 2.2 * Q * s, max(0, faza) % 3))
        else:
            M.nogi(can, max(0, faza) % 3, KB, kto, x, y, zie, s, dict(chod=f, kier=1, dlk=78, wys=42))

        def rzecz(c, info):
            d = info["rece"]["P"]["dlon"]
            l = info["rece"]["L"]["dlon"]
            if rece == "kasa":
                klad(c, funt(), d[0], d[1] - 8, KB, 1, 8, lustro * 0.95 * s * 1.5, 0.95 * s * 1.5)
            elif rece == "walizka":
                a = {"ojciec": 0, "matka": 1, "dziecko": 2, "lekarz": 1}.get(kto, 0)
                k = (1.5 if kto != "dziecko" else 1.2) * s
                klad(c, RZ.walizka(a), d[0], d[1], KB, 1, 5 * math.sin(fa), k, k)
            elif rece == "wor":
                klad(c, RZ.worek(), x, y - 60 * s, KB, 1, 0, lustro * 1.7 * s, 1.7 * s)
            elif rece == "papier":
                import u_wybrzeze as WY
                klad(c, WY.dokument(0, True), x, (d[1] + l[1]) / 2 + 10 * s, KB, 1, 0, lustro * 0.62 * s, 0.52 * s)
        LD.osoba(can, max(0, faza) % 3, KB, kto, x, y, p, rzecz if rece in ("kasa", "walizka", "wor", "papier") else None)
    return M._na_wycinek(rys, s)


def stoi(can, kam, kto, x, zie, s=0.6, kier=1, mina="neutral", rece="", wz=0, rot=0.0, par=1.0, ton=None, sq=0.0, mrug=False, faza=-1):
    """Osoba w tłumie: x, ziemia, skala; kier −1 = lustro."""
    spr = osoba(kto, faza, mina, rece, wz, mrug, kier if rece in ("kasa", "wor", "papier") else 1)
    klad(can, RZ.odcien(spr, ton) if ton else spr, x, zie, kam, par, rot, kier * s * (1 - 0.6 * sq), s * (1 + sq))


def idzie(can, t, kam, kto, x, zie, s=0.6, kier=1, hz=1.15, od=0.0, mina="neutral", rece="", par=1.0, ton=None):
    stoi(can, kam, kto, x, zie, s, kier, mina, rece, par=par, ton=ton, faza=int((t * hz + od) % 1 * M.N_FAZ))


def lot(t, t0, dur, a, b, wys):
    """Łuk rzuconej rzeczy z a do b: (x, y, u) albo None przed startem; po lądowaniu zostaje w b."""
    if t < t0:
        return None
    u = pr(t, t0, dur)
    return lerp(a[0], b[0], u), lerp(a[1], b[1], u) - wys * 4 * u * (1 - u), u


# ---------- licznik na bębnach ----------
@RY
def bebny(n=6):
    """Mosiężna skrzynka licznika z £ i okienkami. Kotwica: środek."""
    w, h = 150 + n * 92 + 40, 190
    im = kawalek(w, h, krzywa([(20, 14), (w / 2, 6), (w - 20, 14), (w - 8, h / 2), (w - 20, h - 14), (w / 2, h - 6), (20, h - 14), (8, h / 2)], 5), (178, 128, 58), 501, edge=6)
    im = klej(im, kawalek(w, h, pr_(34, 34, w - 34, h - 34), (52, 78, 64), 502, edge=4))
    napis(im, "£", 90, h / 2 + 2, 96, KREM)
    for x in (22, w - 22):
        for y in (h / 2 - 50, h / 2 + 50):
            im = klej(im, kawalek(w, h, RZ.elipsa_(x, y, 7, 7), ZLOTO, 503 + int(y), "gladki", edge=2), 0.3)
    return zrob(im, (w / 2, h / 2), 1.0, kontur=3.0)[0]


@RY
def cyfra(c):
    """Jedna cyfra na bębnie. Kotwica: środek."""
    im = kawalek(90, 110, pr_(6, 5, 84, 105), KREM, 511, "gladki", edge=3)
    napis(im, c, 45, 57, 84, ATRAMENT)
    return zrob(im, (45, 55), 1.0, kontur=2.2, cien_=False)[0]


def licznik(can, kam, x, y, wartosc, s, t, kreci=False, par=1.0, n=6):
    """Kwota na bębnach; kreci = bębny jeszcze lecą (cyfry skaczą w pionie)."""
    klad(can, bebny(n), x, y, kam, par, 0, s, s)
    txt = f"{int(wartosc):0{n}d}"
    w = 150 + n * 92 + 40
    for j, c in enumerate(txt):
        xx = x + (-w / 2 + 178 + j * 92) * s
        u = (t * (9 + 3 * j) + j * 0.37) % 1 if kreci and j >= 1 else 0.5
        klad(can, cyfra(c), xx, y + (u - 0.5) * 34 * s, kam, par, 0, s, s * (0.62 + 0.38 * math.sin(math.pi * u)) if kreci and j >= 1 else s)
        if j == n - 4:
            klad(can, przecinek(), xx + 46 * s, y + 38 * s, kam, par, 0, s, s)


@RY
def przecinek():
    im = kawalek(30, 40, [(10, 6), (22, 6), (22, 18), (10, 34), (13, 20), (10, 18)], ATRAMENT, 521, "gladki", edge=0)
    return zrob(im, (16, 14), 1.0, kontur=0, cien_=False)[0]


if __name__ == "__main__":
    import wspolne as C
    can = C.plotno((150, 160, 150), 3)
    kam = C.Kamera(400, 592, 0.9)
    for i, (kto, r, mi) in enumerate((("kupiec", "kasa", "radosc"), ("dama", "gora", "radosc"), ("lekarz", "papier", "neutral"), ("bennet", "", "smutek"), ("paryzanin", "", "neutral"), ("sedzia", "gora", "neutral"), ("oc_stary", "", "smutek"), ("oc_mlody", "wskaz", "neutral"), ("oc_wdowa", "czolo", "smutek"), ("oc_kowal", "wor", "neutral"))):
        stoi(can, kam, kto, -410 + i * 178, 560, 0.5, 1, mi, r)
    info = M.cala(can, 0, 0, kam, "macgregor", -300, 1040, dict(s=0.6, wP=(236, -300), dP="otwarta"))
    na_glowie(can, kam, info, 0.6, 226, 0.92)
    info = M.cialo(can, 0, 0, kam, 0, 1040, dict(s=0.6, kap=True))
    na_glowie(can, kam, info, 0.6, 236, 0.92)
    licznik(can, kam, 480, 700, 200000, 0.6, 0)
    klad(can, obligacja(), 480, 900, kam, 1, 0, 0.7, 0.7)
    for i, f in enumerate((funt(), moneta(), kupka(), plik())):
        klad(can, f, 800 + 130 * i, 800, kam)
    klad(can, karta("2s 6d"), 900, 940, kam)
    can.convert("RGB").save(C.HERE / "build/tlum.png")
