"""Bohater filmu „Milioner 1945”: owalne okulary, wąs i bródka, bluza z szerokim kapturem, limonkowa koszulka.
Arkusze do animacji: tulow(), kaptur(), glowa(mina, wzrok, mrug), ramie(), przedramie(dlon)."""
import os
os.environ["BUZIA"] = "K"
import lalka_baza as B
from lalka_baza import *
from lalka_baza import _na, brzeg, SZCZEKA
WL = (44, 33, 30); ZAR = (92, 62, 46); BLUZA = (126, 109, 102); LIMONKA = (188, 206, 44); CZARNE = (44, 44, 52); OPR = (50, 26, 22)
CX = 220


def _szwy(im, linie, klip, gr=1.5, a=0.55):
    kreski(im, linie, sh(BLUZA, 0.45), a, gr, klip)


@lru_cache(None)
def tulow():
    im = Image.new("RGBA", (px(W), px(H)), (0, 0, 0, 0)); cx = CX
    for x0, x1, k in ((cx - 65, cx - 3, 1.0), (cx + 3, cx + 65, 0.9)):
        im = klej(im, kawalek(W, H, [(x0, 560), (x1, 560), (x1 - 5, 800), (x0 + 7, 800)], sh(CZARNE, k), 131 + x0, shade=0.1))
    for x0, zn, k in ((cx - 34, -1, 1.0), (cx + 34, 1, 0.94)):
        but = krzywa([(x0 - zn * 29, 798), (x0, 792), (x0 + zn * 29, 798), (x0 + zn * 38, 816), (x0 + zn * 30, 831), (x0 - zn * 22, 831), (x0 - zn * 32, 816)], 6)
        im = klej(im, kawalek(W, H, but, sh((214, 206, 190), k), 141 + x0, edge=3))
    im = klej(im, kawalek(W, H, [(cx - 25, 250), (cx + 25, 250), (cx + 30, 345), (cx - 30, 345)], sh(SKORA, 0.86), 151, "gladki", edge=0))
    ks = krzywa([(cx - 40, 312), (cx - 84, 322), (cx - 106, 356), (cx - 102, 470), (cx - 98, 586), (cx - 40, 594), (cx + 40, 594),
                 (cx + 98, 586), (cx + 102, 470), (cx + 106, 356), (cx + 84, 322), (cx + 40, 312)], 8)
    klip = Z.rough_mask(P(ks), px(W), px(H), 3.0, 161)
    bl = Z.paper(klip, BLUZA, "gnieciony", 162, edge=5, contrast=0.8, shade=0.14)
    im = klej(im, bl)
    # limonkowa koszulka w dekolcie i dekolt na szyję
    im = klej(im, kawalek(W, H, krzywa([(cx - 38, 318), (cx - 14, 330), (cx + 14, 330), (cx + 38, 318), (cx + 26, 368), (cx + 5, 412), (cx - 20, 372)], 7), LIMONKA, 171, "gladki", edge=3))
    im = klej(im, kawalek(W, H, krzywa([(cx - 25, 296), (cx + 25, 296), (cx + 25, 318), (cx, 330), (cx - 25, 318)], 7), sh(SKORA, 0.86), 172, "gladki", edge=0), 0.0)
    sc = [(cx - 97, 568), (cx + 97, 568), (cx + 90, 595), (cx - 90, 595)]
    kl = Z.rough_mask(P(sc), px(W), px(H), 3.0, 191)
    t = Z.paper(kl, sh(BLUZA, 0.84), "gnieciony", 191, edge=3, contrast=0.6)
    _szwy(t, [((cx - 94 + j * 7, 572), (cx - 93 + j * 7, 592)) for j in range(28)], kl, 1.2, 0.35)
    return klej(im, t)


@lru_cache(None)
def kaptur():
    """Kaptur ułożony jak szeroki kołnierz na ramionach: lewa poła pod prawą, prawa z odstającym rogiem."""
    im = Image.new("RGBA", (px(W), px(H)), (0, 0, 0, 0)); cx = CX
    lewa = krzywa([(cx - 29, 272), (cx - 56, 282), (cx - 84, 308), (cx - 92, 338), (cx - 74, 372), (cx - 40, 408), (cx + 4, 436), (cx + 10, 420), (cx - 10, 384), (cx - 23, 344), (cx - 27, 308)], 8)
    prawa = krzywa([(cx + 29, 272), (cx + 56, 280), (cx + 84, 304), (cx + 104, 340), (cx + 112, 372), (cx + 80, 376), (cx + 46, 406), (cx + 8, 438), (cx - 2, 426), (cx + 13, 386), (cx + 24, 344), (cx + 27, 308)], 8)
    for q, sd, k, lin in ((lewa, 181, 1.12, [((cx - 40 - j * 5, 296 + j * 5), (cx - 28 - j * 5, 372 + j * 4)) for j in range(3)]),
                          (prawa, 183, 1.05, [((cx + 40 + j * 5, 296 + j * 5), (cx + 28 + j * 5, 372 + j * 4)) for j in range(3)])):
        kl = Z.rough_mask(P(q), px(W), px(H), 3.0, sd)
        t = Z.paper(kl, sh(BLUZA, k), "gnieciony", sd, edge=5, contrast=0.7)
        _szwy(t, lin, kl, 1.3, 0.26)
        im = klej(im, t, 0.6)
    return im


@lru_cache(None)
def reka(seed=5):
    w, h = 120, 320
    im = Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))
    im = klej(im, kawalek(w, h, krzywa([(70, 256), (88, 268), (90, 284), (80, 286), (70, 274)], 6), sh(SKORA, 0.95), seed + 1, "gladki", edge=2))
    im = klej(im, kawalek(w, h, krzywa([(44, 252), (76, 252), (80, 276), (72, 298), (54, 300), (42, 280)], 8), SKORA, seed + 2, "gladki", edge=3, contrast=0.6))
    kreski(im, [((55, 282), (54, 297)), ((62, 283), (62, 298)), ((69, 281), (70, 295))], INK, 0.55, 1.1)
    ks = krzywa([(30, 24), (60, 8), (92, 24), (95, 130), (88, 246), (34, 246), (25, 130)], 8)
    kl = Z.rough_mask(P(ks), px(w), px(h), 3.0, seed + 9)
    rk = Z.paper(kl, sh(BLUZA, 0.97), "gnieciony", seed + 9, edge=5, contrast=0.8, shade=0.12)
    _szwy(rk, [((34 + j * 3, 176 + j * 11), (52 + j * 4, 188 + j * 9)) for j in range(5)] + [((86 - j * 2, 150 + j * 14), (70, 160 + j * 13)) for j in range(5)], kl, 1.3, 0.28)
    im = klej(im, rk)
    mk = [(35, 234), (87, 234), (83, 260), (39, 260)]
    kl = Z.rough_mask(P(mk), px(w), px(h), 3.0, seed + 4)
    t = Z.paper(kl, sh(BLUZA, 0.84), "gnieciony", seed + 4, edge=3, contrast=0.6)
    _szwy(t, [((38 + j * 6, 238), (39 + j * 5.6, 257)) for j in range(9)], kl, 1.2, 0.35)
    return klej(im, t)


@lru_cache(None)
def glowa(mina="neutral", wzrok=(0, 0), mrug=False):
    g = lambda pts: [(GX + x, GY + y) for x, y in pts]
    lus = lambda pts: [(-x, y) for x, y in pts]
    im = Image.new("RGBA", (px(GW), px(GH)), (0, 0, 0, 0)); r = random.Random(21)
    ucho = krzywa([(-54, -20), (-65, -22), (-71, -10), (-68, 6), (-61, 16), (-48, 17), (-46, 0)], 8)
    for u, sd in ((ucho, 3), (lus(ucho), 4)):
        im = klej(im, kawalek(GW, GH, g(u), sh(SKORA, 0.93), sd, kind="gladki", edge=3))
    pol = [(61, -36)] + SZCZEKA[:-1] + [(13, 80)]
    klip = Z.rough_mask(P(g(krzywa([(0, -96), (50, -80)] + pol + lus(pol)[::-1] + [(-50, -80)], 10))), px(GW), px(GH), 3.0, 5)
    im = klej(im, Z.paper(klip, SKORA, "gladki", 5, edge=5, contrast=0.6))
    kreski(im, [((GX + brzeg(8 + j * 6) - 12 + r.uniform(-3, 2), GY + 10 + j * 6), (GX + 62, GY + 4 + j * 6)) for j in range(5)], (150, 84, 60), 0.38, 1.3, klip)
    b = Image.new("L", im.size, 0); db = ImageDraw.Draw(b)
    for x in (-34, 34):
        db.ellipse([px(GX + x - 13), px(GY + 14), px(GX + x + 13), px(GY + 30)], fill=54)
    t = Image.new("RGBA", im.size, (222, 104, 92, 0)); t.putalpha(ImageChops.multiply(b.filter(ImageFilter.GaussianBlur(px(5))), klip)); im.alpha_composite(t)
    # zarost: wyraźny wąs, wąska bródka po linii szczęki, policzki czyste
    pz = lambda pts: [(px(x), px(y)) for x, y in g(pts)]
    was = krzywa([(-31, 43), (-20, 34), (-8, 31), (0, 33), (8, 31), (20, 34), (31, 43), (22, 41), (10, 38.5), (0, 39.5), (-10, 38.5), (-22, 41)], 6)
    bw = [(brzeg(y) - o, y) for y, o in ((12, 1), (26, 5), (40, 7), (54, 9), (64, 12))]
    zar = Image.new("L", im.size, 0); d = ImageDraw.Draw(zar)
    d.polygon(pz(krzywa([(0, 66)] + bw[::-1] + [(68, 46), (42, 88), (0, 92), (-42, 88), (-68, 46)] + lus(bw), 6)), fill=120)
    d.ellipse([px(GX - 7), px(GY + 55), px(GX + 7), px(GY + 63)], fill=70)
    d.polygon(pz(was), fill=150)
    zar = ImageChops.multiply(zar.filter(ImageFilter.GaussianBlur(px(1.8))), klip)
    t = Image.new("RGBA", im.size, ZAR + (0,)); t.putalpha(zar); im.alpha_composite(t)
    lin, prob = [], 0
    while len(lin) < 330 and prob < 20000:
        prob += 1
        x, y = r.uniform(-62, 62), r.uniform(10, 81)
        if zar.getpixel((px(GX + x), px(GY + y))) > 46:
            sk = (0.05 * x if y < 44 and abs(x) < 34 else 0.02 * x)
            lin.append(((GX + x, GY + y), (GX + x + sk + r.uniform(-0.8, 0.8), GY + y + r.uniform(2.6, 4.6))))
    kreski(im, lin, sh(ZAR, 0.62), 0.72, 1.05, klip)
    # nos
    pn = [(6, -12), (7, 1), (9, 10), (14.5, 17), (12.5, 25.5), (5, 27.5)]
    im = klej(im, kawalek(GW, GH, g(krzywa([(0, -15)] + pn + [(0, 29)] + lus(pn)[::-1], 7)), sh(SKORA, 1.02), 13, "gladki", edge=2, contrast=0.6), 0.6)
    kreski(im, [((GX - 9, GY + 23.5), (GX - 4, GY + 25.2)), ((GX + 4, GY + 25.2), (GX + 9, GY + 23.5))], INK, 0.75, 2.2)
    kreski(im, [((GX + 3 + j * 0.8, GY + 2 + j * 4.4), (GX + 8 + j * 1.3, GY - 1 + j * 4.4)) for j in range(5)], (150, 84, 60), 0.45, 1.1)
    # włosy: krótkie boki, potargana góra, grzywka z ostrych kosmyków różnej długości, odsłonięte skronie
    bok = [(-52, -80), (-41, -74), (-49, -54), (-53, -32), (-56, -16), (-61, -12), (-63, -30), (-64, -54)]
    for q, sd in ((bok, 17), (lus(bok), 18)):
        im = klej(im, kawalek(GW, GH, g(q), sh(WL, 1.25), sd, "gladki", edge=0, contrast=1.3), 0.3)
    gora = [(-63, -54), (-66, -74), (-61, -92), (-54, -100), (-49, -108), (-41, -109), (-34, -117), (-24, -116), (-15, -123), (-7, -119), (2, -125), (11, -120),
            (21, -123), (28, -116), (38, -115), (44, -107), (52, -104), (57, -94), (64, -86), (66, -70), (63, -54)]
    zeby = [(56, -66), (48, -63), (43, -58), (37, -62), (31, -49), (26, -58), (20, -47), (14, -57), (8, -51), (2, -47), (-3, -56), (-9, -44), (-15, -54), (-22, -47), (-28, -58), (-35, -53), (-41, -62), (-49, -61), (-56, -66)]
    hk = Z.rough_mask(P(g(gora + zeby)), px(GW), px(GH), 1.6, 19)
    im = klej(im, Z.paper(hk, WL, "gladki", 19, edge=0, contrast=1.7), 0.6)
    pas = []
    for gy, dy, ile in ((-124, -98, 44), (-110, -78, 50), (-92, -52, 58)):
        for j in range(ile):
            u = (j + r.uniform(0.1, 0.9)) / ile * 2 - 1
            y0, y1 = gy + r.uniform(-4, 12), dy + r.uniform(-10, 6)
            zw = lambda y: 30 + 34 * min(1.0, max(0.0, (y + 126) / 56)) ** 0.7
            krz = 5 * math.sin(u * 7 + gy)  # kosmyki nie leżą równo
            m_ = (GX + u * (zw(y0) + zw(y1)) / 2 + krz, GY + (y0 + y1) / 2)
            pas += [((GX + u * zw(y0) * 0.94, GY + y0), m_), (m_, (GX + u * zw(y1), GY + y1))]
    for i, (kol, a, gr) in enumerate((((16, 11, 12), 0.8, 1.9), ((112, 84, 70), 0.42, 1.2), ((74, 54, 46), 0.8, 1.6))):
        kreski(im, [q for j in range(i, len(pas) // 2, 3) for q in pas[2 * j:2 * j + 2]], kol, a, gr, hk)

    d = ImageDraw.Draw(im)
    L = lambda pts, gr, kol=INK, a=245: d.line([(px(GX + x), px(GY + y)) for x, y in pts], fill=kol + (a,), width=px(gr), joint="curve")
    E = lambda cx, cy, rx, ry, **kw: d.ellipse([px(GX + cx - rx), px(GY + cy - ry), px(GX + cx + rx), px(GY + cy + ry)], **kw)
    F = lambda pts, kol: d.polygon([(px(GX + x), px(GY + y)) for x, y in pts], fill=kol)
    for zn in (-1, 1):
        ex, ey = 32 * zn, -9
        zew, wew, wys = {"neutral": (-21, -19, 4), "radosc": (-24, -25, 6), "zdziwienie": (-29, -30, 7), "panika": (-20, -32, 0)}[mina]
        xz, xw = ex + 20 * zn, ex - 15 * zn; xs = (xz + xw) / 2 + 2 * zn; ys = ey + (zew + wew) / 2 - wys
        F([(xz, ey + zew - 1), (xs, ys - 3.4), (xw, ey + wew - 3), (xw, ey + wew + 3), (xs, ys + 3), (xz, ey + zew + 1.4)], sh(WL, 1.25) + (250,))
        luk = lambda dy, h: [(ex - 11, ey + dy), (ex - 6, ey + dy - h * 0.75), (ex, ey + dy - h), (ex + 6, ey + dy - h * 0.75), (ex + 11, ey + dy)]
        if mrug:
            L([(ex - 11, ey + 1), (ex - 6, ey + 4), (ex, ey + 5), (ex + 6, ey + 4), (ex + 11, ey + 1)], 3.4); continue
        if mina == "radosc":
            L(luk(5, 8), 3.6); continue
        if mina == "neutral":
            L(luk(-3 + wzrok[1] * 0.4, 3), 3.2)
        ex, ey = ex + wzrok[0], ey + wzrok[1]
        if mina == "neutral":
            m = 1.32 if B.KRES else 1.0
            E(ex, ey + 1.5, 5 * m, 6 * m, fill=INK + (250,)); E(ex + 1.9 * m, ey - 0.8 * m, 1.4 * m * m, 1.4 * m * m, fill=(214, 226, 214, 235))
        else:
            q = 7.2 if mina == "panika" else 8.4 if B.KRES else 6.6
            E(ex, ey + 1.5, q, q + 1, fill=INK + (250,)); E(ex + 2.6, ey - 1.6, *(2.8, 2.8) if B.KRES else (1.9, 1.9), fill=(214, 226, 214, 235))
    # okulary owalne: ciemnobrązowa, grubsza oprawka z szerokim mostkiem i zawiasami
    OX, OY, RX, RY = 34.5, -6, 26, 18
    szk = Image.new("RGBA", im.size, (226, 240, 246, 0)); ds = ImageDraw.Draw(szk); cie = Image.new("RGBA", im.size, (40, 20, 14, 0)); dc = ImageDraw.Draw(cie)
    for zn in (-1, 1):
        bx = lambda dx, dy: [px(GX + OX * zn - RX + dx), px(GY + OY - RY + dy), px(GX + OX * zn + RX + dx), px(GY + OY + RY + dy)]
        ds.ellipse(bx(0, 0), fill=(226, 240, 246, 28)); dc.ellipse(bx(1, 3.6), outline=(40, 20, 14, 110), width=px(3.6))
        ds.line([(px(GX + OX * zn - 16), px(GY + OY + 5)), (px(GX + OX * zn - 7), px(GY + OY - 12))], fill=(255, 255, 255, 64), width=px(3.6))
    im.alpha_composite(szk)
    cie = cie.filter(ImageFilter.GaussianBlur(4)); cie.putalpha(ImageChops.multiply(cie.getchannel("A"), im.getchannel("A"))); im.alpha_composite(cie)
    d = ImageDraw.Draw(im)
    for zn in (-1, 1):
        E(OX * zn, OY, RX, RY, outline=OPR + (255,), width=px(3.9))
        d.arc([px(GX + OX * zn - RX + 1), px(GY + OY - RY + 1), px(GX + OX * zn + RX - 1), px(GY + OY + RY - 1)], 200, 300, fill=(128, 74, 56, 230), width=px(1.1))
        F([(zn * 57, -12.5), (zn * 66, -14), (zn * 67, -7), (zn * 58, -4)], OPR + (255,)); F([(zn * 60.5, -11), (zn * 63.5, -11.4), (zn * 63.5, -8.6), (zn * 60.5, -8.2)], (196, 168, 120, 255))
    F(krzywa([(-10.5, -13), (-5, -11.6), (0, -11.4), (5, -11.6), (10.5, -13), (10, -5), (5, -7), (0, -7.4), (-5, -7), (-10, -5)], 6), OPR + (255,))
    # usta: lekki uśmieszek
    if mina == "neutral":
        F(krzywa([(-20, 44), (-9, 43.6), (-3, 43), (0, 43.8), (3, 43), (9, 43.6), (20, 44), (10, 47), (0, 47.6), (-10, 47)], 5), (198, 128, 114, 230))
        F(krzywa([(-14, 47), (0, 47.8), (14, 47), (8, 53), (0, 54.4), (-8, 53)], 6), (212, 140, 126, 230))
        L([(-22, 43), (-17, 45.4), (-8, 47), (0, 47.5), (8, 47), (17, 45.4), (22, 43)], 2.5)
    elif mina == "radosc":
        pt = [(px(GX + x), px(GY + y)) for x, y in krzywa([(-23, 41.5), (-12, 44), (0, 44.6), (12, 44), (23, 41.5), (15, 56 + 3 * B.KRES), (0, 62 + 5 * B.KRES), (-15, 56 + 3 * B.KRES)], 8)]
        d.polygon(pt, fill=(94, 34, 34, 255)); F([(-19, 43.8), (-10, 46), (0, 46.6), (10, 46), (19, 43.8), (14, 49.5), (0, 52), (-14, 49.5)], (246, 240, 224, 255))
        d.line(pt + pt[:2], fill=INK + (255,), width=px(2.6), joint="curve")
    elif mina == "zdziwienie":
        E(0, 52, *(10, 12.5) if B.KRES else (8, 10), fill=(94, 34, 34, 255), outline=INK + (255,), width=px(2.7))
    else:
        L([(-18, 50), (-12, 45.5), (-6, 50), (0, 45.5), (6, 50), (12, 45.5), (18, 50)], 2.9)
        x, y = 68, -46
        F([(x, y - 15), (x - 8, y + 2), (x + 8, y + 2)], (140, 196, 232, 255)); E(x, y + 4, 8.2, 8.2, fill=(140, 196, 232, 255)); E(x - 3, y + 5, 1.8, 2.6, fill=(240, 250, 255, 220))
    return im


# ---------- ręka z łokciem ----------
LU, LF = 118.0, 140.0  # ramię: bark–łokieć, przedramię: łokieć–środek dłoni


def _rekaw(im, w, h, pts, seed, szwy=()):
    kl = Z.rough_mask(P(krzywa(pts, 8)), px(w), px(h), 3.0, seed)
    t = Z.paper(kl, sh(BLUZA, 0.97), "gnieciony", seed, edge=5, contrast=0.8, shade=0.10)
    _szwy(t, szwy, kl, 1.3, 0.28)
    return klej(im, t)


@lru_cache(None)
def ramie(seed=5):
    """Ramię w rękawie: zawias w barku (60, 40), łokieć (60, 40 + LU)."""
    w, h = 120, 220
    im = Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))
    return _rekaw(im, w, h, [(28, 34), (60, 6), (92, 34), (93, 110), (90, 164), (60, 192), (30, 164), (27, 110)], seed + 9,
                  [((36 + j * 3, 120 + j * 9), (54 + j * 3, 130 + j * 8)) for j in range(4)])


@lru_cache(None)
def przedramie(dlon="piesc", seed=5):
    """Przedramię w rękawie ze ściągaczem: łokieć (60, 40), środek dłoni (60, 40 + LF)."""
    w, h = 120, 240
    im = Image.new("RGBA", (px(w), px(h)), (0, 0, 0, 0))
    if dlon == "otwarta":
        for q, k in ((krzywa([(44, 176), (30, 166), (20, 178), (30, 190), (44, 194)], 6), 0.95), (krzywa([(42, 160), (78, 160), (82, 186), (76, 204), (44, 204), (38, 186)], 8), 1.0)):
            im = klej(im, kawalek(w, h, q, sh(SKORA, k), seed + 1, "gladki", edge=3))
        for j, (a, b) in enumerate(((44, 220), (55, 226), (66, 226), (77, 219))):
            im = klej(im, kawalek(w, h, krzywa([(a - 5.5, 196), (a + 5.5, 196), (a + 6, b - 5), (a, b), (a - 6, b - 5)], 6), SKORA, seed + 30 + j, "gladki", edge=2), 0.3)
    else:
        im = klej(im, kawalek(w, h, krzywa([(42, 160), (78, 160), (85, 178), (80, 200), (60, 206), (40, 200), (35, 178)], 8), SKORA, seed + 2, "gladki", edge=3, contrast=0.6))
        kreski(im, [((46, 186), (45, 202)), ((55, 188), (55, 205)), ((65, 188), (66, 205)), ((74, 186), (76, 201))], INK, 0.6, 1.4)
        im = klej(im, kawalek(w, h, krzywa([(36, 170), (62, 172), (70, 180), (62, 188), (38, 186)], 7), sh(SKORA, 1.03), seed + 3, "gladki", edge=2), 0.4)
    im = _rekaw(im, w, h, [(32, 44), (60, 12), (88, 44), (88, 96), (82, 152), (38, 152), (32, 96)], seed + 11, [((84 - j * 2, 66 + j * 13), (68, 74 + j * 12)) for j in range(4)])
    mk = [(36, 140), (84, 140), (81, 165), (39, 165)]
    kl = Z.rough_mask(P(mk), px(w), px(h), 3.0, seed + 4)
    t = Z.paper(kl, sh(BLUZA, 0.84), "gnieciony", seed + 4, edge=3, contrast=0.6)
    _szwy(t, [((39 + j * 5.4, 144), (40 + j * 5.1, 162)) for j in range(9)], kl, 1.2, 0.35)
    return klej(im, t)


def cala(mina="neutral", kat=10, kadr=None):
    mx, my = 90, 20
    roz = (px(W + 2 * mx), px(H + my + 10)); c = lambda x, y: (px(x + mx), px(y + my))
    im = _na(tulow(), roz, c(0, 0))
    im = klej(im, obroc(reka(5), (px(60), px(34)), -kat, roz, c(140, 352)))
    im = klej(im, obroc(reka(25).transpose(Image.FLIP_LEFT_RIGHT), (px(60), px(34)), kat, roz, c(300, 352)))
    im = klej(im, _na(kaptur(), roz, c(0, 0)), 0.6)  # kaptur leży na ramionach
    im = klej(im, _na(glowa(mina), roz, c(220 - GX, 211 - GY)), 0.6)
    return kontur(im.crop(kadr) if kadr else im)


B.cala = cala
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as ex:
        for m, im in ex.map(B._zadanie, sys.argv[1:] or ("cala",) + MINY):
            im.save(Path(__file__).parent / f"b_lalka_{m}.png")
