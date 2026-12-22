"""Miejsce: blat biurka prezesa z księgą długów, widziany z góry (PLAN_MIEJSC: ksiega_z_gory, ciasny kadr, bez ścian).

Znak rozpoznawczy: zielone sukno i czerwony atrament. Blat to płaska tafla przodem do kamery; rzeczy leżą na nim, cień pada w dół.
Ujęcia: gang_bankrut (atrament), dlug_suma (pęknięty blat), auto_splata (spłata).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "ksiega_z_gory"
DREWNO, SUKNO, SKORA, PAPIER = (126, 70, 44), (52, 98, 74), (148, 40, 38), (248, 240, 220)
CZERW = (196, 34, 34)
CX_, CY_ = 640, 360
P_BLAT, P_RZ = 0.70, 0.74


@KL.klocek
def blat(polowa=0, seed=6201):
    """Blat z góry (arkusz 1900 × 1000): drewno, zielone sukno w ramce ze złotą nitką. polowa −1/+1 — lewa/prawa część z pęknięciem."""
    im = KL.sklej(1900, 1000, [(KL.R(0, 0, 1900, 1000), DREWNO, dict(cien=0, shade=0.08)), (KL.R(330, 120, 1570, 880), KL.sh(DREWNO, 0.7), dict(edge=2)), (KL.R(342, 132, 1558, 868), SUKNO, dict(edge=1, kind="gladki", contrast=0.8))], seed)
    from PIL import Image, ImageDraw

    def rys(d):
        d.rectangle([360, 150, 1540, 850], outline=(210, 172, 92, 220), width=3)
        for i in range(12):
            y = 30 + 84 * i
            d.line([(0, y), (320, y + 6)], fill=KL.sh(DREWNO, 0.78) + (120,), width=3)
            d.line([(1580, y), (1900, y - 5)], fill=KL.sh(DREWNO, 0.78) + (120,), width=3)
    im = KL.warstwa(im, rys)
    if polowa:
        m = Image.new("L", im.size, 0)
        lin = [(950 + dx, y) for y, dx in zip(range(-20, 1040, 75), (6, -18, 22, -12, 26, -22, 14, -26, 20, -10, 24, -16, 12, -20, 8))]
        ImageDraw.Draw(m).polygon(([(0, -20)] + lin + [(0, 1030)]) if polowa < 0 else ([(1900, -20)] + lin + [(1900, 1030)]), fill=255)
        im.putalpha(m)
    return im


@KL.klocek
def strona(n=0, naglowek="", w=250, h=330, seed=6203):
    """Strona księgi (rewers cyfr: kolumny kresek zamiast liczb), opcjonalny nagłówek."""
    im = KL.sklej(w, h, [(KL.R(1, 1, w - 1, h - 1), KL.sh(PAPIER, 1.0 - 0.02 * (n % 3)), dict(edge=1, kind="gladki"))], seed + n)

    def rys(d):
        if naglowek:
            KL.napis(d, (w / 2, 34), naglowek, 34, (56, 44, 44), waga=900)
        for i in range(12):
            y = 66 + 21 * i
            d.line([(18, y), (w - 18, y)], fill=(170, 190, 200, 170), width=1)
            d.line([(24, y - 7), (84 + (i * 37 + n * 13) % 46, y - 7)], fill=(110, 104, 110, 190), width=4)
            d.line([(w - 78 + (i * 29 + n * 7) % 30, y - 7), (w - 24, y - 7)], fill=(110, 104, 110, 190), width=4)
        d.line([(w * 0.62, 50), (w * 0.62, h - 14)], fill=(206, 110, 100, 170), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def okladka(w=560, h=370, seed=6205):
    """Otwarta okładka od środka: czerwona skóra, wyklejka, grzbiet pośrodku."""
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), SKORA, dict(edge=2, shade=0.1)), (KL.R(12, 12, w - 12, h - 12), (206, 186, 150), dict(edge=1)), (KL.R(w / 2 - 15, 0, w / 2 + 15, h), KL.sh(SKORA, 0.8), dict(edge=1))], seed)


@KL.klocek
def zamknieta(w=290, h=370, seed=6207):
    """Zamknięta księga długów z góry: czerwona skóra, złote okucia, tytuł DEBTS."""
    im = KL.sklej(w, h, [(KL.R(8, 8, w, h), (232, 222, 196), dict(edge=2)), (KL.R(0, 0, w - 8, h - 8), SKORA, dict(edge=2, shade=0.16)), (KL.R(0, 0, 34, h - 8), KL.sh(SKORA, 0.78), dict(edge=1)),
                           *[(KL.P([(x, y), (x + sx * 46, y), (x, y + sy * 46)]), (212, 170, 84), dict(edge=1)) for x, y, sx, sy in ((w - 9, 1, -1, 1), (w - 9, h - 9, -1, -1))]], seed)

    def rys(d):
        d.rectangle([60, 36, w - 34, h - 44], outline=(212, 170, 84, 230), width=3)
        KL.napis(d, (w / 2 + 13, h * 0.4), "DEBTS", 50, (230, 190, 104), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def kalamarz(lezy=False, seed=6209):
    """Kałamarz z góry (stoi: okrągły) albo przewrócony (z boku, szyjką w lewo)."""
    if not lezy:
        return KL.sklej(90, 90, [(KL.E(45, 45, 43, 43), (70, 90, 110), dict(edge=2)), (KL.E(45, 45, 25, 25), (46, 60, 78), dict(edge=2)), (KL.E(45, 45, 17, 17), (150, 26, 28), dict(edge=1))], seed)
    return KL.sklej(130, 96, [(KL.R(40, 6, 126, 90), (70, 90, 110), dict(edge=2, shade=0.2)), (KL.R(16, 28, 44, 68), (46, 60, 78), dict(edge=1)), (KL.R(4, 22, 20, 74), (96, 116, 134), dict(edge=1)), (KL.R(74, 6, 126, 90), (150, 26, 28), dict(edge=1, cien=0))], seed)


@KL.klocek
def plama_atramentu(i=0, seed=6211):
    """Kleks czerwonego atramentu z papieru (420 × 360): zlane koła o nierównym brzegu."""
    import random
    r = random.Random(seed + i)
    k = [KL.E(210, 180, 150, 118)]
    for j in range(16):
        a = j * math.tau / 16 + r.uniform(-0.1, 0.1)
        k.append(KL.E(210 + 142 * math.cos(a), 180 + 112 * math.sin(a), r.uniform(26, 58), r.uniform(22, 50)))
    im = KL.sklej(420, 360, [(KL.M(*k), CZERW, dict(edge=1, kind="gladki", contrast=0.5, cien=0.1))], seed + i)
    return KL.warstwa(im, lambda d: [d.arc([80 + 30 * j, 70 + 24 * j, 330 - 26 * j, 270 - 20 * j], 200, 262, fill=(250, 150, 140, 150), width=6) for j in range(2)])


def lezy(st, nazwa, img, x, y, w, p, rot=0.0, cien=5, **kw):
    """Rzecz leżąca na blacie: środek w (x, y), cień w dół."""
    u = K.uk(st, st.t)
    u.put(nazwa, KL.spr(nazwa, img), x, y, p, "rzecz", w=w, anchor=(0.5, 0.5), rot=rot, shadow=(cien * 0.6, cien, cien + 2, 0.45), **kw)


def tlo(st, t, pek=0.0, spodnia=0.0):
    """Blat z góry; pek 0..1 — szerokość pęknięcia (połowy rozjeżdżają się i pochylają do środka)."""
    st.put(KL.spr("ciemność pod blatem", W.arkusz(300, 170, [(KL.R(0, 0, 300, 170), (34, 20, 18), dict(cien=0, kind="gladki"))], 6213), rim=0, crop=False, pad=0), CX_, CY_, 0.5, w=2600, anchor=(0.5, 0.5), shadow=None)
    if spodnia > 0.01:
        lezy(st, "druga księga", zamknieta(), CX_ + 4, CY_ + 214, 330, 0.62, rot=-5, alpha=min(1.0, 3 * spodnia))
    if pek <= 0.001:
        st.put(KL.spr("blat", blat(), rim=0, crop=False, pad=0), CX_, CY_, P_BLAT, w=1900, anchor=(0.5, 0.5), shadow=None)
        return
    for s in (-1, 1):
        st.put(KL.spr(f"blat {s}", blat(s), rim=2, crop=False, pad=0), CX_ + s * 92 * pek, CY_, P_BLAT, w=1900, anchor=(0.5, 0.5), rot=s * 1.8 * pek, shadow=(s * -3, 6, 9, 0.5))


def s_gang_bankrut(st, w, t, T):
    """D: blat z góry. Kartki księgi odklejają się od grzbietu tak samo jak karty: ciągną się nitki kleju; na „unglued” grzbiet puszcza
    i strony rozsuwają się po blacie; na „going broke” kałamarz przewraca się i czerwony atrament zalewa stronę po stronie — widać tylko
    nagłówek BALANCE."""
    t_u, t_n, t_b = sl("gang_bankrut", "unglued"), sl("gang_bankrut", "Nintendo"), sl("gang_bankrut", "going")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (610, 356)), (t_u, (640, 366)), (t_b, (660, 360)), (T, (620, 340))), ruch_="stoi", seed=650, pf=P_RZ, wejscie=(0, -46, 0.7), wstrzas=[(t_u, 8), (t_b - 0.1, 6)])
    W.zbliz(st, A.tor(t, (0.0, 1.3), (t_u - 0.1, 1.34), (t_u + 0.6, 1.02), (t_b, 1.0), (T, 1.12)))
    tlo(st, t)
    puszcza = A.ruch(A.okno(t, t_u - 0.02, t_u + 0.6), 0.02, 0.05)
    drz = 1.6 * math.sin(t * 24) * A.okno(t, t_u - 0.5, t_u) * (1 - A.okno(t, t_u, t_u + 0.1))
    lezy(st, "okładka", okladka(), CX_ - 4, CY_ + drz, 560, P_RZ - 0.02, rot=-2 + 0.4 * drz)
    # strony: (nagłówek, x0, y0, obrót) → (x1, y1, obrót) po rozsunięciu
    ST = [("", -126, -4, -3, -330, -40, -17), ("", 128, 2, -1, 330, 66, 15), ("", -122, 4, -1, -196, 128, 9), ("", 122, -4, -3, 214, -122, -12), ("BALANCE", 124, 0, -2, 16, 10, -4)]
    for i, (nag, xa, ya, ra, xb, yb, rb) in enumerate(ST):
        s_ = -1 if xa < 0 else 1
        zw = 0.22 * A.gladko(A.okno(t, 0.05 + 0.22 * i, t_u)) * (1 - puszcza)  # brzeg przy grzbiecie wstaje, strona odchodzi od szycia
        q = puszcza
        x = CX_ + xa + (xb - xa) * q + s_ * 26 * zw * 4
        y = CY_ + ya + (yb - ya) * q + drz
        lezy(st, f"strona {i}", strona(i, nag), x, y, 250, P_RZ + 0.004 * i, rot=ra + (rb - ra) * q + 3 * s_ * zw * 4 + (1.2 * math.sin(t * 9 + i) * zw * 4), cien=4 + 26 * zw, sx=1 - 0.10 * zw * 4)
        if zw > 0.02 and t < t_u:  # nitki kleju między stroną a grzbietem
            for j in range(5):
                yy = y - 120 + 60 * j
                st.line([(CX_ + s_ * 6, yy + 6), (CX_ + s_ * 24, yy + 12 * zw), (x - s_ * 120, yy)], P_RZ + 0.0205, width=2.6, color=(240, 226, 172), alpha=0.95)
    # kałamarz i atrament
    XK, YK = 960, 210
    prz = A.gladko(A.okno(t, t_b - 0.16, t_b))
    if t < t_u:
        lezy(st, "kałamarz", kalamarz(), XK, YK, 90, P_RZ + 0.03)
    elif t < t_b - 0.08:  # zawadzony stroną: kołysze się coraz mocniej
        kol = math.sin((t - t_u) * 13) * (0.4 + 0.6 * A.okno(t, t_u, t_b))
        lezy(st, "kałamarz", kalamarz(), XK + 5 * kol, YK, 90, P_RZ + 0.03, rot=9 * kol, sx=1 - 0.09 * abs(kol))
    else:
        lezy(st, "kałamarz", kalamarz(True), XK - 26 * prz, YK + 4, 124, P_RZ + 0.05, rot=-24 * prz)
    zal = A.okno(t, t_b - 0.05, T - 0.35)
    if zal > 0:
        KL_ = [(840, 232, 0.0, 0.8), (690, 210, 0.1, 0.9), (800, 400, 0.2, 1.05), (560, 330, 0.3, 1.1), (680, 500, 0.4, 1.0), (430, 240, 0.48, 1.0), (470, 470, 0.56, 1.05), (930, 520, 0.6, 1.0), (300, 380, 0.66, 1.05), (560, 130, 0.72, 0.8)]
        for i, (x, y, t0, s) in enumerate(KL_):
            q = A.okno(zal, t0, t0 + 0.34)
            if q > 0:
                e = 1 - (1 - q) ** 2.4
                if i in (1, 9):  # nagłówek BALANCE zostaje odsłonięty: atrament opływa go z dwóch stron
                    y += 0
                st.put(KL.spr(f"atrament {i % 4}", plama_atramentu(i % 4), rim=0), x, y, P_RZ + 0.024 + 0.0003 * i, w=440 * s * e + 6, anchor=(0.5, 0.5), rot=i * 47, shadow=(1, 2, 3, 0.3))
        # nagłówek na wierzchu: pasek papieru z tej samej strony, którego atrament jeszcze nie przykrył
        lezy(st, "nagłówek BALANCE", naglowek(), CX_ + 16 + 11, CY_ + 10 - 131, 214, P_RZ + 0.03, rot=-4, cien=0)
        K.uk(st, t).napis("nagłówek BALANCE", (0.12, 0.2, 0.88, 0.8), "BALANCE")
    W.swiatlo(st, w, t, dim=1.0, extra=(1.05, 1.02, 0.96))


@KL.klocek
def naglowek(seed=6215):
    im = strona(4, "BALANCE")
    c = im.crop((18, 12, 232, 56))
    from PIL import Image, ImageDraw, ImageChops
    m = Image.new("L", c.size, 0)
    d = ImageDraw.Draw(m)
    for i in range(12):
        d.ellipse([-14 + 18 * i, 2 + 3 * (i % 3), 30 + 18 * i, 40 - 3 * (i % 2)], fill=255)
    c.putalpha(ImageChops.multiply(c.getchannel("A"), m))
    return c


@KL.klocek
def strony_sumy(napis=True, seed=6217):
    """Otwarta rozkładówka z sumą ¥5,000,000,000, której zera wychodzą poza stronę (780 × 330)."""
    im = KL.sklej(780, 330, [(KL.R(110, 4, 388, 326), PAPIER, dict(edge=1, kind="gladki")), (KL.R(392, 4, 670, 326), KL.sh(PAPIER, 0.98), dict(edge=1, kind="gladki"))], seed)

    def rys(d):
        for i in range(12):
            y = 34 + 24 * i
            if not 110 < y < 214:
                d.line([(126, y), (372, y)], fill=(170, 190, 200, 170), width=1)
                d.line([(408, y), (654, y)], fill=(170, 190, 200, 170), width=1)
        KL.napis(d, (390, 162), "¥5,000,000,000", 86, CZERW, waga=900)
    return KL.warstwa(im, rys)


def s_dlug_suma(st, w, t, T):
    """D: księga długów spada z góry na blat i podskakuje; na „five billion” otwiera się na ¥5,000,000,000, zera wychodzą poza stronę;
    na „one desk” blat pęka pod jej ciężarem, a w szczelinie widać drugą księgę."""
    t_5, t_o = sl("dlug_suma", "five"), sl("dlug_suma", "one")
    t_s = 0.2
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (640, 350)), (t_o, (640, 360)), (t_o + 0.25, (640, 384)), (T, (644, 392))), ruch_="stoi", seed=652, pf=P_RZ, wstrzas=[(t_s, 16), (t_s + 0.3, 6), (t_o, 18)])
    W.zbliz(st, A.tor(t, (0.0, 1.06), (t_5, 1.12), (t_o - 0.1, 1.2), (t_o + 0.25, 0.92), (T, 0.98)))
    pek = A.ruch(A.okno(t, t_o - 0.03, t_o + 0.3), 0.0, 0.12) * 0.85 + 0.15 * A.okno(t, t_o + 0.3, T)
    tlo(st, t, pek=pek, spodnia=pek)
    # upadek: księga leci od kamery ku blatowi (maleje), podskakuje, kurz
    sp = A.okno(t, -0.15, t_s)
    pod = 0.10 * math.sin(math.pi * A.okno(t, t_s, t_s + 0.26))
    sk = 1.0 + 1.5 * (1 - sp ** 2) + pod
    otw = A.gladko(A.okno(t, t_5 - 0.1, t_5 + 0.24))
    zap = -64 * pek
    if otw < 0.5:
        lezy(st, "księga długów", zamknieta(), CX_ + 130 * otw, CY_, 290 * sk, P_RZ + 0.01, rot=-5 + 40 * (1 - sp), cien=6 + 60 * (sk - 1), sx=1 - 1.2 * otw)
    else:
        lezy(st, "okładka", okladka(), CX_, CY_ + zap, 580 * (0.55 + 0.45 * (2 * otw - 1)), P_RZ + 0.002, rot=-2 - 3 * pek)
        rozl = 1.0 + 0.08 * A.puls(t, t_5 + 0.2, 0.08, 0.02, 0.2)
        lezy(st, "strony sumy", strony_sumy(), CX_, CY_ + zap, 780 * (2 * otw - 1) ** 0.6 * rozl, P_RZ + 0.01, rot=-2 - 3 * pek, cien=3)
        if otw >= 1:
            K.uk(st, t).napis("strony sumy", (0.06, 0.34, 0.94, 0.64), "¥5,000,000,000")
    for i in range(12):  # kurz spod księgi
        q = (t - t_s) / 0.7
        if 0 < q < 1:
            a = i * math.tau / 12
            st.put(KL.spr("kurz", W.obloczek(seed=51 + i % 4)), CX_ + (190 + 190 * q ** 0.6) * math.cos(a), CY_ + (200 + 130 * q ** 0.6) * math.sin(a), P_RZ, h=40 + 60 * q, anchor=(0.5, 0.5), alpha=0.75 * (1 - q), shadow=None, tint=(0.9, 0.84, 0.74), rot=60 * i)
    if t > t_o:  # drzazgi
        for i in range(14):
            q = (t - t_o) / (0.5 + 0.03 * i)
            if q < 1:
                a = -1.4 + 0.42 * i
                st.put(KL.spr("drzazga", W.arkusz(40, 10, [(KL.P([(0, 5), (30, 0), (40, 4), (28, 10)]), (176, 112, 70), dict(edge=1))], 6219)), CX_ + 340 * q * math.cos(a * 2.3), CY_ - 230 + 40 * i + 90 * q * math.sin(a), P_RZ + 0.03, w=44, anchor=(0.5, 0.5), rot=600 * q + 40 * i, alpha=min(1.0, 3 * (1 - q)))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.05, 1.02, 0.96))


@KL.klocek
def banknoty(seed=6221):
    """Paczka banknotów z góry i z boku (120 × 74): zielonkawy papier, banderola ze znakiem ¥."""
    im = KL.sklej(120, 74, [(KL.R(4, 12, 118, 72), (166, 178, 140), dict(edge=2)), (KL.R(2, 2, 114, 60), (214, 222, 184), dict(edge=1, kind="gladki")), (KL.R(38, 0, 78, 72), (244, 236, 210), dict(edge=1))], seed)

    def rys(d):
        d.rectangle([9, 9, 107, 53], outline=(130, 146, 108, 220), width=2)
        KL.napis(d, (58, 32), "¥", 40, (176, 52, 44), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def ksiazka_yokoi(seed=6223):
    """Otwarta książka wspomnień (250 × 160): na prawej stronie podpis GUNPEI YOKOI."""
    im = KL.sklej(250, 160, [(KL.R(2, 4, 248, 158), (72, 96, 122), dict(edge=2)), (KL.R(10, 8, 124, 150), PAPIER, dict(edge=1, kind="gladki")), (KL.R(126, 8, 240, 150), KL.sh(PAPIER, 0.98), dict(edge=1, kind="gladki"))], seed)

    def rys(d):
        for i in range(8):
            d.line([(20, 26 + 14 * i), (112 - 18 * (i % 3 == 2), 26 + 14 * i)], fill=(140, 134, 130, 200), width=3)
            if i < 4:
                d.line([(136, 26 + 14 * i), (230 - 14 * (i % 2), 26 + 14 * i)], fill=(140, 134, 130, 200), width=3)
        KL.napis(d, (183, 100), "GUNPEI", 23, (60, 74, 110), waga=900)
        KL.napis(d, (183, 125), "YOKOI", 23, (60, 74, 110), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def kartka_roku(seed=6225):
    """Kartka kalendarza 1981 (z góry)."""
    im = KL.sklej(150, 170, [(KL.R(2, 2, 148, 168), (250, 246, 232), dict(edge=1, kind="gladki")), (KL.R(2, 2, 148, 34), (150, 44, 40), dict(edge=1))], seed)

    def rys(d):
        KL.napis(d, (75, 76), "1981", 50, (54, 44, 42), waga=900)
        for i in range(10):
            d.rectangle([22 + 23 * (i % 5), 112 + 24 * (i // 5), 36 + 23 * (i % 5), 126 + 24 * (i // 5)], fill=(150, 140, 128, 150))
    return KL.warstwa(im, rys)


def s_auto_splata(st, w, t, T):
    """D, odjazd: Yamauchi (głowa i bark u góry kadru, pochylony nad blatem) uderza stemplem w księgę długów: PAID; na „about a year” spada jedna
    kartka kalendarza, a księga chudnie do pojedynczej kartki; na „Yokoi wrote” na brzegu blatu leży otwarta książka z podpisem GUNPEI YOKOI;
    na „billions of yen” pęknięty blat prostuje się i lądują na nim paczki banknotów ¥."""
    t_g, t_a, t_y, t_b = sl("auto_splata", "gone"), sl("auto_splata", "about"), sl("auto_splata", "Yokoi"), sl("auto_splata", "billions")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (668, 318)), (t_g + 0.5, (664, 326)), (t_y, (690, 370)), (t_b, (650, 366)), (T, (640, 360))), ruch_="stoi", seed=654, pf=P_RZ, wejscie=(0, -40, 0.7), wstrzas=[(t_g, 12)] + [(t_b + 0.13 * i, 4) for i in range(5)])
    W.zbliz(st, A.tor(t, (0.0, 1.06), (t_g, 1.0), (t_a + 0.5, 1.06), (t_y + 0.3, 1.16), (t_b + 0.1, 0.94), (T, 0.86)))
    pek = 0.8 * (1 - A.ruch(A.okno(t, t_b - 0.1, t_b + 0.35), 0.06, 0.04))
    tlo(st, t, pek=max(0.0, pek))
    chud = A.okno(t, t_a - 0.1, t_a + 1.0)
    XK, YK = 640, 400
    n = max(1, int(round(7 * (1 - chud))))
    if chud < 1:
        lezy(st, "okładka", okladka(), XK, YK, 580 * (1 - 0.0 * chud), P_RZ, rot=-2, cien=8, alpha=1 - A.okno(chud, 0.75, 1.0))
    # strony wyskakują z księgi jedna po drugiej i ulatują w górę kadru, zostaje jedna
    for i in range(7):
        q = A.okno(chud, i / 8, i / 8 + 0.4)
        if i == 6:
            q = 0
        if q >= 1:
            continue
        s_ = -1 if i % 2 == 0 else 1
        x = XK + s_ * 126 * (1 if i < 6 else 0.0 + 1.0 * (1 - A.gladko(A.okno(chud, 0.6, 1.0)))) + 560 * s_ * q * q
        lezy(st, f"strona {i}", strona(i, "" if i < 6 else "BALANCE"), x, YK - 520 * q * q, 250 * (1 + 0.5 * q), P_RZ + 0.012 - 0.001 * i + 0.05 * (q > 0), rot=-2 + s_ * 70 * q, cien=4 + 30 * q)
    zostaje = (XK + 126 * (1 - A.gladko(A.okno(chud, 0.6, 1.0))), YK)
    if t > t_g:
        img = W.odbitka("PAID", 190, 92, (196, 40, 36))
        K.uk(st, t).put("odcisk PAID", KL.spr("odcisk PAID", img, rim=0, crop=False, pad=0), zostaje[0], zostaje[1] + 10, P_RZ + 0.021, "rzecz", w=196, anchor=(0.5, 0.5), rot=-10, shadow=None)
        K.uk(st, t).napis("odcisk PAID", (0.1, 0.12, 0.9, 0.88), "PAID", oprocz=("stempel", "yamauchi", "kartka roku", "banknoty 0", "banknoty 1", "banknoty 2", "banknoty 3", "banknoty 4", "banknoty 5"))
    # Yamauchi od góry kadru: pochylony nad blatem, stempel
    chowa = A.gladko(A.okno(t, t_a + 0.2, t_a + 0.9))
    u = K.uk(st, t)
    u.rzedy["nad_blatem"] = P_RZ - 0.012
    cel = A.tor(t, (0.0, (770, 214)), (t_g - 0.2, (786, 160)), (t_g, (760, 316)), (t_g + 0.25, (760, 316)), (t_g + 0.7, (780, 200)))
    dol = 546 - 460 * chowa
    if chowa < 1:
        ya = K.lalka(st, t, "yamauchi", "yamauchi", 684, h=560, y=dol, flip=1.0, wejscie=False, rzad="nad_blatem", siedzi=True, przod=W.dosieg(cel), tyl=24, lean=A.tor(t, (0, 2), (t_g - 0.2, -3), (t_g, 4), (t_g + 0.6, 0)),
                     mina=[(0.0, "neutral"), (t_g + 0.3, "radosc")], kiwa=A.tor(t, (0, 4), (t_g, 12), (t_g + 0.6, 0)))
        hx, hy = ya["przod"]["dlon"]
        W.rzecz(st, t, "stempel", W.stempel(), hx, hy, 122, P_RZ + 0.06, anchor=(0.5, 0.2), rot=A.tor(t, (0, 8), (t_g - 0.2, 14), (t_g, 0)))
    qk = A.okno(t, t_a - 0.05, t_a + 0.75)  # jedna kartka kalendarza
    if qk > 0:
        lezy(st, "kartka roku", kartka_roku(), 380 - 40 * math.sin(qk * 7) * (1 - qk), -60 + 420 * qk ** 1.3 + 20, 150 * (1.5 - 0.5 * qk), P_RZ + 0.035, rot=-30 * (1 - qk) + 8, cien=6 + 30 * (1 - qk))
    qy = A.ruch(A.okno(t, t_y - 0.35, t_y + 0.1), 0.0, 0.04)  # książka Yokoia wsuwa się na brzeg blatu z prawej
    if t > t_y - 0.35:
        lezy(st, "książka Yokoia", ksiazka_yokoi(), 1320 - 370 * qy, 480, 270, P_RZ + 0.02, rot=6, cien=7)
        if t > t_y + 0.2:
            u.napis("książka Yokoia", (0.56, 0.52, 0.92, 0.86), "GUNPEI YOKOI", oprocz=("banknoty 5",))
    for i, (x, y, r) in enumerate(((330, 470, -8), (450, 206, 5), (820, 236, -6), (470, 560, 10), (1010, 300, 8), (770, 590, -4))):
        q = A.okno(t, t_b - 0.12 + 0.13 * i, t_b + 0.13 * i)
        if q > 0:
            odb = 0.12 * math.sin(math.pi * A.okno(t, t_b + 0.13 * i, t_b + 0.13 * i + 0.2))
            for k in range(3):
                lezy(st, f"banknoty {i}", banknoty(), x + 4 * k, y - 9 * k - 260 * (1 - q * q), 132 * (1 + 0.7 * (1 - q) + odb), P_RZ + 0.03 + 0.0004 * (3 * i + k), rot=r, cien=5 + 40 * (1 - q) if k == 0 else 3)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.05, 1.02, 0.96))
