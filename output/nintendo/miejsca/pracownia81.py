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


def scena(st, w, t, pora="rano", kosz_="caly", pulpit=True, kolysz=0.0, kubek=True):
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
    if pora != "rano":  # wieczór: pali się lampa
        st.put(KL.spr("snop lampy", KL.snop(420, 520, (255, 226, 160))), Lx, 116, W.P_SC + 0.042, w=760, anchor=(0.5, 0.0), mode="add", alpha=0.26, shadow=None)
        st.put(W.J.glow(), Lx + 60, 420, W.P_LALKI - 0.04, w=1100, anchor=(0.5, 0.5), mode="add", alpha=0.24, shadow=None, tint=(1.0, 0.82, 0.5))
    if pulpit:
        W.mebel(st, t, "stolik", "stolik_pulpit", KL.stol(300, 150, (196, 150, 98), KL.sh(DREWNO, 0.8), styl="proste", seed=5529), 1130, 158)
        W.na_meblu(st, t, "pulpit automatu", pulpit_automatu(), "stolik", 0.5, 74)
    u = K.uk(st, t)
    W.rzecz(st, t, "deska kreślarska", deska(), X_DESKA, W.STOPY + 4, H_DESKA, W.P_PRZOD, sx=1.24)
    yk = W.STOPY + 4 - H_DESKA + 6
    if kubek:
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


# ---------- akt 4: Miyamoto dostaje imię ----------
WIECZOR = (1.06, 0.97, 0.88)
Y_KR = W.STOPY + 4 - H_DESKA + 6  # górna krawędź deski


@KL.klocek
def stosik(n=3, seed=5561):
    """Stosik kartek rewersem do nas (150 × 40): n = 1..8 arkuszy, każdy trochę inaczej."""
    r = random.Random(seed)
    return KL.sklej(150, 44, [(KL.P([(8 + r.uniform(-6, 6), 38 - 4 * i), (142 + r.uniform(-6, 6), 38 - 4 * i), (138 + r.uniform(-6, 6), 33 - 4 * i), (14 + r.uniform(-6, 6), 33 - 4 * i)]), KL.sh((250, 244, 228), 0.92 + 0.02 * (i % 4)), dict(edge=1, kind="gladki")) for i in range(n)], seed + n)


@KL.klocek
def olowek(seed=5563):
    """Ołówek (120 × 16), czubek z lewej."""
    return KL.sklej(120, 16, [(KL.P([(1, 8), (18, 2), (18, 14)]), (236, 206, 160), dict(edge=0)), (KL.P([(1, 8), (7, 6), (7, 10)]), (40, 38, 42), dict(cien=0)), (KL.R(17, 2, 108, 14), CZERWIEN, dict(edge=1)), (KL.R(106, 1, 119, 15), (240, 190, 170), dict(edge=1))], seed)


def olowek_za_uchem(st, t, szk):
    """Ołówek za uchem: na głowie, przechylony, zawsze ten sam."""
    pt = szk.get("punkt_g") or szk["punkt"]
    x, y = pt(126, 128)
    W.rzecz(st, t, "ołówek za uchem", olowek(), x, y, 6.4, szk["p"] + 0.0036, anchor=(0.5, 0.5), rot=-34 * szk["flip"], sx=-szk["flip"], z=0.09)


def powodz(st):
    """Ten sam bałagan, który został po prologu: kartki na podłodze i połówki kosza."""
    kartki_w_powodzi(st, 9.0, 0.0, 1.0)


def s_d_wybor(st, w, t, T):
    """PP, najazd: ranek jak w prologu, kartki na podłodze. Miyamoto ze słuchawką w dłoni ogląda się przez lewe ramię, na „chance” przez prawe:
    nikogo, a łokieć strąca trzy
    kartki z wierzchu stosu; na „landed” wskazuje na siebie; tuż przed „Shigeru Miyamoto” z deski sypie się cały stos, na nazwisko podpis."""
    t_c, t_l, t_m = sl("d_wybor", "chance"), sl("d_wybor", "landed"), sl("d_wybor", "Shigeru")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (740, 420)), (t_l, (770, 432)), (t_m, (776, 440)), (T, (770, 446))), ruch_="stoi", seed=551, wejscie=(70, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.26), (t_c, 1.32), (t_l - 0.1, 1.36), (t_l + 0.2, 1.58), (t_m - 0.1, 1.54), (t_m + 0.4, 1.36), (T, 1.42)))
    scena(st, w, t, "rano", None)
    powodz(st)
    u = K.uk(st, t)
    fl = 1.0 if t < 0.02 else A.zwrot(t, 0.02, 1.0, -1.0, dl=0.2) if t < t_c + 0.42 else A.zwrot(t, t_c + 0.45, -1.0, 1.0, dl=0.2) if t < t_l - 0.35 else A.zwrot(t, t_l - 0.35, 1.0, -1.0, dl=0.18)
    pal = A.gladko(A.okno(t, t_l - 0.12, t_l + 0.1))
    tr = max(0.6 * A.puls(t, t_c + 0.34, 0.08, 0.08, 0.3), A.puls(t, t_m - 0.46, 0.08, 0.1, 0.3))  # łokciem trąca stos
    szk = K.lalka(st, t, "miyamoto", "miyamoto", X_GRAFIK, h=318, flip=fl, wejscie=False, przod=W.dosieg(lambda s: s["punkt"](222, 284)), tyl=W.dosieg(lambda s: W.mix(W.mix(s["punkt"](110, 400), s["punkt"](168, 292 + 5 * math.sin(t * 16) * (t < t_l + 0.7)), pal), (s["punkt"](60, 380)), 0.9 * tr), "tyl"),
                  lean=A.tor(t, (0, -7), (0.2, -7), (t_c + 0.1, -6), (t_c + 0.5, 0), (t_c + 0.8, -7), (t_l - 0.3, -4), (t_l, 4), (T, 1)), kiwa=A.tor(t, (0, -8), (t_c, -6), (t_c + 0.6, -8), (t_l - 0.3, -6), (t_l + 0.1, 10), (t_l + 0.6, 4), (t_m + 0.3, 14), (T, 12)),
                  mina=[(0.0, "neutral"), (t_c + 0.55, "zdziwienie"), (t_l + 0.45, "strach"), (t_m + 0.35, "zdziwienie")])
    hx, hy = szk["przod"]["dlon"]
    gl = 2.5 * math.sin(t * 40) * (math.sin(t * 6) > 0.1)
    W.rzecz(st, t, "słuchawka z Ameryki", KL.sluchawka(150, 44, (176, 52, 44)), hx, hy - 6, 24, szk["p"] + 0.005, anchor=(0.5, 0.45), rot=-52 * szk["flip"] + gl, z=0.1)
    # kabel ze zwojami: zwisa ze słuchawki, przewiesza się przez deskę i leży luźno na podłodze; przy każdym obrocie jeszcze się kołysze
    koly = sum(26 * math.exp(-2.6 * (t - tz)) * math.sin(8.5 * (t - tz)) for tz in (0.0, t_c + 0.42, t_l - 0.35) if t > tz)
    A0, A1, A2, A3 = (hx - 6, hy + 26), (hx - 30 + 1.4 * koly, hy + 190), (hx - 120 + 0.7 * koly, W.STOPY + 34), (hx - 330, W.STOPY - 26)
    osie = [tuple((1 - q) ** 3 * A0[c] + 3 * q * (1 - q) ** 2 * A1[c] + 3 * q * q * (1 - q) * A2[c] + q ** 3 * A3[c] for c in (0, 1)) for q in [i / 260 for i in range(261)]]
    osie += [(A3[0] - 720 * q, A3[1] + 22 * math.sin(q * 11) + 8 * q) for q in [i / 90 for i in range(1, 91)]]
    pts = []
    for n_, (x, y) in enumerate(osie):
        a_ = n_ * 0.62
        r_ = 6.5 * min(1.0, n_ / 16) * (1.0 if n_ < 200 else max(0.0, 1 - (n_ - 200) / 80))
        pts.append((x + r_ * math.cos(a_), y + 0.7 * r_ * math.sin(a_)))
    W.kabel(st, pts, W.P_PRZOD + 0.0045, width=3.0, color=(150, 40, 34), z=0.0)
    # stos odrzuconych kartek na lewym brzegu deski: przy pierwszym obrocie zjeżdżają trzy z wierzchu, na nazwisko sypie się cały stos
    for i in range(12):
        t_z = t_c + 0.40 + 0.16 * (11 - i) if i > 8 else t_m - 0.42 + 0.055 * (8 - i)
        q = t - t_z
        chw = math.sin(t * 7) * (1.2 + 2.6 * A.okno(t, t_m - 1.1, t_m - 0.45)) * i / 11
        x, y, rot = X_DESKA - 96 + 3 * math.sin(i * 2.3) - 1.6 * chw, Y_KR + 2 - 6 * i, 3 * math.sin(i * 1.7) + chw
        sy = 0.28
        if q > 0:
            qk = min(1.0, q / 0.8)
            x -= (96 + 23 * i) * qk ** 1.1 + 14 * math.sin(qk * 8 + i) * (1 - qk)
            y = y + (W.STOPY - 66 + 5 * (i % 5) - y) * qk ** 2 - 40 * math.sin(math.pi * qk)
            rot += (-1) ** i * 150 * qk * (1 - qk) + (i * 37 % 40 - 20) * qk
            sy = 0.28 + 0.6 * math.sin(math.pi * min(1.0, qk * 1.05)) * (qk < 1) + 0.24 * qk
        st.put(KL.spr(f"kartka {i % 5}", W.kartka(112, 84, tasma=False, linie=5, seed=5551 + i % 5)), x, y, W.P_PRZOD + 0.0022 + 0.0001 * i if q <= 0 else W.P_PRZOD + 0.03 + 0.0002 * i, h=70, anchor=(0.5, 0.5), rot=rot, sy=sy, shadow=(1, 3, 4, 0.35))
    W.podpis(st, t, "SHIGERU MIYAMOTO", 806, 262, t0=t_m - 0.12, trwanie=T - t_m - 0.25)
    u.widac("miyamoto", 0.3)
    W.swiatlo(st, w, t, dim=1.0, extra=RANO)


@KL.klocek
def kartka_idzie(faza=0, seed=5565):
    """Kartka, która chodzi na zagiętych dolnych rogach (120 × 130), rewers z liniami prześwitu; faza 0..2 — układ „nóg”."""
    a, b = ((0, 0), (10, -8), (-8, 10))[faza]
    im = KL.sklej(120, 130, [(KL.P([(8, 6), (108, 2), (112, 92), (100, 100), (22, 100), (10, 92)]), (252, 247, 232), dict(edge=2, kind="gladki", shade=0.08)),
                             (KL.P([(10, 90), (40, 100), (30, 112 - a), (34 + a, 126 - abs(a)), (8 + a, 126 - abs(a))]), KL.sh((252, 247, 232), 0.84), dict(edge=1)), (KL.P([(82, 100), (112, 90), (106, 112 - b), (112 + b * 0.4, 126 - abs(b)), (84 + b * 0.4, 126 - abs(b))]), KL.sh((252, 247, 232), 0.84), dict(edge=1))], seed + faza)
    return KL.warstwa(im, lambda d: [d.line([(26, 26 + 15 * i), (94 - 12 * (i % 2), 25 + 15 * i)], fill=(206, 198, 180, 170), width=3) for i in range(5)])


def s_art_szkice(st, w, t, T):
    """D, najazd, wieczór: Miyamoto (głowa i bark nad deską) kończy kartkę ołówkiem; na „idea after idea” odkłada jedną, zaraz następną, stosik
    rośnie; na „drawings can't” wierzchnia kartka staje na zagiętych rogach, idzie brzegiem deski, zeskakuje i na „walk upstairs” drepcze przez
    podłogę do schodów; na „themselves” zahacza o pierwszy stopień i pada."""
    t_i, t_a, t_w, t_t = sl("art_szkice", "idea"), sl("art_szkice", "after"), sl("art_szkice", "walk"), sl("art_szkice", "themselves")
    t_o = sl("art_szkice", "drawings") + 0.02  # kartka wstaje
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (812, 450)), (t_i, (830, 456)), (t_o - 0.1, (900, 492)), (t_w, (946, 502)), (t_t - 0.2, (976, 512)), (t_t + 0.3, (1050, 540)), (T, (1056, 542))), ruch_="stoi", seed=552, wejscie=(40, 10, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 0.98), (t_i, 0.94), (t_o - 0.1, 0.84), (t_w, 0.78), (t_t - 0.2, 0.80), (t_t + 0.3, 1.0), (T, 1.06)))
    scena(st, w, t, "wieczor", "caly", pulpit=False)
    # kartki: rysuje → podnosi rewersem → kładzie na stosik z prawej; okres coraz krótszy
    KON = [t_i - 0.05, t_a + 0.22, t_a + 0.80]  # kiedy odkłada
    ost = sum(1 for x in KON if t >= x + 0.26)
    XS, YS = X_DESKA + 66, Y_KR + 3
    odj = 1 if t > t_o else 0
    n = 2 + ost - odj
    W.rzecz(st, t, "stosik kartek", stosik(max(1, n)), XS, YS + 3, 9 + 5 * n, W.P_PRZOD + 0.0012)
    cel, nies = None, None
    for x in KON:
        if x - 0.24 <= t < x + 0.40:
            q = A.gladko(A.okno(t, x - 0.18, x + 0.24))
            nies = (X_GRAFIK - 34 + (XS - X_GRAFIK + 34) * q, YS - 34 - 62 * math.sin(math.pi * q) + 26 * q, q)
    kr = (X_GRAFIK - 44 + 16 * math.sin(t * 15), Y_KR - 3 + 4 * math.sin(t * 21))
    cel = (nies[0], nies[1] - 6) if nies and t < next((x for x in KON if x - 0.24 <= t < x + 0.4), 9) + 0.26 else kr
    szk = K.lalka(st, t, "miyamoto", "miyamoto", X_GRAFIK, h=318, flip=-1.0, wejscie=False, przod=W.dosieg(kr), tyl=W.dosieg((X_GRAFIK + 46, Y_KR - 2) if not nies else (min(cel[0], X_GRAFIK + 70), cel[1]), "tyl"), lean=5 + 0.8 * math.sin(t * 15) * (not nies), kiwa=A.tor(t, (0, 14), (t_i - 0.1, 14), (t_i + 0.2, 4), (t_a, 13), (t_w - 0.2, 14), (t_w + 0.4, 12), (t_t + 0.1, 12), (t_t + 0.35, -10), (T, -8)),
                  mina=[(0.0, "neutral"), (t_i, "radosc"), (t_a, "neutral"), (t_t + 0.15, "zdziwienie")])
    hx, hy = szk["przod"]["dlon"]
    W.rzecz(st, t, "ołówek", olowek(), hx - 8, hy + 10, 9, W.P_PRZOD + 0.0014, anchor=(0.06, 0.5), rot=-44 + 6 * math.sin(t * 15))
    if nies and nies[2] < 1:
        st.put(KL.spr("kartka 1", W.kartka(112, 84, tasma=False, linie=5, seed=5552)), nies[0], nies[1], W.P_PRZOD + 0.0016, h=66, anchor=(0.5, 0.5), rot=-14 + 20 * nies[2], sy=1 - 0.68 * nies[2] ** 2, shadow=(2, 4, 5, 0.35))
    # kartka wędrowniczka
    X_ST = 1126  # pierwszy stopień
    if odj:
        # wstaje z rewersu → brzegiem deski → zeskok jak na spadochronie → podłogą do schodów → potknięcie
        H_K, POD = 92, 654
        t_sk, t_la = t_w - 0.24, t_w + 0.12  # zeskok i lądowanie
        s = t - t_o
        wst = A.gladko(A.okno(t, t_o, t_o + 0.24))
        x = A.tor(t, (t_o, XS), (t_o + 0.2, XS + 2), (t_sk, X_DESKA + 134), (t_la, X_DESKA + 196), (t_la + 0.06, X_DESKA + 200), (t_t, X_ST - 38), przestrzal=0.0)
        lec = A.okno(t, t_sk, t_la)
        y = YS + 2 if t < t_sk else YS + 2 + (POD - YS - 2) * lec ** 1.5 - 30 * math.sin(math.pi * lec) if t < t_la else POD
        idz = (t_o + 0.24 < t < t_sk) or (t_la + 0.06 < t < t_t)
        fz = s * 2 * math.pi * 3.1
        img = kartka_idzie(1 + int(s * 6.2) % 2) if idz else kartka_idzie(0)
        rot = 11 * math.sin(fz) if idz else -10 * math.sin(math.pi * lec)
        y -= 5 * abs(math.sin(fz)) if idz else 0
        lad = math.exp(-11 * (t - t_la)) if t > t_la else 0.0  # ugina się po skoku
        sy, sx, kot = (0.16 + 0.84 * wst) * (1 - 0.32 * lad), 0.92 * (1 + 0.16 * lad), (0.5, 1.0)
        if t > t_t:  # zahacza rogiem o stopień: leci na twarz i ląduje płasko na stopniu
            q = min(1.0, (t - t_t) / 0.36)
            rot = 92 * q ** 1.8
            x, y = X_ST - 38 + 82 * q, POD - 34 * math.sin(math.pi * q) - 40 * q
            sy, sx = 1.0, 0.92
            if q >= 1:
                od = t - t_t - 0.36
                st.put(KL.spr("obłoczek 3", W.obloczek(seed=54)), x + 36, POD - 44, W.P_PRZOD + 0.02, h=30 + 70 * od, anchor=(0.5, 0.5), alpha=max(0.0, 0.8 - 1.1 * od), shadow=None)
                rot = 90 + 6 * math.exp(-6 * od) * math.sin(od * 30)
        if 0 < t - t_la < 0.5:
            for s_ in (-1, 1):
                st.put(KL.spr("obłoczek 1", W.obloczek(seed=52)), X_DESKA + 198 + s_ * (24 + 90 * (t - t_la)), POD - 6, W.P_PRZOD + 0.011, h=18 + 30 * (t - t_la), anchor=(0.5, 0.5), alpha=0.8 - 1.6 * (t - t_la), shadow=None)
        st.put(KL.spr("wędrująca kartka", img), x, y, W.P_PRZOD + 0.012, h=H_K, anchor=kot, rot=rot, sx=sx, sy=sy, shadow=(3, 5, 6, 0.4))
    # pierwszy stopień wystaje przed ścianę
    W.deko(st, "pierwszy stopień", W.arkusz(260, 60, [(KL.R(2, 2, 258, 18), KL.sh(DREWNO, 1.15), dict(edge=2)), (KL.R(8, 16, 252, 58), KL.sh(DREWNO, 0.9), dict(edge=1))], 5567), X_ST + 100, 652, h=48, p=W.P_PRZOD + 0.006, anchor=(0.5, 1.0), napisy=False)
    W.swiatlo(st, w, t, dim=0.98, extra=WIECZOR)


@KL.klocek
def lusterko(seed=5569):
    """Lusterko na nóżce od tyłu (90 × 130): okrągła rama, drewniany tył, nóżka."""
    return KL.sklej(90, 130, [(KL.R(40, 78, 50, 122), (150, 120, 70), dict(edge=1)), (KL.E(45, 122, 26, 7), (150, 120, 70), dict(edge=1)), (KL.E(45, 44, 40, 40), (206, 166, 86), dict(edge=2)), (KL.E(45, 44, 32, 32), (150, 104, 66), dict(edge=1)), (KL.R(43, 18, 47, 70), (120, 80, 50))], seed)


@KL.klocek
def mlotek(seed=5571):
    return KL.sklej(70, 130, [(KL.R(29, 26, 41, 128), (190, 138, 82), dict(edge=1)), (KL.R(8, 8, 62, 34), (120, 126, 138), dict(edge=2)), (KL.P([(62, 10), (69, 6), (69, 36), (62, 32)]), (120, 126, 138), dict(edge=1))], seed)


@KL.klocek
def brew_gruba(seed=5573):
    return KL.sklej(44, 18, [(KL.P([(1, 15), (6, 4), (22, 1), (40, 3), (43, 10), (30, 11), (12, 17)]), (24, 20, 22), dict(edge=0, cien=0.3))], seed)


def brwi(st, szk, k=1.0, nad=0.0):
    """Narysowane ołówkiem grube brwi: jedna od strony twarzy, druga dalej; k — ile już narysowane."""
    pt = szk.get("punkt_g") or szk["punkt"]
    for j, (u_, v_) in enumerate(((178, 122), (150, 121))):
        q = min(1.0, max(0.0, 2 * k - j))
        if q > 0:
            x, y = pt(u_, v_ - nad)
            st.put(KL.spr("gruba brew", brew_gruba()), x, y, szk["p"] + 0.0034, w=17 * q, anchor=(0.5, 0.5), rot=(10 if j == 0 else 4) * szk["flip"], sx=szk["flip"], shadow=None)


def s_art_goryl(st, w, t, T):
    """PŚ, najazd: Miyamoto za deską skreśla coś na kartce (deska tyłem do nas) i zerka w lusterko; na „carpenter” wsuwa ołówek za ucho i robi
    dzielną minę z młotkiem; na „bully” nadyma policzki; na „gorilla” dorysowuje sobie grube brwi i bije się w pierś, aż spada lusterko."""
    t_s, t_c, t_b, t_g = sl("art_goryl", "swapped"), sl("art_goryl", "carpenter"), sl("art_goryl", "bully"), sl("art_goryl", "gorilla")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (700, 440)), (t_c - 0.1, (740, 440)), (t_c + 0.3, (770, 430)), (t_g, (770, 430)), (T, (764, 440))), ruch_="stoi", seed=553, wejscie=(-60, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.10), (t_s, 1.16), (t_c - 0.1, 1.22), (t_c + 0.3, 1.5), (t_b - 0.05, 1.5), (t_b + 0.25, 1.68), (t_g - 0.1, 1.66), (t_g + 0.35, 1.44), (T, 1.40)))
    scena(st, w, t, "rano", "caly", pulpit=False)
    kr = (X_GRAFIK - 40 + 24 * math.sin(t * 19), Y_KR - 2 + 6 * math.sin(t * 13))
    ucho = lambda s: (s.get("punkt_g") or s["punkt"])(150, 118)  # noqa: E731
    brew_ = lambda s: (s.get("punkt_g") or s["punkt"])(188, 122)  # noqa: E731
    t_u = t_c - 0.18  # ołówek za uchem
    t_br0, t_br1 = t_g - 0.42, t_g + 0.02
    bije = t > t_g + 0.12
    fb = (t - t_g - 0.12) * 4.6
    up1, up2 = abs(math.sin(math.pi * fb)), abs(math.cos(math.pi * fb))
    if t < t_u - 0.3:
        przod = W.dosieg(kr)
    elif t < t_u + 0.1:
        q = A.gladko(A.okno(t, t_u - 0.3, t_u))
        przod = W.dosieg(lambda s: W.mix(kr, (ucho(s)[0] - 14, ucho(s)[1] + 8), q))
    elif t < t_br0 - 0.2:
        q = A.gladko(A.okno(t, t_u + 0.1, t_u + 0.34))
        przod = W.dosieg(lambda s: W.mix((ucho(s)[0] - 14, ucho(s)[1] + 8), s["punkt"](206, 300), q))
    elif t < t_g + 0.12:
        q = A.gladko(A.okno(t, t_br0 - 0.2, t_br0))
        przod = W.dosieg(lambda s: W.mix(s["punkt"](206, 300), (brew_(s)[0] - 12 * s["flip"] * -1 + 3 * math.sin(t * 40), brew_(s)[1] + 12), q))
    else:
        przod = W.dosieg(lambda s: (s["punkt"](178, 296)[0] - 34 * up1, s["punkt"](178, 296)[1] - 10 * up1))
    ml = A.gladko(A.okno(t, t_c - 0.12, t_c + 0.12)) * (1 - A.gladko(A.okno(t, t_g - 0.5, t_g - 0.25)))
    if bije:
        tyl = W.dosieg(lambda s: (s["punkt"](150, 300)[0] - 34 * up2, s["punkt"](150, 300)[1] - 10 * up2), "tyl")
    elif ml > 0:
        tyl = W.dosieg(lambda s: W.mix(s["punkt"](96, 400), (s["punkt"](60, 250)), ml), "tyl")
    else:
        tyl = 16
    zer = A.puls(t, 0.55, 0.12, 0.35, 0.15) + A.puls(t, 1.55, 0.12, 0.4, 0.15)
    szk = K.lalka(st, t, "miyamoto", "miyamoto", X_GRAFIK, h=318, flip=-1.0, wejscie=False, przod=przod, tyl=tyl, hop=5 if bije else 0, lean=A.tor(t, (0, 6), (t_c - 0.2, 4), (t_c + 0.1, -5), (t_b, -3), (t_b + 0.2, 4), (t_g - 0.3, 6), (t_g + 0.15, -4)) + (2.5 * math.sin(fb * 6.28) if bije else 0),
                  kiwa=A.tor(t, (0, 13), (t_c - 0.25, 10), (t_c + 0.1, -7), (t_b, -4), (t_b + 0.2, 3), (t_g + 0.2, -6)) - 9 * zer, mina=[(0.0, "neutral"), (t_c - 0.1, "zlosc"), (t_b, "neutral"), (t_g + 0.12, "zlosc")], mowi=[(t_g + 0.15, T - 0.2)], mrugaj=t < t_c)
    if t < t_u or t_br0 - 0.12 < t < t_g + 0.10:
        hx, hy = szk["przod"]["dlon"]
        W.rzecz(st, t, "ołówek", olowek(), hx - 6, hy + 8 if t < t_u else hy - 6, 9, W.P_PRZOD + 0.0014 if t < t_u - 0.24 else szk["p"] - 0.002 if t < t_u else szk["p"] + 0.0035, anchor=(0.06, 0.5), rot=-44 + 6 * math.sin(t * 19) if t < t_u else 150)
    elif t < t_br0 - 0.12 or t > t_g + 0.10:
        olowek_za_uchem(st, t, szk)
    if ml > 0.4:
        hx, hy = szk["tyl"]["dlon"]
        W.rzecz(st, t, "młotek", mlotek(), hx, hy + 10, 92, szk["p"] - 0.003, anchor=(0.5, 0.86), rot=14 + 8 * math.sin((t - t_c) * 5))
    pol = A.gladko(A.okno(t, t_b - 0.05, t_b + 0.18)) * (1 - A.gladko(A.okno(t, t_g + 0.05, t_g + 0.2)))
    if pol > 0.02:
        pt = szk.get("punkt_g") or szk["punkt"]
        for u_, r_ in ((176, 30), (128, 26)):
            x, y = pt(u_, 160)
            st.put(KL.spr("nadęty policzek", W.arkusz(60, 60, [(KL.E(30, 30, 28, 27), (240, 200, 166), dict(edge=2, shade=0.1)), (KL.E(32, 34, 13, 10), (236, 150, 130), dict(cien=0, edge=0))], 5575)), x, y, szk["p"] + 0.0031, h=r_ * pol * (1 + 0.05 * math.sin(t * 22)), anchor=(0.5, 0.5), shadow=(1, 1, 2, 0.25))
    if t > t_br0:
        brwi(st, szk, A.okno(t, t_br0, t_br1), nad=2 * up1 * bije)
    if bije:
        for up, x in ((up1, 178), (up2, 150)):
            if up < 0.35:
                a = szk["punkt"](x, 296)
                st.put(KL.spr("obłoczek 1", W.obloczek(seed=52)), a[0] - 20, a[1], szk["p"] + 0.02, h=22, anchor=(0.5, 0.5), alpha=0.6, shadow=None)
    # lusterko na lewym brzegu deski: drży od bicia w pierś i spada
    t_l = t_g + 0.62
    XL, YL = X_DESKA - 116, Y_KR + 4
    q = t - t_l
    if q < 0:
        W.rzecz(st, t, "lusterko", lusterko(), XL + (3 * math.sin(t * 50) - 14 * A.okno(t, t_l - 0.3, t_l) if bije else 0), YL, 92, W.P_PRZOD + 0.002, rot=(3 * math.sin(t * 44) - 16 * A.okno(t, t_l - 0.25, t_l) if bije else 0) + 6 * zer)
    else:
        y = min(YL - 40 + 900 * q * q, 668)
        lez = y >= 668
        W.rzecz(st, t, "lusterko", lusterko(), XL - 20 - 90 * min(q, 0.42), y, 92, W.P_PRZOD + 0.02, anchor=(0.5, 0.5), rot=-16 - (74 if lez else 74 * q / 0.42), sx=0.94)
        if lez:
            W.SW.iskry(st, t, t_l + 0.41, XL - 58, 660, p=W.P_PRZOD + 0.022, seed=19)
    W.swiatlo(st, w, t, dim=1.0, extra=RANO)


@KL.klocek
def pulpit_b(swieci=False, wc=False, seed=5577):
    """Pulpit automatu z bliska (260 × 130): pochyła skrzynka, drążek z czerwoną kulą, jeden guzik (świeci | wciśnięty); bez napisów."""
    im = KL.sklej(260, 130, [(KL.P([(16, 62), (244, 62), (258, 126), (2, 126)]), (46, 56, 86), dict(edge=2, shade=0.15)), (KL.P([(24, 68), (236, 68), (244, 112), (16, 112)]), (62, 76, 114), dict(edge=1)), (KL.E(186, 88, 20, 11), (24, 26, 38), dict(cien=0)), (KL.R(182, 24, 190, 88), (196, 196, 200), dict(edge=1)), (KL.E(186, 20, 16, 16), CZERWIEN, dict(edge=2)),
                             (KL.E(76, 90, 26, 14), (24, 26, 38), dict(cien=0)), (KL.M(KL.E(76, 80 if not wc else 87, 21, 11), KL.R(55, 80 if not wc else 87, 97, 88)), (255, 74, 54) if swieci else (196, 188, 170), dict(edge=2))], seed)
    return im


def s_art_guzik(st, w, t, T):
    """D, najazd: ta sama pracownia, obok deski stolik z pulpitem: drążek i jeden guzik; Miyamoto (już bez dorysowanych brwi, ołówek za uchem) krąży nad nim palcem;
    na „one spare button” guzik zapala się na czerwono; na „turned” wciska go; na „jump” podskakuje sam, a za nim ołówek, kubek i cały stół."""
    t_o, t_t, t_j = sl("art_guzik", "one"), sl("art_guzik", "turned"), sl("art_guzik", "jump")
    A.kadr(st, t, T, "D", na=A.tor(t, (0.0, (900, 470)), (t_o - 0.1, (930, 480)), (t_o + 0.25, (950, 500)), (t_t, (950, 500)), (t_t + 0.5, (930, 470)), (t_j, (930, 440)), (T, (930, 432))), ruch_="stoi", seed=554, wejscie=(-50, 0, 0.6), wstrzas=[(t_t + 0.02, 3), (t_j + 0.52, 7)])
    W.zbliz(st, A.tor(t, (0.0, 0.86), (t_o - 0.1, 0.90), (t_o + 0.25, 1.18), (t_t + 0.1, 1.24), (t_t + 0.6, 0.92), (t_j, 0.80), (T, 0.76)))
    scena(st, w, t, "rano", "caly", pulpit=False, kubek=False)
    skok = lambda op, H, dl: H * max(0.0, math.sin(math.pi * A.okno(t, t_j + op, t_j + op + dl)))  # noqa: E731
    s_m, s_o, s_k, s_s = skok(0.0, 86, 0.5) + skok(0.62, 40, 0.36), skok(0.06, 150, 0.6), skok(0.09, 96, 0.52), skok(0.12, 52, 0.44) + skok(0.66, 20, 0.3)
    X_M = A.tor(t, (0.0, 862), (0.4, 876), (T, 876))
    XS, HS = 1052, 150
    YS = W.STOPY + 2
    W.rzecz(st, t, "stolik", KL.stol(300, 150, (196, 150, 98), KL.sh(DREWNO, 0.8), styl="proste", seed=5529)[0] if isinstance(KL.stol(300, 150, (196, 150, 98), KL.sh(DREWNO, 0.8), styl="proste", seed=5529), tuple) else KL.stol(300, 150, (196, 150, 98), KL.sh(DREWNO, 0.8), styl="proste", seed=5529), XS, YS - s_s, HS, W.P_PRZOD + 0.004, rot=2.5 * math.sin(math.pi * A.okno(t, t_j + 0.12, t_j + 0.56)))
    YB = YS - HS + 6 - s_s
    XP = 1010
    wc = t_t - 0.02 <= t < t_t + 0.32
    sw = t > t_o - 0.03 and (math.sin(t * 16) > -0.4 or t > t_t)
    W.rzecz(st, t, "pulpit z guzikiem", pulpit_b(sw, wc), XP, YB + 4 - 0.6 * s_s, 96, W.P_PRZOD + 0.006, rot=-3 * math.sin(math.pi * A.okno(t, t_j + 0.12, t_j + 0.56)))
    BX, BY = XP - 192 / 2 + 76 * 96 / 130, YB + 4 - 96 + 80 * 96 / 130 - 1.6 * s_s
    if sw:
        st.put(W.J.glow(), BX, BY, W.P_PRZOD + 0.007, w=230, anchor=(0.5, 0.5), mode="add", alpha=0.62, shadow=None, tint=(1.0, 0.24, 0.16))
        st.put(W.J.glow(), X_M + 24, 440, W.P_LALKI + 0.012, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.24, shadow=None, tint=(1.0, 0.34, 0.24))
    # kubek z ołówkami na desce i ołówek na stoliku
    W.rzecz(st, t, "kubek z ołówkami", kubek_olowkow(), X_DESKA + 30, Y_KR + 2 - s_k, 74, W.P_PRZOD + 0.001, rot=-9 * math.sin(math.pi * A.okno(t, t_j + 0.09, t_j + 0.6)))
    W.rzecz(st, t, "ołówek", olowek(), 1140, YB - 1 - s_o, 10, W.P_PRZOD + 0.0065, anchor=(0.5, 1.0) if s_o <= 0 else (0.5, 0.5), rot=2 + 360 * A.okno(t, t_j + 0.06, t_j + 0.66))
    kraz = (BX + 26 * math.cos(t * 7), BY - 40 + 12 * math.sin(t * 7))
    wdol = A.ruch(A.okno(t, t_t - 0.16, t_t), 0.0, 0.02) * (1 - A.gladko(A.okno(t, t_t + 0.32, t_t + 0.5)))
    if t < t_t + 0.5:
        cel = W.mix(kraz if t < t_t - 0.16 else (BX, BY - 40), (BX - 4, BY - 6 + 5 * wc), wdol)
        przod = W.dosieg((cel[0] - 8, cel[1] - 6))
    else:
        przod = A.tor(t, (t_t + 0.5, 60), (t_j - 0.12, 36), (t_j + 0.1, 156), (t_j + 0.5, 140), (T, 150))
    fl = A.zwrot(t, 0.0, -1.0, 1.0, dl=0.2)
    szk = K.lalka(st, t, "miyamoto", "miyamoto", X_M, h=318, flip=fl, wejscie=False, przod=przod, tyl=A.tor(t, (0, 16), (t_j - 0.12, 20), (t_j + 0.1, 150), (t_j + 0.5, 120), (T, 140)), lift=s_m, sink=0.12 * A.puls(t, t_j - 0.16, 0.1, 0.02, 0.06), lean=A.tor(t, (0, 6), (t_o, 9), (t_t, 11), (t_t + 0.5, 0), (T, 0)), kiwa=A.tor(t, (0, 12), (t_o + 0.1, 16), (t_t, 18), (t_t + 0.5, 0), (t_j, -10), (T, -8)),
                  mina=[(0.0, "neutral"), (t_o, "zdziwienie"), (t_t + 0.1, "radosc")], mrugaj=t < t_j)
    olowek_za_uchem(st, t, szk)
    W.swiatlo(st, w, t, dim=1.0, extra=RANO)
