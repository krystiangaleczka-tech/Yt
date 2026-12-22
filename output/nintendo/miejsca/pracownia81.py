"""Miejsce: pracownia grafika w Kioto, 1981 (PLAN_MIEJSC: pracownia81).

Znak rozpoznawczy: kosz, który pęka od odrzuconych kartek. Paleta: biel papieru, zieleń roślin, czerwień ołówka; jasne deski.
Rysunków nigdy nie widać: deska kreślarska stoi tyłem do nas, a kartki leżą rewersem do góry (bez postaci z gier).
Ujęcia: art_malarz (PP: słuchawka z Ameryki przelatuje przez pracownię, łapie ją grafik; kosz pęka).
"""
import math
import random

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "pracownia81"
SCIANA, DREWNO, DESKI = (232, 222, 200), (170, 120, 76), (206, 172, 122)
ZIELEN, CZERWIEN = (84, 136, 82), (206, 58, 46)
OKNO = (150, 132, 560, 402)
SCHODY = (1010, 176, 1212, 598)  # wejście na schody w głębi (do prezesa)
X_DESKA, H_DESKA = 800, 172  # deska kreślarska tyłem do nas
X_KOSZ = 440
X_GRAFIK = 806
RANO = (1.04, 1.0, 0.94)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, SCIANA, wzor="gladka", gzyms=(-10, KL.sh(DREWNO, 1.05)), cokol=(566, DREWNO), boazeria=(470, (214, 196, 160), "listwy"),
                     otwory=[("okno", OKNO), ("drzwi", SCHODY)], opaska=DREWNO, x0=W.SC_X0, y0=W.SC_Y0, seed=5501)


@KL.klocek
def dachy(w=560, h=360, pora="rano", seed=5503):
    """Widok z okna: dachówki Kioto w paru warstwach, wzgórza, pagoda w oddali, niebo rana albo wieczoru."""
    n = dict(rano=((206, 224, 230), (150, 178, 170), 1.0), wieczor=((58, 62, 104), (44, 58, 84), 0.42))[pora]
    parts = [(KL.R(0, 0, w, h), n[0], dict(kind="gladki", contrast=0.4, cien=0)),
             (KL.P([(0, 170), (90, 118), (190, 150), (300, 96), (420, 146), (w, 110), (w, h), (0, h)]), n[1], dict(cien=0.2))]
    q = lambda c: KL.sh(c, n[2])  # noqa: E731
    for i, y in enumerate((196, 170, 146, 124)):  # pagoda
        b = 46 - i * 8
        parts += [(KL.R(396 - b * 0.4, y - 14, 396 + b * 0.4, y + 12), q((156, 84, 66))), (KL.P([(396 - b, y - 12), (396 + b, y - 12), (396 + b * 0.5, y - 26), (396 - b * 0.5, y - 26)]), q((66, 72, 82)), dict(edge=1))]
    r = random.Random(seed)
    for rz, (y, hh, kol) in enumerate(((214, 40, (104, 116, 128)), (254, 48, (84, 96, 112)), (302, 58, (66, 78, 96)))):
        x = -40 - 30 * rz
        while x < w:
            b = r.uniform(110, 170)
            parts.append((KL.R(x + 12, y + hh - 8, x + b - 12, h), q((226, 214, 190)), dict(cien=0.2)))
            parts.append((KL.P([(x, y + hh), (x + b * 0.22, y), (x + b * 0.78, y), (x + b, y + hh)]), q(kol), dict(edge=1, shade=0.1)))
            for j in range(1, 6):
                parts.append((KL.L([(x + b * (0.22 + 0.56 * j / 6), y + 4), (x + b * j / 6, y + hh - 2)], 2), q(KL.sh(kol, 0.8)), dict(cien=0)))
            x += b + r.uniform(4, 20)
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def klatka_schodowa(w=280, h=440, seed=5505):
    """Schody w głębi: stopnie w górę w prawo, poręcz, ciepłe światło z góry."""
    parts = [(KL.R(0, 0, w, h), (196, 176, 140), dict(kind="gladki", contrast=0.4, cien=0))]
    n = 9
    for i in range(n):
        x, y = 30 + i * 28, h - 26 - i * 34
        parts.append((KL.R(x, y, w, h), KL.sh((168, 122, 78), 1.12 - 0.05 * i), dict(edge=1, cien=0.35)))
        parts.append((KL.R(x - 4, y - 4, x + 34, y + 5), (206, 168, 116), dict(edge=1)))
    parts.append((KL.L([(20, h - 126), (w, h - 126 - (w - 20) * 34 / 28)], 9), (118, 78, 50), dict(edge=1)))
    for i in range(0, n, 2):
        x, y = 44 + i * 28, h - 26 - i * 34
        parts.append((KL.R(x - 3, y - 112, x + 3, y), (118, 78, 50)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def deska(seed=5507):
    """Deska kreślarska od tyłu (arkusz 330 × 236): pochylony blat, rama, śruby i krzyżowe nogi; na górnej krawędzi rynienka."""
    k = (186, 138, 90)
    parts = [(KL.L([(60, 130), (118, 234)], 15), KL.sh(k, 0.7), dict(edge=1)), (KL.L([(270, 130), (212, 234)], 15), KL.sh(k, 0.7), dict(edge=1)),
             (KL.L([(118, 130), (60, 234)], 13), KL.sh(k, 0.6), dict(edge=1)), (KL.L([(212, 130), (270, 234)], 13), KL.sh(k, 0.6), dict(edge=1)),
             (KL.P([(18, 14), (312, 14), (328, 158), (2, 158)]), k, dict(edge=2, shade=0.16)),
             (KL.P([(44, 34), (286, 34), (298, 138), (32, 138)]), KL.sh(k, 0.88), dict(edge=1)),
             (KL.R(8, 4, 322, 20), KL.sh(k, 1.14), dict(edge=2))]
    im = KL.sklej(330, 236, parts, seed)

    def rys(d):
        for x, y in ((30, 26), (300, 26), (18, 146), (312, 146)):
            d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(90, 84, 80, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def kosz(kawalek="caly", seed=5509):
    """Wiklinowy kosz na papier (arkusz 150 × 150): caly albo połówki po pęknięciu (lewa | prawa)."""
    k = (182, 134, 78)
    obr = {"caly": [(10, 12), (140, 12), (124, 146), (26, 146)], "lewa": [(10, 12), (70, 12), (60, 40), (74, 72), (58, 104), (72, 146), (26, 146)],
           "prawa": [(140, 12), (80, 12), (70, 40), (84, 72), (68, 104), (82, 146), (124, 146)]}[kawalek]
    im = KL.sklej(150, 150, [(KL.P(obr), k, dict(edge=2, shade=0.2))], seed)
    from PIL import Image, ImageChops, ImageDraw
    pl = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(pl)
    for i, y in enumerate(range(20, 146, 13)):
        for x in range(-10 + 12 * (i % 2), 150, 24):
            d.rounded_rectangle([x, y, x + 20, y + 9], 4, fill=KL.sh(k, 1.14 if (x // 24 + i) % 2 else 0.8) + (190,))
    d.rectangle([0, 10, 150, 20], fill=KL.sh(k, 0.66) + (255,))
    pl.putalpha(ImageChops.multiply(pl.getchannel("A"), im.getchannel("A")))
    im.alpha_composite(pl)
    return im


@KL.klocek
def pedzel(seed=5511):
    """Pędzel (arkusz 170 × 20): drewniany trzonek, skuwka, włosie z czerwoną farbą."""
    return KL.sklej(170, 20, [(KL.P([(4, 8), (108, 5), (108, 15), (4, 12)]), (150, 96, 56), dict(edge=1)), (KL.R(106, 4, 128, 16), (196, 196, 200), dict(edge=1)),
                              (KL.P([(127, 3), (150, 5), (167, 10), (150, 15), (127, 17)]), CZERWIEN, dict(edge=1))], seed)


@KL.klocek
def kubek_olowkow(seed=5513):
    """Kubek z ołówkami i pędzlami (arkusz 70 × 110), jeden ołówek czerwony."""
    parts = []
    for x0, x1, y, k in ((22, 12, 8, CZERWIEN), (32, 32, 0, (226, 180, 60)), (42, 54, 12, (70, 110, 150)), (36, 44, 22, (120, 80, 50))):
        parts.append((KL.L([(x0, 80), (x1, y + 6)], 7), k, dict(edge=1)))
    parts += [(KL.R(12, 52, 56, 108), (244, 238, 224), dict(edge=2, shade=0.2)), (KL.R(12, 66, 56, 76), ZIELEN)]
    return KL.sklej(70, 110, parts, seed)


@KL.klocek
def pulpit_automatu(seed=5515):
    """Pulpit automatu na stoliku (arkusz 220 × 70): pochyła skrzynka, drążek z czerwoną kulą, jeden guzik; bez napisów."""
    return KL.sklej(220, 90, [(KL.P([(14, 48), (206, 48), (218, 88), (2, 88)]), (46, 56, 86), dict(edge=2, shade=0.15)), (KL.R(66, 16, 72, 56), (196, 196, 200), dict(edge=1)),
                              (KL.E(69, 13, 12, 12), CZERWIEN, dict(edge=1)), (KL.E(69, 56, 16, 7), (30, 32, 44)), (KL.E(150, 58, 15, 9), (222, 200, 90), dict(edge=1))], seed)


ROLKI = ((0, 0, (244, 238, 222)), (26, 4, (234, 226, 206)), (52, 0, (250, 246, 236)), (14, -22, (240, 232, 212)), (40, -22, (246, 240, 226)))


@KL.klocek
def polka(w=300, seed=5517):
    """Półka z rulonami papieru (widać tylko okrągłe końce) i słoikami farb."""
    parts = [(KL.R(0, 96, w, 110), DREWNO, dict(edge=1)), (KL.R(16, 110, 26, 132), KL.sh(DREWNO, 0.8)), (KL.R(w - 26, 110, w - 16, 132), KL.sh(DREWNO, 0.8))]
    for dx, dy, k in ROLKI:
        parts += [(KL.E(34 + dx, 82 + dy, 14, 14), k, dict(edge=1)), (KL.E(34 + dx, 82 + dy, 5, 5), KL.sh(k, 0.6))]
    for i, k in enumerate((CZERWIEN, ZIELEN, (72, 108, 160), (226, 180, 60))):
        x = 150 + i * 34
        parts += [(KL.R(x, 60, x + 26, 96), k, dict(edge=1, shade=0.15)), (KL.R(x - 1, 52, x + 27, 62), (236, 230, 216), dict(edge=1))]
    return KL.sklej(w, 134, parts, seed)


def scena(st, w, t, pora="rano", kosz_="caly", pulpit=True, kolysz=0.0):
    """Pracownia: okno na dachy Kioto, półka z rulonami, schody w głębi, rośliny, deska kreślarska tyłem do nas, kosz
    (kosz_: caly | None), stolik z pulpitem automatu. kolysz — wychylenie lampy, gdy coś obok przeleci."""
    x0, y0, x1, y1 = SCHODY
    st.put(KL.spr("klatka schodowa", klatka_schodowa(), rim=0, crop=False, pad=0), (x0 + x1) / 2, y1 + 6, W.P_KOR, w=280, anchor=(0.5, 1.0), shadow=None)
    W.okno(st, OKNO, KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], KL.sh(DREWNO, 1.1), szpr=(3, 2)), dachy(620, 380, pora))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", DESKI, KL.sh(DESKI, 0.86), seed=5519))
    W.deko(st, "półka z rulonami", polka(), 800, 150, h=126, napisy=False)
    for i, (x, y, r) in enumerate(((690, 316, -3), (770, 322, 2), (852, 314, -1), (930, 324, 4))):  # kartki przypięte rewersem
        W.deko(st, f"kartka na ścianie {i}", W.kartka(96, 74, linie=4, seed=5521 + i), x, y, h=66, rot=r, napisy=False)
    W.deko(st, "fikus", KL.roslina(300, (196, 100, 66), ZIELEN, "fikus", seed=5523), 58, 330, h=296, p=W.P_SC + 0.05, napisy=False)
    W.deko(st, "zielistka", KL.roslina(120, (236, 228, 210), KL.sh(ZIELEN, 1.2), "krzak", seed=5525), 480, 292, h=104, p=W.P_SC + 0.012, napisy=False)
    Lx = 640
    W.Z0.hang(st, KL.spr("lampa pracowni", KL.lampa("klosz", (76, 128, 96), seed=5527)), Lx, -40, W.P_SC + 0.04, 1.0, t, 552, h=170, drop=200, sway=0.6, string=False, rot0=kolysz)
    if pora == "rano":
        for x, b in ((330, 520), (470, 420)):  # snopy porannego światła z okna na podłogę
            st.put(KL.spr("snop poranny", KL.snop(420, 620, (255, 232, 186), gora=0.5)), x, 180, W.P_LALKI - 0.05, w=b, anchor=(0.32, 0.0), rot=-24, mode="add", alpha=0.17, shadow=None)
    if pulpit:
        W.mebel(st, t, "stolik", "stolik_pulpit", KL.stol(300, 150, (196, 150, 98), KL.sh(DREWNO, 0.8), styl="proste", seed=5529), 1130, 158)
        W.na_meblu(st, t, "pulpit automatu", pulpit_automatu(), "stolik", 0.5, 74)
    u = K.uk(st, t)
    W.rzecz(st, t, "deska kreślarska", deska(), X_DESKA, W.STOPY + 4, H_DESKA, W.P_PRZOD, sx=1.24)
    yk = W.STOPY + 4 - H_DESKA + 6
    W.rzecz(st, t, "kubek z ołówkami", kubek_olowkow(), X_DESKA + 112, yk + 2, 74, W.P_PRZOD + 0.001)
    if kosz_ == "caly":
        W.rzecz(st, t, "kosz", kosz(), X_KOSZ, W.STOPY, 128, W.P_PRZOD + 0.004)
    W.rampa(st)
    return u


def _tor_sluchawki(t, tl, cel):
    """Lot słuchawki: z lewej nad całą pracownią, pętla pod prawą ścianą, z powrotem i w dół do celu (chwila tl)."""
    pkt = [(-0.45, (-420, 330)), (0.28, (420, 210)), (0.72, (930, 150)), (1.02, (1130, 250)), (1.24, (1010, 370)), (1.5, (780, 250)), (1.78, (620, 150)), (tl - 0.02, cel)]
    k = tl / 2.1
    pkt = [(a * k if a > 0 else a, b) for a, b in pkt[:-1]] + [pkt[-1]]
    ts = [a for a, _ in pkt]
    if t >= ts[-1]:
        return cel
    i = max(0, min(len(pkt) - 2, next((j for j in range(len(pkt) - 1) if t < ts[j + 1]), 0)))
    q = [pkt[max(0, i - 1)], pkt[i], pkt[i + 1], pkt[min(len(pkt) - 1, i + 2)]]  # krzywa Catmulla–Roma przez punkty
    u = A.okno(t, ts[i], ts[i + 1])
    f = lambda a, b, c, d: 0.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)  # noqa: E731
    return f(*[z[1][0] for z in q]), f(*[z[1][1] for z in q])


def kartki_w_powodzi(st, t, t0, dl, n=120, seed=5541, x0=150, x1=1240):
    """Kartki z pękniętego kosza: każda leci własnym łukiem z X_KOSZ i kładzie się na podłodze; razem sięgają kostek."""
    r = random.Random(seed)
    for i in range(n):
        d = r.random() ** 0.8
        cx = X_KOSZ + (r.choice((-1, 1, 1)) * d) * (X_KOSZ - x0 if r.random() < 0.3 else x1 - X_KOSZ)
        cx = min(x1, max(x0, cx))
        cy = W.STOPY - 118 + 100 * r.random() ** 0.8
        ts = t0 + dl * (0.10 + 0.62 * abs(cx - X_KOSZ) / (x1 - X_KOSZ)) * r.uniform(0.35, 1.0)
        lot = r.uniform(0.28, 0.46)
        za = cx > X_GRAFIK - 150  # te lecą nisko, obok deski, a nie grafikowi w twarz
        wys, ob, rot = r.uniform(60, 210) * (0.3 if za else 1.0), r.uniform(-260, 260), r.uniform(-24, 24)
        if t < ts - lot:
            continue
        q = A.okno(t, ts - lot, ts)
        x = X_KOSZ + (cx - X_KOSZ) * q
        y = (W.STOPY - 90) * (1 - q) + cy * q - 4 * wys * q * (1 - q)
        plan = W.P_PRZOD + 0.006 + 0.0002 * i if cy > W.STOPY - 62 else W.P_LALKI - 0.004 + 0.00004 * i
        st.put(KL.spr(f"kartka {i % 5}", W.kartka(112, 84, tasma=False, linie=5, seed=5551 + i % 5)), x, y, plan, h=70, anchor=(0.5, 0.5), rot=rot + ob * (1 - q),
               sy=0.62 + 0.38 * (1 - q), shadow=(2, 4, 5, 0.35))


def s_art_malarz(st, w, t, T):
    """PP, najazd: od pierwszej klatki słuchawka z Ameryki leci na długim kablu przez całą pracownię; na „staff artist” spada
    nad deskę kreślarską, a grafik (podpis STAFF ARTIST, bez nazwiska) wynurza się zza niej i łapie ją na pędzel w zębach;
    na „whose ideas” z kosza wysuwają się odrzucone kartki, rewersem do nas; na „turned down” kosz pęka i kartki zalewają podłogę."""
    t_s, t_w, t_t = sl("art_malarz", "staff"), sl("art_malarz", "whose"), sl("art_malarz", "turned")
    A.kadr(st, t, T, "PP", na=(640, 366), do=(648, 446), typ_do="PS", ruch_="przejazd", od=t_s - 0.35, przez=0.9, seed=550,
           wstrzas=[(t_s + 0.02, 5), (t_t + 0.04, 11)], wejscie=(-80, 0, 0.7))
    peka = t >= t_t
    mija = A.puls(t, 0.42, 0.12, 0.05, 0.9) * 9 * math.sin((t - 0.42) * 7)
    scena(st, w, t, "rano", None if peka else "caly", kolysz=mija)
    u = K.uk(st, t)
    # grafik wynurza się zza deski dokładnie na „staff artist”
    wyn = A.ruch(A.okno(t, t_s - 0.42, t_s - 0.02), 0.0, 0.08)
    y = W.STOPY + 262 * (1 - wyn)
    schowany = t < t_s - 0.44
    szk = K.lalka(st, t, "miyamoto", "miyamoto", X_GRAFIK, y=y, h=318, flip=-1.0, wejscie=False, glebia=0.0,
                  alpha=0.0 if schowany else 1.0, lean=A.tor(t, (t_s, 0), (t_s + 0.1, -5), (t_s + 0.5, 1), (t_t, 0), (t_t + 0.2, 7), (t_t + 0.8, 2)),
                  przod=A.siega((X_DESKA - 84, W.STOPY - H_DESKA + 2), t, t_s - 0.02, t_s + 0.2, t_t - 0.04, t_t + 0.16, kat0=52 if t < t_t - 0.04 else 78),
                  tyl=A.tor(t, (0, 58), (t_t, 58), (t_t + 0.25, 100), (t_t + 0.9, 40)), kiwa=A.tor(t, (t_s, 0), (t_s + 0.12, 14), (t_s + 0.6, 3), (t_t + 0.1, 3), (t_t + 0.4, 12)),
                  mina=[(0.0, "zdziwienie"), (t_w, "neutral"), (t_t, "strach")], twarz_zakryta=t < t_s + 0.1)
    # pędzel w zębach i słuchawka
    usta = szk["punkt_g"](190, 162)
    pg = szk["glowa"].rot
    if t > t_s - 0.4:
        W.rzecz(st, t, "pędzel w zębach", pedzel(), *usta, 13, szk["p"] + 0.004, anchor=(0.12, 0.5), rot=180 + pg + 4, z=0.09)
    kon = (usta[0] - 62, usta[1] - 3)
    zwis = 26
    cel = (kon[0], kon[1] + zwis)
    czerw, kab = (176, 52, 44), (122, 34, 30)
    if t < t_s:
        hx, hy = _tor_sluchawki(t, t_s, cel)
        v = _tor_sluchawki(t + 0.03, t_s, cel)
        rot = math.degrees(math.atan2(v[1] - hy, v[0] - hx)) * 0.6 + 40 * math.sin(t * 9)
    else:  # wisi na pędzlu: kołysze się po złapaniu, trzęsie się od głosu z Ameryki, podskakuje, gdy pęka kosz
        dt = t - t_s
        wah = 24 * math.exp(-1.6 * dt) * math.sin(9 * dt)
        glos = A.puls(t, t_s + 0.75, 0.08, 0.5, 0.15) + A.puls(t, t_w + 0.75, 0.08, 0.4, 0.15)
        wah += 3.5 * glos * math.sin(t * 47) + (18 * math.exp(-2.4 * (t - t_t)) * math.sin(11 * (t - t_t)) if peka else 0.0)
        hx, hy = kon[0] + math.sin(math.radians(wah)) * zwis, kon[1] + math.cos(math.radians(wah)) * zwis
        rot = wah + 90 * (1 - math.exp(-6 * dt))
    W.rzecz(st, t, "słuchawka z Ameryki", KL.sluchawka(150, 44, czerw), hx, hy, 24, W.P_LALKI + 0.012, anchor=(0.5, 0.45), rot=rot, z=0.1)
    # kabel: z lewej krawędzi (z Ameryki) do słuchawki; w locie faluje, po złapaniu napina się i zwisa
    fala = 34 * (1 - A.gladko(A.okno(t, t_s - 0.2, t_s + 0.4))) + 3
    n = 40
    p0 = (-420, 300)
    pts = []
    for i in range(n + 1):
        q = i / n
        s = math.sin(math.pi * q)
        pts.append((p0[0] + (hx - p0[0]) * q, p0[1] + (hy - p0[1]) * q + s * (fala * math.sin(q * 15 - t * 12) + 40 * A.gladko(A.okno(t, t_s, t_s + 0.5)))))
    W.kabel(st, pts, W.P_LALKI + 0.011, width=3.4, color=kab, z=0.09)
    # kosz: odrzucone kartki wysuwają się jedna po drugiej, potem pęka
    if not peka:
        nab = 1.0 + 0.05 * math.sin(t * 30) * A.okno(t, t_t - 0.8, t_t)
        for i in range(7):
            ts = (-3.0 if i < 2 else t_w - 0.05 + 0.24 * (i - 2))
            q = A.ruch(A.okno(t, ts, ts + 0.3), 0.0, 0.12)
            if q <= 0:
                continue
            dx = (-26, 22, -8, 34, -38, 8, -20)[i]
            st.put(KL.spr(f"kartka {i % 5}", W.kartka(112, 84, tasma=False, linie=5, seed=5551 + i % 5)), X_KOSZ + dx * nab, W.STOPY - 100 - (46 + 9 * i) * q, W.P_PRZOD + 0.0036 - 0.0003 * i,
                   h=84, anchor=(0.5, 0.5), rot=(-14, 9, 4, 24, -30, -5, 15)[i] + 2.5 * math.sin(t * 5 + i), shadow=(2, 3, 4, 0.35))
    else:
        q = A.okno(t, t_t, t_t + 0.45)
        for s, naz in ((-1, "lewa"), (1, "prawa")):
            W.rzecz(st, t, f"połowa kosza {naz}", kosz(naz), X_KOSZ + s * 74 * A.gladko(q), W.STOPY - 60 * math.sin(math.pi * q) * 0.6, 128, W.P_PRZOD + 0.004, rot=s * 72 * A.gladko(q), anchor=(0.5, 1.0))
        kartki_w_powodzi(st, t, t_t, 1.0)
        W.SW.iskry(st, t, t_t, X_KOSZ, W.STOPY - 90, p=W.P_PRZOD + 0.02, seed=551, col=(0.98, 0.95, 0.86))
    W.podpis(st, t, "STAFF ARTIST", 806, 268, t0=t_s + 0.05, trwanie=1.9)
    u.widac("miyamoto", 0.3) if t > t_s + 0.1 else None
    W.swiatlo(st, w, t, dim=1.0, extra=RANO)
