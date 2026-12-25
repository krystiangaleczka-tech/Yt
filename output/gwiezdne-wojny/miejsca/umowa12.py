"""Szklany stół nad miastem (`umowa12`): szklana ściana, za nią miasto, lustrzany kamień, stół ze szkła.

Warianty: A — stół w poprzek, dzień (`d_sterowanie`); B — stół w głąb, październik 2012, złota godzina (`d_sprzedaz`, `d_prawa`,
`d_ochrona`); C — sam blat o zmierzchu (`d_siodemka`); D — druga ściana gabinetu, chłodny ranek (`d_konspekty`);
E — detal brzegu stołu w nocy (`d_obietnica`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, POD_Y, STOPY, TLO, Image, ImageDraw, math, np
from ranczo import _kolo12
from wspolne import J

BIODRO = J.BIODRO

STAL, CHROM, UMOWA, ZLOTO12 = (58, 95, 138), (185, 195, 204), (244, 242, 234), (231, 183, 101)
#          góra nieba        dół nieba          dalekie domy       bliskie domy       okna
MIASTO12 = {"dzien": ((120, 164, 206), (206, 224, 234), (132, 156, 184), (92, 118, 152), (176, 200, 218)),
            "zloto": ((236, 190, 128), (250, 222, 164), (176, 140, 120), (112, 92, 104), (255, 226, 150)),
            "zmierzch": ((48, 58, 104), (188, 122, 124), (62, 64, 104), (38, 42, 74), (255, 214, 126)),
            "ranek": ((176, 196, 214), (222, 230, 234), (150, 166, 184), (112, 130, 152), (206, 218, 226)),
            "noc": ((22, 26, 52), (52, 54, 92), (34, 38, 68), (22, 26, 48), (255, 210, 120))}
MUL = (-190, 145, 500, 870, 1210, 1560)  # słupki szklanej ściany
P_RAM = 0.68


@KL.klocek
def _miasto12(pora="zloto", w=2300, h=1000, seed=3201):
    """Miasto z góry: niebo, chmury, dwa rzędy wieżowców z oknami."""
    g, d_, k1, k2, ok = MIASTO12[pora]
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), g, dict(TLO, contrast=0.5))] + [(KL.R(0, 300 + 60 * i, w, h), KL.mix(g, d_, (i + 1) / 5), dict(TLO, contrast=0.4)) for i in range(5)]
    if pora == "zloto":
        par += [(KL.E(980, 560, 92, 92), (255, 240, 200), GL)]
    for cx, cy, q in ((560, 380, 1.2), (1120, 420, 1.0), (1500, 360, 1.3), (1900, 450, 1.0), (260, 470, 1.0)):
        k = KL.mix(d_, (255, 255, 255), 0.75 if pora in ("dzien", "ranek") else 0.18)
        par.append((KL.M(KL.E(cx, cy, 130 * q, 26 * q), KL.E(cx - 50 * q, cy - 22 * q, 60 * q, 34 * q), KL.E(cx + 44 * q, cy - 26 * q, 72 * q, 40 * q)), k, GL2))
    okna = []
    for plan, (k, y0, y1, bw0, bw1) in enumerate(((k1, 470, 690, 60, 120), (k2, 600, 800, 80, 150))):
        x = -20
        while x < w:
            b, y = int(r.uniform(bw0, bw1)), int(r.uniform(y0, y1))
            kk = KL.sh(k, float(r.uniform(0.9, 1.1)))
            par.append((KL.R(x, y, x + b, h), kk, GL2))
            if r.random() < 0.35:
                par.append((KL.R(x + b * 0.4, y - r.uniform(24, 70), x + b * 0.4 + 5, y + 4), kk, GL))
            for wy in range(y + 16, h - 6, 24):
                for wx in range(x + 12, x + b - 14, 20):
                    if r.random() < (0.75 if pora in ("dzien", "ranek") else 0.5):
                        okna.append((wx, wy, plan))
            x += b + int(r.uniform(-6, 14))
    im = KL.sklej(w, h, par, seed)
    # okna tylko na wierzchnich ścianach: dalekie domy rysują swoje wyżej niż dach bliskich
    return KL.warstwa(im, lambda d: [d.rectangle([x, y, x + 9, y + 12], fill=KL.sh(ok, 0.86 if p_ == 0 else 1.0) + (200 if p_ else 150,)) for x, y, p_ in okna if p_ or y < 590])


@KL.klocek
def _rama12(w=2300, h=1000, seed=3203, otwarte=False):
    """Szklana ściana: chromowe słupki i poprzeczki, na szybach skośne odbłyski; środek przezroczysty."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(len(MUL) - 1):
        x0, x1 = MUL[i] + 510, MUL[i + 1] + 510
        if otwarte and i == 3:
            continue
        wa = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        dd = ImageDraw.Draw(wa)
        dd.rectangle([x0, 0, x1, h], fill=(196, 220, 236, 26))
        for a, b in ((0.18, 0.34), (0.42, 0.48)):
            dd.polygon([(x0 + (x1 - x0) * a + 150, 0), (x0 + (x1 - x0) * b + 150, 0), (x0 + (x1 - x0) * b - 60, h), (x0 + (x1 - x0) * a - 60, h)], fill=(255, 255, 255, 26))
        ma = Image.new("L", (w, h), 0)
        ImageDraw.Draw(ma).rectangle([x0, 0, x1, h], fill=255)
        im.paste(Image.alpha_composite(im, wa), (0, 0), ma)
    slup = KL.sklej(30, h, [(KL.R(3, 0, 27, h), CHROM, dict(kind="gladki", edge=2, shade=0.2)), (KL.R(9, 0, 14, h), KL.sh(CHROM, 1.25), GL)], seed)
    for x in MUL:
        KL._przyklej(im, slup, x + 510 - 15, 0)
    pop = KL.sklej(w, 22, [(KL.R(0, 2, w, 20), CHROM, dict(kind="gladki", edge=2))], seed + 1)
    KL._przyklej(im, pop, 0, 226)
    return im


def _posadzka(pora):
    return KL.podloga(2300, 200, "kamien", {"dzien": (92, 112, 136), "zloto": (128, 108, 96), "zmierzch": (54, 58, 86), "ranek": (118, 130, 142), "noc": (34, 38, 60)}[pora])


def scena_u(st, t, pora, otwarte=False, podl=True):
    u = uk(st, t)
    tlo(st, _miasto12(pora), p=0.50)
    with u.obiekt("szklana ściana", "dekoracja", rzad="przy_scianie", p=P_RAM):
        st.put(KL.spr(f"szklana ściana {otwarte}", _rama12(otwarte=otwarte), rim=0, crop=False, pad=0), -510, -300, P_RAM, w=2300, anchor=(0.0, 0.0), shadow=None, blur=0)
    if podl:
        podloga(st, _posadzka(pora), y=POD_Y - 6)
        with u.obiekt("listwa przy szybie", "dekoracja", rzad="przy_scianie", p=P_RAM + 0.002):
            st.put(KL.spr("listwa przy szybie", KL.sklej(2300, 26, [(KL.R(0, 2, 2300, 24), KL.sh(CHROM, 0.86), dict(kind="gladki", edge=2))], 3205), rim=0, crop=False, pad=0), CX, POD_Y - 22, P_RAM + 0.002, w=2300, anchor=(0.5, 0.0), shadow=(0, 6, 8, 0.35), blur=0)


@KL.klocek
def _stol12(w0=560, w1=640, gl=44, nogi=210, seed=3207):
    """Szklany stół: blat w skrócie (w0 — tylna krawędź, w1 — przednia), gruba jasna krawędź, chromowe nogi."""
    w, h = w1 + 12, gl + 18 + nogi
    c = w / 2
    im = KL.sklej(w, h, [(KL.L([(c - w1 * 0.40, gl + 10), (c - w1 * 0.36, h - 4)], 13), CHROM, dict(kind="gladki", edge=2)), (KL.L([(c + w1 * 0.40, gl + 10), (c + w1 * 0.36, h - 4)], 13), CHROM, dict(kind="gladki", edge=2)),
                         (KL.L([(c - w0 * 0.40, gl + 8), (c - w0 * 0.37, h - 40)], 8), KL.sh(CHROM, 0.8), GL2), (KL.L([(c + w0 * 0.40, gl + 8), (c + w0 * 0.37, h - 40)], 8), KL.sh(CHROM, 0.8), GL2)], seed)
    sz = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(sz)
    d.polygon([(c - w0 / 2, 3), (c + w0 / 2, 3), (c + w1 / 2, gl), (c - w1 / 2, gl)], fill=(170, 204, 224, 176), outline=(238, 248, 252, 255), width=3)
    for a, b in ((0.10, 0.20), (0.26, 0.29), (0.62, 0.78)):
        d.polygon([(c - w0 / 2 + w0 * a, 5), (c - w0 / 2 + w0 * b, 5), (c - w1 / 2 + w1 * (b - 0.05), gl - 2), (c - w1 / 2 + w1 * (a - 0.05), gl - 2)], fill=(222, 238, 246, 190))
    d.rectangle([c - w1 / 2, gl, c + w1 / 2, gl + 14], fill=(86, 146, 164, 235), outline=(226, 244, 248, 255), width=2)
    im.alpha_composite(sz)
    return im


@KL.klocek
def _ksiega12(w=300, h=104, seed=3209):
    """Okładka LUCASFILM gruba od naklejek: grzbiet do widza, wierzch w skrócie, spomiędzy kart wystają naklejki z numerami."""
    par = [(KL.R(6 + 47 * i, 34 - (i % 2) * 5, 44 + 47 * i, 60), [(244, 238, 222), (240, 206, 120), (220, 232, 236), (244, 238, 222), (236, 190, 168), (240, 206, 120)][i], GL2) for i in range(6)]
    par += [(KL.P([(30, 6), (w - 30, 6), (w - 4, 46), (4, 46)]), CZERWIEN, dict(kind="gladki", edge=3, contrast=0.9)), (KL.R(4, 44, w - 4, h - 4), KL.sh(CZERWIEN, 0.86), dict(kind="gladki", edge=3))]
    im = KL.sklej(w, h, par, seed)
    d = ImageDraw.Draw(im)
    for n, x, y, ro in (("IV", 76, 26, -4), ("V", 122, 24, 5), ("VI", 166, 27, -3), ("I", 206, 24, 4), ("II", 240, 27, -6)):
        na = Image.new("RGBA", (46, 28), (0, 0, 0, 0))
        dn = ImageDraw.Draw(na)
        dn.rectangle([2, 2, 43, 25], fill=(250, 246, 234, 255))
        pisz(dn, (23, 14), n, 21, (44, 34, 36))
        na = na.rotate(ro, resample=Image.BICUBIC, expand=True)
        im.alpha_composite(na, (int(x - na.size[0] / 2), int(y - na.size[1] / 2)))
    d.line([(14, 52), (w - 14, 52)], fill=(230, 186, 98, 255), width=3)
    d.line([(14, h - 13), (w - 14, h - 13)], fill=(230, 186, 98, 255), width=3)
    pisz(d, (w / 2, 72), "LUCASFILM", 38, (252, 238, 206))
    return im


@KL.klocek
def _siedzi_nogi(kol=(38, 52, 88), but=(40, 32, 30), w=150, h=54, seed=3211):
    """Nogi kogoś, kto wylądował na podłodze: wyciągnięte przed siebie, zelówki do góry."""
    return KL.sklej(w, h, [(KL.R(4, 22, 122, 46), KL.sh(kol, 0.8), dict(edge=2)), (KL.R(0, 14, 116, 40), kol, dict(edge=2, shade=0.2)), (KL.P([(112, 0), (132, 2), (134, 44), (112, 44)]), but, dict(edge=2)), (KL.P([(120, 10), (140, 12), (142, 50), (120, 50)]), KL.sh(but, 0.85), dict(edge=2))], seed)


# ------------------------------------------------------------------------------------------------ A: przeciąganie okładki
def cz_d_sterowanie():
    se, sti, ste, ta, tw = (sl("d_sterowanie", x) for x in ("sell", "still", "steer", "talks", "twice"))
    return dict(ciagnie=se, odciaga=sti, puszcza=[ste + 0.02, tw + 0.02], wstaje=ste + 0.80, lapie=ta + 0.02)


def s_d_sterowanie(st, w, t, T):
    """Iger ciągnie okładkę, Lucas trzyma przykręcone do niej koło sterowe; okładka puszcza i obaj lądują na podłodze. Dwa razy."""
    cz = cz_d_sterowanie()
    p1, p2 = cz["puszcza"]
    ws, la = cz["wstaje"], cz["lapie"]
    kadr(st, t, T, "PO", na=(640, 442), ruch_="stoi", pf=P_LALKI, seed=65, drift=0.4, mnoznik=A.tor(t, (0, 1.20), (p1, 1.30), (p1 + 0.3, 1.22), (p2, 1.30), (p2 + 0.3, 1.24), (T, 1.24)), wejscie=(0, 20, 0.3), wstrzas=[(p1 + 0.24, 9), (p2 + 0.24, 11)])
    u = uk(st, t)
    scena_u(st, t, "dzien")
    TY = 516  # przednia krawędź blatu
    klad(st, "szklany stół", _stol12(), CX, 716, P_BLAT, w=652, rodzaj="mebel", rzad="przod", cien=(0, 8, 14, 0.3))
    BL = 716 - (_stol12().size[1]) + 22  # środek blatu w skrócie
    # przeciąganie: przesunięcie okładki
    def prze(t):
        if t < p1:
            v = A.tor(t, (0, 6), (0.45, -10), (cz["ciagnie"] + 0.15, -44), (cz["ciagnie"] + 0.75, -30), (cz["odciaga"] - 0.1, 34), (p1, 2))
            return v + 2.4 * math.sin(t * 34)
        if t < la:
            return 12 * math.exp(-5 * (t - p1)) * math.sin((t - p1) * 30)
        if t < p2:
            return A.tor(t, (la, 0), (la + 0.24, -30), (la + 0.5, 28), (p2, 0)) + 3 * math.sin(t * 40)
        return 12 * math.exp(-5 * (t - p2)) * math.sin((t - p2) * 30)
    dx = prze(t)
    trzyma = t < p1 or la <= t < p2
    BX = CX + dx
    sk = 10 * (A.puls(t, p1, 0.05, 0.02, 0.10) + A.puls(t, p2, 0.05, 0.02, 0.10))
    klad(st, "okładka LUCASFILM", _ksiega12(), BX, BL + 18 - sk, P_BLAT + 0.0010, w=300, rot=0.05 * dx, cien=(6, 9, 9, 0.4))
    kx, ky = BX + 58, BL + 18 - 84 - 46 - sk
    with u.obiekt("słupek koła", "dekoracja", p=P_BLAT + 0.0012):
        st.line([(BX + 58, BL - 56 - sk), (kx, ky)], P_BLAT + 0.0012, 13, (196, 152, 80), alpha=1.0)
    obr = 0.9 * dx + (520 * (1 - math.exp(-2.2 * (t - p1))) if p1 < t < la else 0) + (520 * (1 - math.exp(-2.2 * (t - p2))) if t > p2 else 0)
    klad(st, "koło sterowe", _kolo12(), kx, ky, P_BLAT + 0.0016, w=138, anchor=(0.5, 0.5), rot=obr, cien=(5, 8, 8, 0.4))
    if t < p1 - 0.05 or p1 + 0.5 < t:
        u.napis("okładka LUCASFILM", (0.06, 0.52, 0.94, 0.90), "LUCASFILM")
    # dwie osoby po dwóch stronach stołu
    H = 392

    def osoba(nazwa, key, X0, fl, kol, reka_p, reka_t, mina):
        f1 = A.okno(t, p1, p1 + 0.26)
        f2 = A.okno(t, p2, p2 + 0.26)
        wst = A.gladko(A.okno(t, ws, ws + 0.42))
        dol = f1 ** 1.6 * (1 - wst) if t < p2 else f2 ** 1.6
        odl = -fl * 96 * (A.gladko(f1) * (1 - A.gladko(A.okno(t, ws + 0.1, la - 0.04))) if t < p2 else A.gladko(f2))
        ys = y_siedzi(key, H, 694)
        sie = dol > 0.5
        napr = (1 if trzyma else 0)
        odsk = -7 * A.puls(t, p1 + 0.26, 0.05, 0.0, 0.10) - 7 * A.puls(t, p2 + 0.26, 0.05, 0.0, 0.10)
        ped = A.gladko(A.okno(t, la - 0.30, la)) if ws < t < p2 else (1.0 if t < p1 else 0.0)
        wolne_p = lambda s: (s["bark_przod"][0] + fl * 66, s["bark_przod"][1] + (70 if not sie else 76))  # noqa: E731

        def mieszaj(cel):
            def g(s):
                a = wolne_p(s)
                c = cel(s)
                return a[0] + (c[0] - a[0]) * ped, a[1] + (c[1] - a[1]) * ped
            return g
        x = X0 + odl + 0.55 * dx * napr
        lean = fl * ((-6 - 0.10 * fl * dx) * napr - (9 if sie else 18) * (A.puls(t, p1, 0.10, 0.06, 0.2) + A.puls(t, p2, 0.10, 0.06, 0.2)) - 4 * sie + 10 * math.sin(math.pi * wst) * (t < la))
        L = u.lalka(nazwa, key, x, H, y=STOPY + (ys - STOPY) * dol + odsk * 1.0, siedzi=sie, nogi=None, flip=fl, lean=lean, przod=blisko(mieszaj(reka_p)), tyl=blisko(mieszaj(reka_t), "tyl"), rece=0.0190, mina=mina, wejscie=False, kiwa=4 * math.sin(t * 20) * napr * 0.5 + 5 * math.sin((t - p1) * 5) * (p1 + 0.4 < t < ws))
        if sie:
            bx, by = L["punkt"](152, BIODRO)
            klad(st, f"nogi {nazwa}", _siedzi_nogi(*kol), bx - fl * 26, by + 20, L["p"] + 0.0010, w=150, sx=fl, anchor=(0.0, 1.0), rodzaj="rzecz", z=0.02, cien=(4, 6, 6, 0.35))
        kurz(st, t, p1 + 0.24, x, 706, P_LALKI + 0.012, sila=1.0, ile=7, seed=11 + int(fl), trwa=0.5)
        kurz(st, t, p2 + 0.24, x, 706, P_LALKI + 0.012, sila=1.0, ile=7, seed=13 + int(fl), trwa=0.5)
        return L
    mi = [(0, "zlosc"), (p1 + 0.02, "strach"), (p1 + 0.4, "zdziwienie"), (ws + 0.1, "zlosc"), (p2 + 0.02, "strach"), (p2 + 0.45, "zmeczenie")]
    osoba("Iger", "iger", 398, 1.0, ((38, 52, 88), (40, 32, 30)), lambda s: (BX - 140, BL - 20), lambda s: (BX - 132, BL + 6), mi)
    osoba("Lucas", "lucas12", 908, -1.0, ((74, 92, 122), (70, 56, 48)), lambda s: (kx + 54, ky + 34), lambda s: (kx + 62, ky + 4), mi)
    swiatlo(st, w, t, barwa=(1.0, 1.02, 1.04), dim=1.06)


# ------------------------------------------------------------------------------------------------ B: złota godzina
TX, T0Y, T1Y, TW0, TW1 = 545, 456, 590, 520, 710  # stół w głąb: środek, tylna i przednia krawędź, szerokości
LX_B, H_B = 430, 412
UX, UH = 1000, 470  # wielka umowa
KOLO_B, KLUCZE_B, KSIEGA_B, KARTKA_B, KAP_B = (268, 548), (384, 584), (728, 572), (496, 566), (386, 520)


@KL.klocek
def _umowa_w(w=240, h=UH, seed=3221):
    """Umowa wyższa od człowieka: stos kartek, na froncie pas z kwotą."""
    r = np.random.default_rng(seed)
    par = [(KL.R(4 + r.uniform(0, 5), h - 12 - 11 * i, w - 4 - r.uniform(0, 5), h - 1 - 11 * i), KL.sh(UMOWA, float(r.uniform(0.86, 1.03))), dict(kind="gladki", edge=1, contrast=0.4)) for i in range(int((h - 16) / 11))]
    par += [(KL.P([(6, 14), (w - 8, 6), (w - 6, 20), (6, 26)]), UMOWA, GL2)]
    im = KL.sklej(w, h, par, seed)
    pas = KL.sklej(w - 2, 78, [(KL.R(2, 2, w - 4, 76), (250, 247, 238), dict(kind="gladki", edge=2)), (KL.R(8, 8, w - 10, 12), (58, 95, 138), GL), (KL.R(8, 66, w - 10, 70), (58, 95, 138), GL)], seed + 1)
    d = ImageDraw.Draw(pas)
    KL.napis(d, ((w - 2) / 2, 39), "$4,000,000,000", 26, (34, 60, 96), waga=900)
    im.alpha_composite(pas, (1, 120))
    return im


@KL.klocek
def _wozek12(w=320, h=64, seed=3223):
    """Ręczny wózek widłowy: widły, paleta, kółka."""
    return KL.sklej(w, h, [(KL.R(6, 22, 262, 36), (214, 150, 62), dict(edge=2)), (KL.R(4, 6, 256, 20), (176, 128, 82), dict(edge=2)), (KL.R(20, 18, 50, 40), (150, 106, 68), GL2), (KL.R(200, 18, 230, 40), (150, 106, 68), GL2), (KL.E(34, 50, 12, 12), (48, 46, 52), GL2), (KL.E(272, 46, 16, 16), (48, 46, 52), GL2), (KL.R(256, 6, 290, 38), (214, 150, 62), dict(edge=2))], seed)


@KL.klocek
def _klucze(w=96, h=46, seed=3225):
    """Pęk kluczy leżący na szkle."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([4, 8, 34, 34], outline=(196, 152, 80, 255), width=5)
    for (x0, y0, x1, y1), k in (((28, 18, 88, 10), (206, 162, 84)), ((28, 24, 90, 28), (176, 184, 190)), ((26, 28, 76, 42), (190, 142, 70))):
        d.line([(x0, y0), (x1, y1)], fill=k + (255,), width=6)
        d.ellipse([x0 - 9, y0 - 8, x0 + 9, y0 + 8], outline=k + (255,), width=5)
        d.line([(x1 - 8, y1), (x1 - 7, y1 + 9)], fill=k + (255,), width=5)
        d.line([(x1 - 18, y1), (x1 - 17, y1 + 7)], fill=k + (255,), width=5)
    return im


def stol_b(st, t, dy=0.0):
    im = _stol12(TW0, TW1, T1Y - T0Y, 116)
    klad(st, "szklany stół", im, TX, T0Y - 3 + im.size[1] + dy, P_BLAT, w=im.size[0], rodzaj="mebel", rzad="przod", cien=(0, 8, 14, 0.3))


def umowa_b(st, t, x=UX, iger=True):
    """Stos umowy na wózku; za nim Iger z rączką wózka."""
    u = uk(st, t)
    drz = 1.2 * math.sin(t * 24) if x > UX + 1 else 0.0
    L = None
    if iger:
        L = u.lalka("Iger", "iger", x + 202, 392, y=STOPY, flip=-1.0, hop=A.chod(t, (0, 0), (9, 1600))["hop"] if x > UX + 1 else 0.0, lean=-3 if x > UX + 1 else 0, przod=blisko(lambda s: (x + 152, 520)), tyl=blisko(lambda s: (x + 156, 540), "tyl"), mina="radosc", wejscie=False)
    with u.obiekt("rączka wózka", "dekoracja", p=P_LALKI + 0.0060):
        st.line([(x + 132, 690), (x + 154, 512)], P_LALKI + 0.0060, 9, (214, 150, 62), alpha=1.0)
    klad(st, "wózek widłowy", _wozek12(), x + 26, 712, P_LALKI + 0.0064, w=320, rodzaj="mebel", rzad="lalki", cien=(6, 8, 10, 0.4))
    klad(st, "umowa wyższa od człowieka", _umowa_w(), x, 660 + 0.4 * drz, P_LALKI + 0.0070, w=240, rot=0.35 * drz, cien=(8, 10, 12, 0.42))
    return L


def rzeczy_b(st, t, dy=0.0, kolo=True, klucze=True, ksx=KSIEGA_B[0], ksy=0.0, kap=False):
    if kolo:
        klad(st, "koło sterowe na szkle", _kolo12(), KOLO_B[0], KOLO_B[1] + dy, P_BLAT + 0.0010, w=132, anchor=(0.5, 0.5), sy=0.42, rot=0, cien=(4, 6, 6, 0.35))
    if klucze:
        klad(st, "klucze", _klucze(), KLUCZE_B[0], KLUCZE_B[1] + dy, P_BLAT + 0.0016, w=78, cien=(3, 4, 4, 0.4))
    klad(st, "okładka LUCASFILM", _ksiega12(), ksx, KSIEGA_B[1] + dy + ksy, P_BLAT + 0.0014, w=232, cien=(6, 9, 9, 0.4))
    if kap:
        klad(st, "kapelusz na szkle", kapelusz(True), KAP_B[0], KAP_B[1] + dy, P_BLAT + 0.0012, w=128, cien=(5, 6, 6, 0.4))


def cz_d_sprzedaz():
    so, lu, fo, do = (sl("d_sprzedaz", x) for x in ("sold", "Lucasfilm", "four", "dollars"))
    return dict(rok=0.30, odkreca=so - 0.05, odklada=so + 0.40, klucze=lu + 0.02, okladka=(lu + 0.40, lu + 0.95), wozek=(fo - 0.65, fo + 0.42), staje=fo + 0.42, dol=do)


def s_d_sprzedaz(st, w, t, T):
    """Lucas odkręca koło, kładzie klucze, przesuwa okładkę; z prawej wjeżdża na wózku umowa wyższa od Igera."""
    cz = cz_d_sprzedaz()
    od, ok, kl, (o0, o1), (w0, w1) = cz["odkreca"], cz["odklada"], cz["klucze"], cz["okladka"], cz["wozek"]
    e = A.okno(t, 0.6, w1 + 0.2)
    e = e * e * (3 - 2 * e)
    kadr(st, t, T, "PO", na=(520 + 126 * e, 424 - 58 * e), ruch_="stoi", pf=P_LALKI, seed=68, drift=0.4, mnoznik=1.52 - 0.49 * e, wejscie=(-20, 0, 0.3), wstrzas=[(kl, 3), (w1, 6)])
    u = uk(st, t)
    scena_u(st, t, "zloto")
    stol_b(st, t)
    ksx = 566 + (KSIEGA_B[0] - 566) * A.gladko(A.okno(t, o0, o1))
    zdj = A.gladko(A.okno(t, od, ok))
    rzeczy_b(st, t, kolo=zdj >= 1, klucze=t >= kl, ksx=ksx)
    # koło na okładce: wykręca się w górę po gwincie, potem leży z boku
    kx0, ky0 = ksx - 6, KSIEGA_B[1] - 80 - 52
    obr = 60 * math.sin(t * 7.0) + 230 * t if t < od else 230 * od + 80 * zdj
    wzn = 22 * A.okno(t, 0, od)
    if zdj < 1:
        x = kx0 + (KOLO_B[0] - kx0) * zdj
        y = ky0 - wzn + (KOLO_B[1] - ky0 + wzn) * zdj + 30 * math.sin(math.pi * zdj)
        if t < od + 0.05:
            with u.obiekt("gwint koła", "dekoracja", p=P_BLAT + 0.0016):
                st.line([(kx0, KSIEGA_B[1] - 72), (kx0, ky0 - wzn)], P_BLAT + 0.0016, 11, (196, 152, 80), alpha=1.0)
                for i in range(5):
                    st.line([(kx0 - 6, KSIEGA_B[1] - 78 - 9 * i), (kx0 + 6, KSIEGA_B[1] - 74 - 9 * i)], P_BLAT + 0.00164, 2.4, (120, 88, 44), alpha=1.0)
        klad(st, "koło sterowe", _kolo12(), x, y, P_BLAT + 0.0150, w=132, anchor=(0.5, 0.5), rot=obr, sy=1 - 0.58 * zdj ** 3, cien=(5, 8, 8, 0.4))
    kxy = (kx0 + (KOLO_B[0] - kx0) * zdj, ky0 - wzn + (KOLO_B[1] - ky0 + wzn) * zdj + 30 * math.sin(math.pi * zdj))
    kie = A.gladko(A.okno(t, ok + 0.05, ok + 0.32))      # po klucze do kieszeni
    pol = A.gladko(A.okno(t, kl - 0.30, kl))
    pch = A.gladko(A.okno(t, kl + 0.14, o0)) * (1 - A.gladko(A.okno(t, o1 + 0.05, o1 + 0.4)))

    def przod(s):
        a = math.radians(obr * 1.0) if t < od else 0.0
        k = (kxy[0] + 30 * math.cos(a * 0 + math.sin(t * 7) * 1.2), kxy[1] + 34 + 14 * math.sin(t * 7)) if t < od else (kxy[0] + 40 * (1 - zdj) + 20 * zdj, kxy[1] - 6)
        kiesz = s["punkt"](204, 380)
        k = (k[0] + (kiesz[0] - k[0]) * kie, k[1] + (kiesz[1] - k[1]) * kie)
        kk = (KLUCZE_B[0] - 24, KLUCZE_B[1] - 34)
        k = (k[0] + (kk[0] - k[0]) * pol, k[1] + (kk[1] - k[1]) * pol)
        if t > kl:
            sp = s["punkt"](214, 330)
            q = A.gladko(A.okno(t, kl + 0.02, kl + 0.14))
            p_ = (ksx - 108, KSIEGA_B[1] - 40)
            k = (k[0] + (p_[0] - k[0]) * q, k[1] + (p_[1] - k[1]) * q)
            z = A.gladko(A.okno(t, o1 + 0.02, o1 + 0.4))
            k = (k[0] + (sp[0] - k[0]) * z, k[1] + (sp[1] - k[1]) * z)
        return k
    LX = LX_B + 12 * (1 - A.gladko(A.okno(t, od, ok))) + 96 * pch
    L = u.lalka("Lucas", "lucas12", LX, H_B, y=STOPY - 6, flip=1.0, rzad="za_meblem", lean=4 + 9 * pol * (t < kl + 0.1) + 8 * pch - 4 * zdj * (1 - kie), przod=blisko(przod), tyl=blisko(lambda s: (kxy[0] - 40, kxy[1] + 26 - 6 * math.sin(t * 7)) if t < ok else (s["bark_przod"][0] + 74, T0Y + 40), "tyl"), rece=0.0210, mina=[(0, "neutral"), (od, "radosc"), (ok + 0.2, "neutral"), (cz["staje"] - 0.3, "zdziwienie")], wejscie=False, kiwa=4 * math.sin(t * 7) * (t < od))
    kapelusz_na(st, t, L, stempel_=True)
    if ok + 0.3 < t < kl:
        a = L["przod"]["dlon"]
        klad(st, "klucze", _klucze(), a[0] + 6, a[1] + 30, L["p"] + 0.0230, w=78, rot=8 * math.sin(t * 16), anchor=(0.2, 0.4), cien=(3, 4, 4, 0.4))
    kreski(st, t, od, kx0, ky0, P_LALKI + 0.012, r=92, ile=9, trwa=0.18)
    kreski(st, t, kl, KLUCZE_B[0], KLUCZE_B[1] - 14, P_LALKI + 0.012, r=60, ile=8, trwa=0.16)
    if t > w0 - 0.1:
        q = A.okno(t, w0, w1)
        q = 1 - (1 - q) ** 2.2
        umowa_b(st, t, 1560 + (UX - 1560) * q)
        kurz(st, t, w1, UX - 60, 706, P_LALKI + 0.009, sila=0.8, ile=6, seed=5, trwa=0.5)
        if t > w1 + 0.1:
            u.napis("umowa wyższa od człowieka", (0.02, 0.25, 0.98, 0.42), "$4,000,000,000")
    podpis(st, t, "OCTOBER 2012", 232, 262, t0=cz["rok"], trwanie=3.0)
    swiatlo(st, w, t, barwa=(1.07, 1.0, 0.90), dim=1.06)


def _pekniecia(st, t, t0, dy=0.0, stale=False):
    """Pęknięcie szkła: gwiazda pod kartką i główna rysa, która biegnie do krawędzi stołu."""
    u = uk(st, t)
    cx, cy = KARTKA_B[0] + 30, KARTKA_B[1] - 8
    f0 = 1.0 if stale else A.okno(t, t0, t0 + 0.12)
    if f0 <= 0:
        return
    pf_ = P_BLAT + 0.0006
    linie = []
    for i, (a, d_) in enumerate(((-160, 150), (-125, 130), (-80, 190), (-38, 170), (18, 130), (62, 44), (118, 40), (165, 170))):
        ar = math.radians(a)
        linie.append([(cx, cy), (cx + 0.5 * d_ * math.cos(ar) + 6, cy + 0.20 * d_ * math.sin(ar) - 3), (cx + d_ * math.cos(ar), cy + 0.40 * d_ * math.sin(ar))])
    glowna = [(cx, cy), (566, 578), (606, 570), (650, 586), (700, 578), (748, 589), (796, 580), (842, 589), (872, 582), (880, 592), (884, 606)]
    lewa = [(cx, cy), (470, 574), (432, 566), (404, 552), (352, 560), (318, 580), (262, 574), (222, 592), (218, 606)]
    f1 = 1.0 if stale else A.okno(t, t0 + 0.10, t0 + 0.98) ** 0.8
    f2 = 1.0 if stale else A.okno(t, t0 + 0.34, t0 + 1.02)

    def czesc(pts, f):
        if f <= 0:
            return []
        dl = [0.0]
        for a, b in zip(pts, pts[1:]):
            dl.append(dl[-1] + math.hypot(b[0] - a[0], b[1] - a[1]))
        c, out = f * dl[-1], [pts[0]]
        for i in range(1, len(pts)):
            if dl[i] <= c:
                out.append(pts[i])
            else:
                q = (c - dl[i - 1]) / max(1e-6, dl[i] - dl[i - 1])
                out.append((pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * q, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * q))
                break
        return out
    with u.obiekt("pęknięcie szkła", "dekoracja", p=pf_):
        for pts, f, g in [(l_, f0, 4.4) for l_ in linie] + [(glowna, f1, 7.4), (lewa, f2, 6.0)]:
            c = [(x, y + dy) for x, y in czesc(pts, f)]
            if len(c) > 1:
                st.line([(x + 1.5, y + 2.5) for x, y in c], pf_, g * 1.25, (26, 56, 82), alpha=0.9)
                st.line(c, pf_ + 0.00004, g * 0.72, (250, 254, 255), alpha=1.0)
        for i, (x, y) in enumerate(glowna[2:9:2]):  # odnogi
            if f1 > (0.25 + 0.2 * i):
                st.line([(x, y + dy), (x + 24, y + dy + (16 if i % 2 else -14)), (x + 40, y + dy + (18 if i % 2 else -26))], pf_ + 0.00004, 3.4, (244, 250, 252), alpha=0.95)


def cz_d_prawa():
    se, wo = sl("d_prawa", "sequel"), sl("d_prawa", "worthless")
    return dict(zdejmuje=(0.0, 0.62), trzepie=1.10, wypada=se - 0.02, dotyka=wo, kapelusz=(se + 0.80, se + 1.32), krawedz=wo + 0.98)


def s_d_prawa(st, w, t, T):
    """Lucas zdejmuje kapelusz, z podszewki wypada kartka SEQUEL RIGHTS, opada jak piórko, dotyka szkła i szkło pęka aż po krawędź."""
    cz = cz_d_prawa()
    (z0, z1), tr, wy, do, (k0, k1), kr = cz["zdejmuje"], cz["trzepie"], cz["wypada"], cz["dotyka"], cz["kapelusz"], cz["krawedz"]
    e = A.gladko(A.okno(t, wy, do - 0.2))
    b = 0.6 * A.gladko(A.okno(t, do + 0.10, kr - 0.1))
    kadr(st, t, T, "PO", na=(458 + 42 * e - 38 * b, 408 + 56 * e - 6 * b), ruch_="stoi", pf=P_LALKI, seed=69, drift=0.3, mnoznik=1.54 + 0.26 * e - 0.26 * b, wejscie=(0, 12, 0.3), wstrzas=[(do, 9), (kr, 5)])
    u = uk(st, t)
    scena_u(st, t, "zloto")
    dy = 5 * A.puls(t, do, 0.03, 0.04, 0.14)
    sk = 9 * A.puls(t, do + 0.02, 0.05, 0.0, 0.12)
    stol_b(st, t, dy)
    _pekniecia(st, t, do, dy)
    poloz = A.gladko(A.okno(t, k0, k1))
    rzeczy_b(st, t, dy, ksy=-0.6 * sk, kap=poloz >= 1)
    umowa_b(st, t, iger=False)
    # kapelusz: z głowy w dłoń, denkiem w bok, trzepnięcia, potem na szkło
    zd = A.gladko(A.okno(t, z0, z1))
    trz = 7 * math.sin((t - tr) * 21) * A.okno(t, tr, tr + 0.08) * (1 - A.okno(t, wy + 0.05, wy + 0.2))
    HX, HY = LX_B + 122, 396  # gdzie trzyma kapelusz

    def przod(s):
        hb = (s["bark_przod"][0] + 52, s["bark_przod"][1] - 96)
        c = (HX + 34, HY + 8 + trz)
        a, b_ = A.gladko(A.okno(t, z0, z0 + 0.34)), A.gladko(A.okno(t, z0 + 0.24, z1 + 0.05))  # najpierw w górę i w bok, potem w dół
        x, y = hb[0] + (c[0] + 16 - hb[0]) * a - 16 * b_, hb[1] - 40 * a + (c[1] - hb[1] + 40) * b_
        g = (KAP_B[0] + 62, KAP_B[1] - 8)
        x, y = x + (g[0] - x) * poloz, y + (g[1] - y) * poloz
        o = s["punkt"](214, 326)
        q = A.gladko(A.okno(t, k1 + 0.05, k1 + 0.4))
        return x + (o[0] - x) * q, y + (o[1] - y) * q
    L = u.lalka("Lucas", "lucas12", LX_B, H_B, y=STOPY - 6 + dy, flip=1.0, rzad="za_meblem", lean=1.5 * zd + 1.5 * A.gladko(A.okno(t, wy, wy + 0.4)) * (1 - A.okno(t, do, do + 0.1)) - 6 * A.puls(t, do, 0.06, 0.2, 0.4), przod=blisko(przod), tyl=blisko(lambda s: (s["bark_przod"][0] + 70, T0Y + 40), "tyl"), rece=0.0210, mina=[(0, "neutral"), (wy + 0.1, "zdziwienie"), (do - 0.5, "neutral"), (do + 0.03, "strach"), (kr + 0.1, "zdziwienie")], wejscie=False, kiwa=7 * A.gladko(A.okno(t, wy + 0.2, do)) * (1 - A.okno(t, do + 0.3, do + 0.8)))
    if poloz < 1:
        a = L["przod"]["dlon"]
        if zd < 0.98:
            gx, gy = L["punkt_g"](152, 92)
            q = A.gladko(A.okno(t, z0, z0 + 0.20))
            kx, ky, ro, pk = gx + (a[0] - 34 - gx) * q, gy + (a[1] + 2 - gy) * q, 14 * q, L["p"] + 0.0040
        else:
            ro = 14 - 14 * poloz + 0.6 * trz
            kx, ky, pk = a[0] - 34 - 28 * poloz, a[1] + 2 + 6 * poloz, L["p"] + 0.0190
        klad(st, "kapelusz w dłoni", kapelusz(True), kx, ky, pk, w=128 if zd > 0.5 else 146, rot=ro, anchor=(0.5, 0.62), cien=(5, 7, 7, 0.4))
    # kartka SEQUEL RIGHTS opada jak piórko, aż dotknie szkła
    if t >= wy:
        f = A.okno(t, wy, do)
        bu = math.sin(f * 2 * math.pi * 1.75) * (1 - f) ** 0.7
        x0, y0 = HX + 4, HY + 26
        x = x0 + (KARTKA_B[0] + 30 - x0) * A.gladko(f) + 62 * bu
        y = y0 + (KARTKA_B[1] - y0) * (f ** 1.15) - 16 * abs(math.cos(f * 2 * math.pi * 1.75)) * (1 - f)
        klad(st, "kartka SEQUEL RIGHTS", kartka_praw(), x, y + (dy - 0.5 * sk if f >= 1 else 0), P_BLAT + 0.0180 if f < 1 else P_BLAT + 0.0020, w=150, anchor=(0.5, 0.5) if f < 1 else (0.5, 0.62), rot=-17 * math.cos(f * 2 * math.pi * 1.75) * (1 - f) ** 0.8 * A.okno(f, 0, 0.08) - 3, sy=0.92 - 0.20 * f, cien=(4 + 6 * (1 - f), 6 + 40 * (1 - f), 6 + 8 * (1 - f), 0.36))
        if wy + 0.5 < t:
            u.napis("kartka SEQUEL RIGHTS", (0.08, 0.10, 0.92, 0.92), "SEQUEL · RIGHTS")
    for i in range(7):  # okruchy szkła przy krawędzi
        v = t - kr - 0.03 * i
        if 0 < v < 0.42:
            klad(st, f"okruch {i}", _okruch(i % 3), 880 - 5 * i + (i - 3) * 60 * v, 602 + 40 * v + 900 * v * v, P_LALKI + 0.012, w=16, anchor=(0.5, 0.5), rot=600 * v + 50 * i, cien=None)
    kreski(st, t, kr, 884, 600, P_LALKI + 0.012, r=70, ile=8, trwa=0.18)
    kreski(st, t, do, KARTKA_B[0] + 30, KARTKA_B[1] - 8, P_LALKI + 0.012, r=130, ile=12, trwa=0.2)
    swiatlo(st, w, t, barwa=(1.07, 1.0, 0.90), dim=1.06)


@KL.klocek
def _okruch(i=0, seed=3229):
    return KL.sklej(22, 20, [(KL.P([[(2, 4), (20, 8), (9, 18)], [(3, 14), (12, 2), (19, 16)], [(2, 9), (20, 3), (15, 18)]][i]), (206, 234, 244), GL2)], seed + i)


@KL.klocek
def _skrzydlo_okna(w=360, h=560, seed=3231):
    """Uchylone skrzydło okna: chromowa rama i szyba."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle([8, 8, w - 8, h - 8], fill=(204, 226, 240, 70))
    d.polygon([(90, 8), (150, 8), (60, h - 8), (8, h - 8), (8, 300)], fill=(255, 255, 255, 46))
    ra = KL.sklej(w, h, [(KL.R(2, 2, 18, h - 2), CHROM, GL2), (KL.R(w - 18, 2, w - 2, h - 2), CHROM, GL2), (KL.R(2, 2, w - 2, 18), CHROM, GL2), (KL.R(2, h - 18, w - 2, h - 2), CHROM, GL2)], seed)
    im.alpha_composite(ra)
    return im


def cz_d_ochrona():
    return dict(okno=(0.0, 0.55), olbrzym=sl("d_ochrona", "giant"), nakrywa=sl("d_ochrona", "protect") + 0.05)


def s_d_ochrona(st, w, t, T):
    """Za szklaną ścianą pochyla się olbrzym w garniturze; okno się uchyla, a on nakrywa okładkę małym parasolem."""
    cz = cz_d_ochrona()
    (o0, o1), ol, na = cz["okno"], cz["olbrzym"], cz["nakrywa"]
    kadr(st, t, T, "PO", na=(646, 294), ruch_="stoi", pf=P_LALKI, seed=70, drift=0.3, mnoznik=A.tor(t, (0, 1.13), (0.6, 1.08), (T, 1.11)), wejscie=(0, -16, 0.3))
    u = uk(st, t)
    tlo(st, _miasto12("zloto"), p=0.50)
    # olbrzym za szybą pochyla się znad umowy; ramię sięga przez uchylone okno
    sch = A.gladko(A.okno(t, -0.45, 0.50))
    dal = A.gladko(A.okno(t, 0.42, na))
    PX, PY = KSIEGA_B[0] + 34, KSIEGA_B[1] - 44  # rączka parasola nad okładką
    rx, ry = PX - 30 * (1 - dal), PY - 222 * (1 - dal) - 18 * math.sin(math.pi * dal)

    def reka(s):
        a = (s["bark_przod"][0] - 40, s["bark_przod"][1] + 330)
        q = A.gladko(A.okno(t, -0.42, 0.02))
        return a[0] + (rx + 6 - a[0]) * q, a[1] + (ry - 66 - a[1]) * q
    G = u.lalka("olbrzym", "olbrzym", 1188, 1000, y=870 - 60 * (1 - sch), flip=-1.0, rzad="sciana", glebia=0.12, lean=-5 - 3 * sch, kiwa=10 * sch, przod=blisko(reka), tyl=12, rece=0.3115 - 0.12 + 0.0, mina=[(0, "neutral"), (ol, "radosc")], wejscie=False)
    with u.obiekt("szklana ściana", "dekoracja", rzad="przy_scianie", p=P_RAM):
        st.put(KL.spr("szklana ściana otwarta", _rama12(otwarte=True), rim=0, crop=False, pad=0), -510, -300, P_RAM, w=2300, anchor=(0.0, 0.0), shadow=None, blur=0)
    uch = A.gladko(A.okno(t, o0 - 0.1, o1))
    klad(st, "uchylone okno", _skrzydlo_okna(), MUL[3] + 12, -66, G["p"] - 0.004, w=326, anchor=(0.0, 0.0), sx=1 - 0.80 * uch, sy=1 + 0.05 * uch, rodzaj="dekoracja", cien=(6, 8, 10, 0.3))
    podloga(st, _posadzka("zloto"), y=POD_Y - 6)
    stol_b(st, t)
    _pekniecia(st, t, 0, stale=True)
    rzeczy_b(st, t, kap=True)
    klad(st, "kartka SEQUEL RIGHTS", kartka_praw(), KARTKA_B[0] + 30, KARTKA_B[1], P_BLAT + 0.0020, w=150, anchor=(0.5, 0.62), rot=-3, sy=0.72, cien=(4, 6, 6, 0.36))
    umowa_b(st, t, iger=False)  # Iger stał ucięty w rogu kadru (recenzja 25.12.2026)
    L = u.lalka("Lucas", "lucas12", LX_B - 40, H_B, y=STOPY - 6, flip=1.0, rzad="za_meblem", lean=-5 * A.gladko(A.okno(t, 0.1, 0.5)), przod=blisko(lambda s: (s["bark_przod"][0] - 4, T0Y + 60)), tyl=blisko(lambda s: (s["bark_przod"][0] + 74, T0Y + 40), "tyl"), rece=0.0210, mina=[(0, "zdziwienie"), (na, "radosc")], wejscie=False, kiwa=-13 * A.gladko(A.okno(t, 0.1, 0.5)) + 16 * A.gladko(A.okno(t, na - 0.4, na)))
    # parasol
    osi = A.puls(t, na, 0.05, 0.02, 0.14)
    klad(st, "mały parasol", parasol(300), rx, ry + 16 + 5 * osi, P_BLAT + 0.0170, w=196, anchor=(0.5, 1.0), rot=16 * (1 - dal), sy=1 - 0.05 * osi, cien=(6, 12, 12, 0.35))
    swiatlo(st, w, t, barwa=(1.07, 1.0, 0.90), dim=1.06)


# ------------------------------------------------------------------------------------------------ C: sam blat, zmierzch
@KL.klocek
def _blat_c(w=1500, h=330, seed=3241):
    """Blat z bliska: szkło z odbiciem zapalonych okien, gruba krawędź."""
    im = KL.sklej(w, h, [(KL.P([(150, 4), (w - 150, 4), (w - 4, 296), (4, 296)]), (66, 82, 122), dict(TLO, edge=2, contrast=0.6))], seed)
    r = np.random.default_rng(seed)
    a = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(a)
    for _ in range(120):  # odbicia okien, rozciągnięte w dół
        x, y = r.uniform(180, w - 180), r.uniform(10, 150)
        c = (x - w / 2) * (1 + y / 900) + w / 2
        d.rectangle([c, y, c + r.uniform(5, 10), y + r.uniform(20, 56)], fill=(255, 208, 120, int(r.uniform(36, 90))))
    d.polygon([(420, 6), (560, 6), (430, 294), (240, 294)], fill=(206, 224, 246, 46))
    d.polygon([(980, 6), (1030, 6), (1000, 294), (930, 294)], fill=(206, 224, 246, 36))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).polygon([(150, 4), (w - 150, 4), (w - 4, 296), (4, 296)], fill=255)
    im.paste(Image.alpha_composite(im, a), (0, 0), m)
    return KL.warstwa(im, lambda q: (q.rectangle([3, 296, w - 3, h - 4], fill=(104, 164, 184, 255), outline=(226, 244, 248, 255), width=3), q.line([(8, 304), (w - 8, 304)], fill=(236, 250, 252, 255), width=3)))


@KL.klocek
def _umowa_lezy(w=420, h=230, seed=3243):
    """Umowa w skrócie: linijki, na dole miejsce na podpis."""
    im = KL.sklej(w, h, [(KL.P([(46, 4), (w - 22, 4), (w - 4, h - 4), (6, h - 4)]), UMOWA, dict(kind="gladki", edge=2, contrast=0.4))], seed)

    def rys(d):
        for i in range(7):
            y = 24 + 17 * i
            x0 = 58 - 40 * y / h
            d.line([(x0, y), (w - 44 - (90 if i == 6 else 12 * (i % 3)), y)], fill=(150, 152, 166, 255), width=4)
        d.line([(66, h - 26), (w - 46, h - 26)], fill=(70, 74, 96, 255), width=3)
        d.line([(48, h - 48), (60, h - 32)], fill=(70, 74, 96, 255), width=4)
        d.line([(60, h - 48), (48, h - 32)], fill=(70, 74, 96, 255), width=4)
    return KL.warstwa(im, rys)


def _zawijas(w, h):
    """Podpis: dwie pętle i fala (zawijas wymyślony, nie wzorowany na niczyim podpisie)."""
    pt = []
    for i in range(90):
        q = i / 89
        x = 8 + (w - 20) * q
        y = h * 0.55 + (h * 0.40 * math.cos(q * 26) * (1 - q) ** 1.3 + h * 0.10 * math.sin(q * 40))
        pt.append((x + 9 * math.sin(q * 26) * (1 - q), y))
    return pt


@KL.klocek
def _podpis_c(rozlany=0, w=250, h=64, blady=False):
    """Mokry podpis; rozlany 0..4 — jak bardzo atrament się rozlał."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pt = _zawijas(w, h)
    if blady:
        d.line(pt, fill=(38, 66, 172, 255), width=6, joint="curve")
        a = np.asarray(im).copy()
        r = np.random.default_rng(5)
        a[..., 3] = (a[..., 3] * (r.random(a.shape[:2]) > 0.08)).astype(np.uint8)
        return Image.fromarray(a, "RGBA")
    d.line(pt, fill=(32, 52, 140, 255), width=5 + 2 * rozlany, joint="curve")
    for i, (q, s_) in enumerate(((0.10, 1.0), (0.34, 0.8), (0.62, 0.7), (0.97, 1.2))):
        x, y = pt[int(q * 89)]
        rr = (3 + 2.6 * rozlany) * s_
        d.ellipse([x - rr, y - rr * 0.6, x + rr, y + rr * 0.6], fill=(32, 52, 140, 255))
    d.line([(x - 1, y - 2) for x, y in pt[4:60]], fill=(150, 176, 240, 220), width=2, joint="curve")
    return im


@KL.klocek
def _epizod(w=330, h=230, seed=3245, spod=False):
    """Okładka leżąca w skrócie: EPISODE i miejsce na naklejkę. spod — jej jasne podbicie."""
    k = CZERWIEN if not spod else (236, 226, 202)
    im = KL.sklej(w, h, [(KL.P([(10, 4), (w - 38, 4), (w - 4, h - 4), (4, h - 4)]), k, dict(kind="gladki", edge=3, contrast=0.9))] + ([] if spod else [(KL.P([(10, 4), (34, 4), (32, h - 4), (4, h - 4)]), KL.sh(k, 0.8), GL2)]), seed)
    if spod:
        return im
    tx = Image.new("RGBA", (300, 90), (0, 0, 0, 0))
    pisz(ImageDraw.Draw(tx), (150, 46), "EPISODE", 62, (252, 238, 206))
    tx = tx.resize((250, 52), Image.LANCZOS)
    im.alpha_composite(tx, (int(w / 2 - 122), 36))
    return KL.warstwa(im, lambda d: d.line([(48, 18), (w - 52, 18), (w - 26, h - 18), (44, h - 18), (48, 18)], fill=(230, 186, 98, 255), width=3))


@KL.klocek
def _szuflada_c(w=560, h=150, seed=3247):
    """Wysunięta szuflada widziana z góry: ciemne wnętrze, kłódka z boku, chromowy front u dołu."""
    im = KL.sklej(w, h, [(KL.P([(26, 2), (w - 26, 2), (w - 6, h - 40), (6, h - 40)]), (30, 34, 56), dict(kind="gladki", edge=2)), (KL.R(2, h - 44, w - 2, h - 3), CHROM, dict(kind="gladki", edge=3, shade=0.2)), (KL.R(w / 2 - 60, h - 30, w / 2 + 60, h - 18), KL.sh(CHROM, 0.6), GL2)], seed)
    return im


@KL.klocek
def _klodka(w=64, h=78, seed=3249):
    im = KL.sklej(w, h, [(KL.R(6, 34, w - 6, h - 4), (206, 160, 84), dict(edge=2, shade=0.2))], seed)
    d = ImageDraw.Draw(im)
    d.arc([14, 6, w - 14, 62], 180, 360, fill=(176, 184, 190, 255), width=8)
    d.ellipse([w / 2 - 6, 46, w / 2 + 6, 58], fill=(60, 44, 34, 255))
    return im


def cz_d_siodemka():
    bu, lo, th, se, sa, da = sl("d_siodemka", "buy"), sl("d_siodemka", "lock"), sl("d_siodemka", "them"), sl("d_siodemka", "Seven"), sl("d_siodemka", "same"), sl("d_siodemka", "day")
    return dict(kladzie=bu, zasuwa=lo + 0.02, odskakuje=th + 0.12, laduje=th + 0.56, naklejka=se + 0.02, dociska=sa + 0.02, odbija=da + 0.02)


def s_d_siodemka(st, w, t, T):
    """Mokry podpis się rozlewa; szuflada zamyka okładkę i odskakuje; na okładkę spada SEVEN, a ona dociska się do atramentu i odbija podpis."""
    cz = cz_d_siodemka()
    kla, za, od, la, na, do, bi = cz["kladzie"], cz["zasuwa"], cz["odskakuje"], cz["laduje"], cz["naklejka"], cz["dociska"], cz["odbija"]
    e = A.gladko(A.okno(t, od, la + 0.1))
    kadr(st, t, T, "PO", na=(640 + 10 * e, 444 - 30 * e), ruch_="stoi", pf=P_LALKI, seed=72, drift=0.3, mnoznik=A.tor(t, (0, 1.34), (za - 0.3, 1.24), (na, 1.30), (T, 1.36)), wejscie=(0, 20, 0.3), wstrzas=[(za, 6), (od, 7), (na, 7), (do, 4)])
    u = uk(st, t)
    scena_u(st, t, "zmierzch", podl=False)
    podloga(st, _posadzka("zmierzch"), y=600)
    r = np.random.default_rng(23)
    for i in range(26):  # zapalają się okna
        a, x, y = r.uniform(0.1, 6.0), r.uniform(120, 1160), r.uniform(200, 330)
        if t > a:
            with u.obiekt(f"okno {i}", "dekoracja", rzad="sciana", p=0.505):
                st.line([(x, y), (x + 8, y)], 0.505, 10, (255, 222, 140), alpha=min(1.0, (t - a) * 5))
    dr = 4 * A.puls(t, za, 0.03, 0.02, 0.12) + 5 * A.puls(t, na, 0.03, 0.02, 0.12)
    BY = 612  # przednia krawędź szkła
    # szuflada pod blatem
    if t < za:
        wys = A.tor(t, (0, 1.0), (za - 0.13, 1.0), (za, 0.0)) if t > za - 0.14 else 1.0
    elif t < od:
        wys = 0.0
    else:
        wys = 1.0 - math.exp(-9 * (t - od)) * math.cos((t - od) * 26)
    klad(st, "szkło blatu", _blat_c(), 640, BY + 22 + dr * 0.5, P_BLAT, w=1500, rodzaj="mebel", rzad="przod", cien=(0, 12, 20, 0.45))
    with u.obiekt("szuflada", "mebel", rzad="przod", p=P_BLAT + 0.0010):
        st.put(KL.spr("szuflada", _szuflada_c(), rim=0, crop=False, pad=0), 640, BY + 12, P_BLAT + 0.0010, w=560, anchor=(0.5, 0.0), sy=0.34 + 0.40 * wys, shadow=(4, 14, 14, 0.5), blur=0)
    # umowa i mokry podpis
    klad(st, "umowa", _umowa_lezy(), 420, 578 + dr, P_BLAT + 0.0012, w=400, cien=(5, 7, 8, 0.4))
    ro = min(4, int(5 * A.okno(t, 0.0, 1.6)))
    PX, PY = 424, 536
    klad(st, "mokry podpis", _podpis_c(ro), PX, PY + dr, P_BLAT + 0.0014, w=240, anchor=(0.5, 0.5), rodzaj="znak", cien=None)
    bl = (t * 0.9) % 1.3
    if bl < 1.0 and t < do - 0.2:
        q = _zawijas(250, 64)[int(bl * 89)]
        swieci(st, PX - 120 + q[0] * 0.96, PY - 31 + q[1] + dr, 40, P_BLAT + 0.0016, alpha=0.9 * math.sin(math.pi * bl), barwa=(0.86, 0.92, 1.0))
    # okładka: w szufladzie, wyskakuje na szkło, dostaje SEVEN, dociska się i wraca z podpisem
    OX, OY = 664, 582
    ks = A.gladko(A.okno(t, do - 0.36, do)) - A.gladko(A.okno(t, do + 0.14, bi))
    if t < od:
        pod = 16 * A.puls(t, kla, 0.07, 0.0, 0.11)  # kłódka podskakuje na „buy”
        wid = wys if t > za - 0.14 else 1.0
        if wid > 0.05:
            klad(st, "okładka EPISODE", _epizod(), 660, BY + 8 + 82 * wid, P_BLAT + 0.0012, w=300, anchor=(0.5, 1.0), sy=0.36 * wid, cien=(3, 4, 5, 0.35))
            klad(st, "kłódka", _klodka(), 420, BY + 6 + 70 * wid - pod, P_BLAT + 0.0013, w=46, rot=0.9 * pod, anchor=(0.5, 1.0), sy=0.9 * max(0.2, wid), cien=(3, 4, 4, 0.4))
    elif t < la:
        f = A.okno(t, od, la)
        x = 660 + (OX + 150 - 660) * f
        y = BY + 60 + (OY - BY - 60) * f - 210 * math.sin(math.pi * f)
        klad(st, "okładka EPISODE", _epizod(), x, y, P_BLAT + 0.0060, w=320, anchor=(0.5, 1.0), rot=-360 * A.gladko(f), sy=0.36 + 0.64 * f, cien=(8, 30, 18, 0.35))
        klad(st, "kłódka", _klodka(), 420 - 210 * f, BY + 60 - 250 * math.sin(math.pi * f) + 90 * f, P_BLAT + 0.0062, w=46, rot=-500 * f, anchor=(0.5, 0.5), cien=(5, 10, 8, 0.35))
    else:
        c = math.cos(math.pi * ks)
        zn = c >= 0
        c = max(0.03, abs(c)) * (1 if zn else -1)
        with u.obiekt("okładka EPISODE", "rzecz", p=P_BLAT + 0.0030):
            st.put(KL.spr(f"epizod {zn}", _epizod(spod=not zn), rim=0, crop=False, pad=0), OX - 8, OY + dr - 30 * math.sin(math.pi * ks), P_BLAT + 0.0030, w=320, anchor=(0.02, 1.0), sx=c, sy=(1 - 0.06 * A.puls(t, na, 0.02, 0.03, 0.12)) * (1 + 0.10 * math.sin(math.pi * ks)), shadow=(6, 9, 10, 0.42), blur=0)
        if zn and t >= na:
            q = c
            nx = OX - 8 + (160 - 6) * q
            ny = OY + dr - 72 - 30 * math.sin(math.pi * ks)
            klad(st, "naklejka SEVEN", naklejka("SEVEN", 300, 124, seed=36), nx, ny, P_BLAT + 0.0032, w=206, anchor=(0.5, 0.5), sx=q, sy=0.86, rot=-3, cien=(3, 4, 4, 0.4))
            if t > bi - 0.2:
                klad(st, "odbity podpis", _podpis_c(blady=True), nx, ny + 4, P_BLAT + 0.0034, w=262, anchor=(0.5, 0.5), sx=q, rot=-7, rodzaj="znak", cien=None)
            elif t < do - 0.4 and t > na + 0.1:
                u.napis("naklejka SEVEN", (0.06, 0.12, 0.94, 0.88), "SEVEN")
    if na - 0.30 < t < na:  # naklejka zjeżdża na nitce i spada
        f = A.okno(t, na - 0.30, na)
        ny = 250 + (OY - 72 - 250) * f ** 2
        with u.obiekt("nitka naklejki", "dekoracja", p=P_LALKI + 0.0098):
            st.line([(OX + 146, ny - 30), (OX + 146, -60)], P_LALKI + 0.0098, 3, (236, 224, 190), alpha=1.0)
        klad(st, "naklejka SEVEN", naklejka("SEVEN", 300, 124, seed=36), OX + 146, ny, P_LALKI + 0.0100, w=206, anchor=(0.5, 0.5), rot=-3 + 12 * (1 - f), cien=(6, 40 * (1 - f), 14, 0.35))
    kreski(st, t, na, OX + 146, OY - 72, P_LALKI + 0.012, r=170, ile=12, trwa=0.2)
    kreski(st, t, za, 640, BY + 40, P_LALKI + 0.012, r=250, ile=10, trwa=0.16, od=0, do=180)
    kreski(st, t, bi, OX + 146, OY - 66, P_LALKI + 0.012, r=170, ile=10, trwa=0.18)
    swiatlo(st, w, t, barwa=(0.98, 0.96, 1.06), dim=1.08, reflektor=(600, 480, P_LALKI, 760, 0.35))
    zaslona(st, t, T, 7)


# ---------------------------------------------------------------------------------------------------- D: chłodny ranek, druga ściana
ZLOTO_R = (206, 160, 78)
RX_D, RW_D, RH_D = 938, 392, 186  # ramka: środek, szerokość, wysokość


@KL.klocek
def _sciana_d(w=2300, h=1000, seed=3301):
    """Ściana gabinetu: jasne panele, chromowe listwy, dwa puste złote obrazki, z prawej szklane drzwi z chromową klamką."""
    k = (168, 182, 194)
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), k, dict(TLO, contrast=0.4))] + [(KL.R(x + 4, 0, x + 306, h), KL.sh(k, float(r.uniform(0.96, 1.05))), dict(TLO, contrast=0.4, edge=1)) for x in range(0, w, 310)]
    par += [(KL.R(0, 820, w, 838), KL.sh(CHROM, 0.92), dict(kind="gladki", edge=2))]
    for x, y, a, b, kol in ((1700, 420, 116, 140, (140, 164, 170)), (1700, 596, 116, 92, (196, 178, 150))):  # małe obrazki: wzgórze i chmura
        par += [(KL.R(x, y, x + a, y + b), ZLOTO_R, dict(edge=3)), (KL.R(x + 12, y + 12, x + a - 12, y + b - 12), kol, GL2), (KL.P([(x + 12, y + b - 12), (x + a * 0.4, y + b * 0.52), (x + a - 12, y + b - 12)]), KL.sh(kol, 0.72), GL)]
    dx = 1890  # drzwi
    par += [(KL.R(dx - 16, 300, dx + 236, h), CHROM, dict(kind="gladki", edge=3)), (KL.R(dx, 316, dx + 220, h), (142, 176, 196), dict(kind="gladki", contrast=0.4)), (KL.P([(dx + 40, 316), (dx + 96, 316), (dx + 10, h), (dx, h), (dx, 520)]), (176, 204, 218), GL), (KL.R(dx + 18, 640, dx + 34, 760), KL.sh(CHROM, 1.2), dict(edge=2))]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def _konsola(w=620, h=190, seed=3303):
    """Szklana konsola pod ścianą: gruby blat i dwie chromowe nogi."""
    im = KL.sklej(w, h, [(KL.R(44, 14, 60, h - 2), CHROM, dict(kind="gladki", edge=2)), (KL.R(w - 60, 14, w - 44, h - 2), CHROM, dict(kind="gladki", edge=2))], seed)
    d = ImageDraw.Draw(im)
    d.rectangle([4, 2, w - 4, 20], fill=(110, 164, 182, 240), outline=(230, 246, 250, 255), width=2)
    return im


@KL.klocek
def _rama_k(n=3, tyl=False, w=2 * RW_D, h=2 * RH_D, seed=3305):
    """Złota ramka z trzema konspektami; tyl — plecy ramki: szary karton, listwy i zszywki."""
    if tyl:
        im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), KL.sh(ZLOTO_R, 0.66), dict(edge=5)), (KL.R(34, 34, w - 34, h - 34), (166, 140, 108), dict(kind="gladki", edge=2, contrast=0.6)), (KL.R(w * 0.30, 30, w * 0.34, h - 30), (120, 92, 66), dict(edge=2)), (KL.R(w * 0.66, 30, w * 0.70, h - 30), (120, 92, 66), dict(edge=2))], seed)
        d = ImageDraw.Draw(im)
        for x in range(60, w - 40, 74):
            for y in (28, h - 34):
                d.line([(x, y), (x + 16, y + 4)], fill=(214, 216, 214, 255), width=4)
        return im
    im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), ZLOTO_R, dict(edge=5)), (KL.R(18, 18, w - 18, h - 18), KL.sh(ZLOTO_R, 1.25), dict(edge=3)), (KL.R(40, 40, w - 40, h - 40), (246, 240, 224), dict(kind="gladki", edge=2))], seed)
    from narada import koperta
    for i, nr in list(enumerate(("VII", "VIII", "IX")))[3 - n:]:
        k = koperta(nr)
        KL._przyklej(im, k, int(w / 2 + (i - 1) * 226 - k.size[0] / 2), int(h / 2 - k.size[1] / 2))
    return im


def cz_d_konspekty():
    bo, no, du, us = sl("d_konspekty", "bought"), sl("d_konspekty", "no"), sl("d_konspekty", "duty"), sl("d_konspekty", "use")
    return dict(wsuwa=0.46, przeciera=[0.80, 1.30], unosi=1.72, wiesza=bo + 0.04, prostuje=[max(bo + 0.30, min(bo + 0.52, du - 0.62)), min(bo + 0.86, du - 0.28)], odwraca=du + 0.02, znow=us + 0.10)


def s_d_konspekty(st, w, t, T):
    """Iger oprawia trzy konspekty w złotą ramkę, wiesza ją i prostuje, po czym odwraca obrazem do ściany i znowu prostuje."""
    cz = cz_d_konspekty()
    ws, (p0, p1), un, wi, pr, od, zn = cz["wsuwa"], cz["przeciera"], cz["unosi"], cz["wiesza"], cz["prostuje"], cz["odwraca"], cz["znow"]
    e = A.gladko(A.okno(t, un, wi + 0.05))
    kadr(st, t, T, "PO", na=(800 + 4 * e, 430 - 84 * e), ruch_="stoi", pf=P_LALKI, seed=74, drift=0.4, mnoznik=1.46 - 0.02 * e + 0.08 * A.gladko(A.okno(t, od - 0.1, od + 0.4)), wejscie=(0, 20, 0.35), wstrzas=[(wi, 3)])
    u = uk(st, t)
    tlo(st, _miasto12("ranek"), p=0.50)
    with u.obiekt("ściana gabinetu", "dekoracja", rzad="sciana", p=0.56):
        st.put(KL.spr("ściana gabinetu", _sciana_d(), rim=0, crop=False, pad=0), 330, -300, 0.56, w=2300, anchor=(510.0 / 2300, 0.0), shadow=(-8, 6, 12, 0.4), blur=0)
    podloga(st, _posadzka("ranek"), y=POD_Y - 6)
    P_SK = 0.700
    klad(st, "szklana konsola", _konsola(), RX_D, 706, P_SK - 0.004, w=560, rodzaj="mebel", rzad="przy_scianie", cien=(8, 10, 12, 0.35))
    # ramka: stoi na konsoli, jedzie w górę, wisi
    Y0, Y1 = 516, 344  # dolna krawędź
    k = A.gladko(A.okno(t, un, wi - 0.04))
    yb = Y0 + (Y1 - Y0) * k - 16 * math.sin(math.pi * k) + 4 * A.puls(t, wi, 0.03, 0.02, 0.1)
    rot = 0.0
    if t > wi:
        rot = 5.0 - 7.0 * A.gladko(A.okno(t, pr[0], pr[0] + 0.14)) + 2.0 * A.gladko(A.okno(t, pr[1], pr[1] + 0.14)) + 2.6 * math.sin((t - wi) * 16) * math.exp(-7 * (t - wi))
    elif t > un:
        rot = 5.0 * k + 1.5 * math.sin(t * 9) * math.sin(math.pi * k)
    obr = A.ruch(A.okno(t, od, od + 0.52), 0.0, 0.06)
    if t > od + 0.3:
        rot = -6.5 * A.gladko(A.okno(t, od + 0.30, od + 0.55)) * (1 - A.gladko(A.okno(t, zn, zn + 0.18))) + 1.6 * math.sin((t - od) * 13) * math.exp(-4 * (t - od - 0.3))
    c = math.cos(math.pi * obr)
    tyl_ = c < 0
    c = max(0.04, abs(c))
    n = 3 if t >= ws else 2
    pr_ = P_SK if t < un else 0.640
    gwx, gwy = RX_D, 112
    if t > un - 0.02:
        a = math.radians(rot)
        with u.obiekt("sznurek ramki", "dekoracja", p=pr_ - 0.0004):
            cy = yb - RH_D
            x0, x1 = RX_D - 120 * c, RX_D + 120 * c
            sz = (gwx, gwy) if t >= wi else (RX_D, cy - 34)
            st.line([(x0 + 0, cy + 4 - 120 * math.sin(-a) * -1), sz, (x1, cy + 4 + 120 * math.sin(a))], pr_ - 0.0004, 3.4, (96, 78, 60), alpha=1.0)
    klad(st, "gwoździk", KL.sklej(18, 18, [(KL.E(9, 9, 7, 7), (92, 96, 104), dict(edge=2))], 3307), gwx, gwy, 0.6405, w=14, anchor=(0.5, 0.5), rodzaj="dekoracja", cien=(2, 3, 3, 0.4))
    klad(st, "ramka z konspektami", _rama_k(n, tyl_), RX_D, yb - RH_D / 2, pr_, w=RW_D, anchor=(0.5, 0.5), sx=c, rot=rot, rodzaj="mebel", cien=(8, 11, 12, 0.4))
    if (wi + 0.2 < t < od - 0.05) and t > un:
        for i, nr in enumerate(("VII", "VIII", "IX")):
            u.napis("ramka z konspektami", (0.13 + 0.288 * i, 0.38, 0.29 + 0.288 * i, 0.66), nr, oprocz=("Iger",))
    if t < ws:  # trzeci konspekt wjeżdża z góry
        from narada import koperta
        f = A.gladko(A.okno(t, -0.3, ws))
        klad(st, "trzeci konspekt", koperta("VII"), RX_D - 113, yb - RH_D / 2 - 108 * (1 - f), pr_ + 0.0010, w=105, anchor=(0.5, 0.5), rot=5 * (1 - f), cien=(4, 6, 6, 0.4))
    for q in (0.5, 0.0):  # błysk szkła po przetarciu
        f = A.okno(t, p1 - 0.05, p1 + 0.40)
        if 0 < f < 1:
            swieci(st, RX_D - 170 + 340 * f + 40 * q, yb - RH_D / 2, 120, pr_ + 0.0012, alpha=0.55 * math.sin(math.pi * f), barwa=(1.0, 0.98, 0.9))
    # Iger
    XI = A.tor(t, (0, 690), (un - 0.2, 690), (un + 0.4, 658), (T, 654))

    def przod(s):
        a = (RX_D - 130, yb - RH_D / 2 - 108 * (1 - A.gladko(A.okno(t, -0.3, ws))) + 34) if t < ws + 0.05 else None
        g = (RX_D - 110 + 60 * math.sin((t - p0) * 13), yb - 92)  # przeciera
        d_ = (RX_D - 122, yb - 2)
        if t < ws + 0.05:
            return a
        q = A.gladko(A.okno(t, ws + 0.05, p0))
        x, y = RX_D - 130 + (g[0] - RX_D + 130) * q, yb - RH_D / 2 + 34 + (g[1] - yb + RH_D / 2 - 34) * q
        q = A.gladko(A.okno(t, p1, p1 + 0.24))
        x, y = x + (d_[0] - x) * q, y + (d_[1] - y) * q
        sp = s["punkt"](214, 318)
        z = A.gladko(A.okno(t, wi + 0.10, wi + 0.34)) - A.gladko(A.okno(t, pr[0] - 0.14, pr[0])) + A.gladko(A.okno(t, pr[1] + 0.2, pr[1] + 0.44)) - A.gladko(A.okno(t, od - 0.24, od)) + A.gladko(A.okno(t, od + 0.40, od + 0.64)) - A.gladko(A.okno(t, zn - 0.2, zn)) + A.gladko(A.okno(t, zn + 0.24, zn + 0.5))
        z = max(0.0, min(1.0, z))
        d2 = (RX_D - RW_D / 2 * max(0.35, c) + 24, yb - 4 - 3 * math.sin(rot))
        if t > wi:
            x, y = d2
        return x + (sp[0] - x) * z, y + (sp[1] - y) * z

    def tyl(s):
        sp = s["punkt"](186, 356)
        g = (RX_D - 172, yb - 4)
        z = A.gladko(A.okno(t, wi + 0.02, wi + 0.3))
        return g[0] + (sp[0] - g[0]) * z, g[1] + (sp[1] - g[1]) * z
    u.lalka("Iger", "iger", XI, 404, y=STOPY, flip=1.0, rzad="lalki", lean=3 - 5 * e * (t < wi + 0.2) + 3 * A.puls(t, od, 0.2, 0.2, 0.3), przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0060, kiwa=5 * A.puls(t, pr[1] + 0.3, 0.1, 0.05, 0.15) + 6 * A.puls(t, zn + 0.4, 0.1, 0.05, 0.15),
            mina=[(0, "radosc"), (un, "neutral"), (pr[1] + 0.1, "radosc"), (od - 0.1, "neutral"), (zn + 0.2, "radosc")], wejscie=False)
    kreski(st, t, wi, gwx, gwy, P_LALKI + 0.010, r=60, ile=8, trwa=0.16)
    swiatlo(st, w, t, barwa=(0.97, 1.0, 1.05), dim=1.08)


# ---------------------------------------------------------------------------------------------------- E: noc, brzeg stołu
SX_E, SY_E = 778, 536  # miejsce, w którym nitka wychodzi z grzbietu umowy


@KL.klocek
def _umowa_szyta(w=460, h=170, seed=3311):
    """Umowa z bliska: gruby plik, wierzch w skrócie z napisem CONTRACT, z lewej zszyty grzbiet."""
    r = np.random.default_rng(seed)
    par = [(KL.P([(40, 8), (w - 6, 8), (w - 30, 74), (6, 74)]), UMOWA, dict(kind="gladki", edge=2, contrast=0.4))]
    par += [(KL.R(6 + r.uniform(0, 4), 70 + 10 * i, w - 30 + r.uniform(-4, 2), 81 + 10 * i), KL.sh(UMOWA, float(r.uniform(0.80, 0.98))), dict(kind="gladki", edge=1, contrast=0.4)) for i in range(9)]
    par += [(KL.P([(3, 72), (30, 72), (30, h - 4), (3, h - 4)]), STAL, dict(kind="gladki", edge=2))]
    im = KL.sklej(w, h, par, seed)
    d = ImageDraw.Draw(im)
    for i in range(5):
        y = 82 + 17 * i
        d.line([(8, y), (25, y + 8)], fill=(244, 238, 224, 255), width=4)
    KL.napis(d, (w / 2 + 6, 42), "CONTRACT", 40, (46, 60, 84), waga=800)
    return im


@KL.klocek
def _brzeg_e(w=1500, h=92, seed=3313):
    """Brzeg szklanego stołu z bliska: przezroczysty blat w skrócie i gruba jasna krawędź."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.polygon([(90, 2), (w - 90, 2), (w - 2, 72), (2, 72)], fill=(120, 158, 200, 150))
    for a, b in ((0.16, 0.24), (0.30, 0.32), (0.55, 0.66)):
        d.polygon([(90 + (w - 180) * a, 4), (90 + (w - 180) * b, 4), (w * (b - 0.02), 70), (w * (a - 0.02), 70)], fill=(206, 226, 246, 120))
    d.line([(90, 2), (w - 90, 2)], fill=(214, 234, 246, 255), width=3)
    d.rectangle([2, 72, w - 2, h - 3], fill=(92, 150, 172, 246), outline=(222, 242, 248, 255), width=2)
    return im


def cz_d_obietnica():
    lu, to, pu, pr = sl("d_obietnica", "Lucas"), sl("d_obietnica", "took"), sl("d_obietnica", "purchase"), sl("d_obietnica", "promise")
    w1 = min(pu + 0.42, pr - 0.66)   # przy szybszym lektorze cały gest idzie wcześniej, żeby dłoń nie przeskakiwała
    w0 = min(pu - 0.16, w1 - 0.50)
    wy = min(to + 0.16, w0 - 0.42)
    return dict(siega=min(lu - 0.1, wy - 0.58), wyrywa=wy, wiaze=[w0, w1], zjezdza=pr - 0.30, koniec=pr + 0.30)


def s_d_obietnica(st, w, t, T):
    """Z grzbietu umowy zwisa luźna nitka; Lucas zawiązuje ją sobie na palcu, a kamera zjeżdża do drugiego końca: nie jest do niczego przywiązany."""
    cz = cz_d_obietnica()
    si, wy, (w0, w1), zj, kn = cz["siega"], cz["wyrywa"], cz["wiaze"], cz["zjezdza"], cz["koniec"]
    z = A.gladko(A.okno(t, zj, kn))
    kadr(st, t, T, "PO", na=(702 + 4 * z, 430 + 72 * z), ruch_="stoi", pf=P_LALKI, seed=76, drift=0.3, mnoznik=A.tor(t, (0, 1.62), (zj, 1.74), (kn, 1.50), (T, 1.53)), wejscie=(30, 0, 0.35))
    u = uk(st, t)
    scena_u(st, t, "noc", podl=False)
    podloga(st, _posadzka("noc"), y=600)
    X, H, YL = 566, 520, 806
    cel_s = (SX_E - 18, SY_E - 6)
    F0 = (690, 424)  # tu trzyma palec, na którym wiąże

    def tyl(s):  # palec wystawiony przed siebie
        a = (640, 566)
        q = A.gladko(A.okno(t, wy - 0.25, wy + 0.30))
        return a[0] + (F0[0] - a[0]) * q, a[1] + (F0[1] - a[1]) * q

    def przod(s):
        a = s["punkt"](214, 330)
        q = A.gladko(A.okno(t, si, wy - 0.06))
        x, y = a[0] + (cel_s[0] - a[0]) * q, a[1] + (cel_s[1] - a[1]) * q
        q = A.gladko(A.okno(t, wy + 0.04, w0))
        x, y = x + (F0[0] + 26 - x) * q, y + (F0[1] - 2 - y) * q
        if w0 < t < w1:  # owija wokół palca
            k = (t - w0) / (w1 - w0) * 4 * math.pi
            x, y = F0[0] + 26 * math.cos(k), F0[1] - 2 + 17 * math.sin(k)
        q = A.gladko(A.okno(t, w1 + 0.04, w1 + 0.5))
        sp = (s["bark_przod"][0] + 40, 560)
        return x + (sp[0] - x) * q, y + (sp[1] - y) * q
    L = u.lalka("Lucas", "lucas12", X, H, y=YL, flip=1.0, rzad="za_meblem", lean=4 + 4 * A.gladko(A.okno(t, si, wy)) - 5 * A.gladko(A.okno(t, wy, w0)), przod=blisko(przod), tyl=blisko(tyl, "tyl"), rece=0.0190, mina=[(0, "neutral"), (wy, "zdziwienie"), (w0, "radosc")], wejscie=False, kiwa=6 * A.puls(t, w1 + 0.3, 0.14, 0.1, 0.2), nogi=False)
    klad(st, "szkło blatu", _brzeg_e(), 640, 592, P_BLAT, w=1500, rodzaj="mebel", rzad="przod", cien=(0, 10, 16, 0.35))
    klad(st, "zszyta umowa", _umowa_szyta(), 934, 556, P_BLAT + 0.0010, w=330, cien=(8, 9, 10, 0.42))
    if t < T - 0.4 and z < 0.2:
        u.napis("zszyta umowa", (0.18, 0.06, 0.84, 0.42), "CONTRACT")
    # nitka: grzbiet → brzeg stołu → zwis; potem palec → brzeg stołu → wolny koniec
    fy = L["tyl"]["dlon"]
    d_ = L["przod"]["dlon"]
    ko = 9 * math.sin(t * 2.4) + 15 * math.exp(-1.6 * t) * math.cos(t * 3.0) + 18 * A.puls(t, wy, 0.1, 0.1, 0.5)
    BR = (724 - 26 * A.gladko(A.okno(t, wy, w0)), 578)
    dol = 694 - 26 * A.gladko(A.okno(t, wy, w0))
    if t < wy:
        gora = [(SX_E, SY_E), (SX_E - 40, 560)]
    elif t < w0:
        gora = [(d_[0] + 4, d_[1] - 4), ((d_[0] + BR[0]) / 2 + 8, (d_[1] + BR[1]) / 2 + 24)]
    else:
        gora = [(fy[0] + 6, fy[1] + 2), ((fy[0] + BR[0]) / 2 - 6, (fy[1] + BR[1]) / 2 + 10)]
    tor = krzywa(*gora, BR, n=16)
    tor += [(BR[0] + ko * (i / 12) ** 1.4 + 3 * math.sin(i * 0.9 + t * 2), BR[1] + (dol - BR[1]) * i / 12) for i in range(1, 13)]
    with u.obiekt("nitka", "rzecz", p=P_LALKI + 0.0060):
        st.line([(x + 2, y + 3) for x, y in tor], P_LALKI + 0.0060, 3.6, (20, 22, 40), alpha=0.5)
        st.line(tor, P_LALKI + 0.0061, 3.6, (250, 244, 228), alpha=1.0)
        x, y = tor[-1]
        st.line([(x, y), (x - 4, y + 8)], P_LALKI + 0.0061, 2.4, (250, 244, 228), alpha=1.0)  # postrzępiony koniec
        st.line([(x, y), (x + 5, y + 8)], P_LALKI + 0.0061, 2.4, (250, 244, 228), alpha=1.0)
    il = 0 if t < w0 else min(3, 1 + int((t - w0) / (w1 - w0) * 3))
    if il:
        with u.obiekt("pętelki na palcu", "rzecz", p=P_LALKI + 0.0070):
            for i in range(il):
                st.line([(fy[0] - 7, fy[1] - 5 + 5 * i), (fy[0], fy[1] - 2 + 5 * i), (fy[0] + 9, fy[1] - 6 + 5 * i)], P_LALKI + 0.0070, 3.6, (250, 244, 228), alpha=1.0)
            if t > w1:
                st.line([(fy[0] + 8, fy[1] - 2), (fy[0] + 20, fy[1] - 12), (fy[0] + 22, fy[1] + 2), (fy[0] + 8, fy[1] - 2)], P_LALKI + 0.0070, 3.2, (250, 244, 228), alpha=1.0)
    if z > 0.95:
        u.w_kadrze("nitka")
    swieci(st, 700, 470, 560, P_LALKI + 0.0080, alpha=0.20, barwa=(0.80, 0.90, 1.0))
    swiatlo(st, w, t, barwa=(0.95, 0.97, 1.08), dim=1.14, reflektor=(700, 480, P_LALKI, 760, 0.34))
