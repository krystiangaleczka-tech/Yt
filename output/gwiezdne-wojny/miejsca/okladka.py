"""Okładka na całą scenę (`okladka`): czerwony scenariusz z 1975 r. większy niż człowiek.

Warianty w jednym pliku: A — okładka leży na pulpicie, patrzymy z góry pod kątem, boczne światło lampy (`d_jeden`,
`d_dwa`); B — stoi pionowo jak kurtyna na deskach proscenium, reflektor z lewej (`d_pytanie`). Dalej w tym samym pliku C–F
(trzy okładki, brzeg stołu, 1978, światło od środka) i G — gruba jak cegła, sama na pustej scenie o świcie (`d_plan`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, BIEL, CX, STOPY, CZERWIEN, KL, P, P_LALKI, ZLOTO, Image, clamp, math, np

DAB = (134, 92, 56)
P_KURT, P_DESKI, P_PULPIT, P_STR = 0.52, 0.66, 0.74, P.lalki
# wariant A: scenariusz na pulpicie (grzbiet z lewej, strony w prawo)
GX, SY0, ST_W, ST_H = 322, 84, 640, 800  # grzbiet (oś obrotu kart), góra strony, wymiary strony
TX, TY, TW = 648, 432, 78  # środek napisu EPISODE na stronie, odstęp wierszy


# ---------- wycinki ----------

@KL.klocek
def _pulpit(w=1000, h=900, seed=201):
    """Pochyły pulpit z dębu widziany z góry: blat zwęża się ku górze, u dołu listwa, na której opiera się scenariusz."""
    parts = [(KL.P([(w * 0.10, 6), (w * 0.90, 6), (w * 0.995, h - 60), (w * 0.005, h - 60)]), DAB, dict(kind="gladki", contrast=1.2, edge=3, shade=0.12)),
             (KL.P([(w * 0.125, 30), (w * 0.875, 30), (w * 0.955, h - 92), (w * 0.045, h - 92)]), KL.sh(DAB, 0.82), dict(kind="gladki", contrast=1.2, edge=1)),
             (KL.R(0, h - 84, w, h - 30), KL.sh(DAB, 1.2), dict(kind="gladki", edge=3, contrast=1.1))]
    im = KL.sklej(w, h, parts, seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(46):
            x = r.uniform(0.08, 0.92) * w
            y0, dl = r.uniform(40, h - 260), r.uniform(60, 240)
            k = (x / w - 0.5) * 0.22
            d.line([(x + k * y0, y0), (x + k * (y0 + dl), y0 + dl)], fill=KL.sh(DAB, 0.55) + (90,), width=2)
    return KL.warstwa(im, rys)


@KL.klocek
def _okladka_nr(numer="ONE", rot=2.0, w=640, h=820, seed=31):
    """Okładka z naklejką numeru (jeden arkusz, żeby numer obracał się razem z okładką)."""
    im = okladka(w, h, seed=seed).copy()
    n = naklejka(numer, 300, 128, seed=21 + len(numer)).rotate(rot, resample=Image.BICUBIC, expand=True)
    cien = Image.new("RGBA", im.size, (0, 0, 0, 0))
    x, y = int(w * 0.56 - n.size[0] / 2), int(h * 0.5 - n.size[1] / 2)
    cien.paste((40, 8, 12, 120), (x + 5, y + 7), n)
    im.alpha_composite(cien)
    im.alpha_composite(n, (x, y))
    return im


@KL.klocek
def _wnetrze(w=640, h=820, seed=203):
    """Wewnętrzna strona okładki: kremowa wyklejka, czerwone brzegi zawinięte do środka, kieszonka. Grzbiet z lewej."""
    im = KL.sklej(w, h, [(KL.P([(4, 6), (w - 6, 3), (w - 3, h - 8), (6, h - 3)]), CZERWIEN, dict(kind="gladki", edge=3)),
                         (KL.R(30, 34, w - 40, h - 34), (222, 206, 172), dict(kind="gladki", edge=2)),
                         (KL.P([(w * 0.42, h * 0.62), (w - 60, h * 0.62), (w - 60, h - 54), (w * 0.34, h - 54)]), (204, 186, 150), dict(kind="gladki", edge=2))], seed)
    return pogniec(im, seed, 0.5)


@KL.klocek
def _strona(w=640, h=800, ton=0, linie="", numer="", seed=205):
    """Strona scenariusza. linie: "" — pusta, "tytul" — strona tytułowa z zatartymi wierszami, "tekst" — zatarty maszynopis."""
    kol = KL.sh(BIEL, 1.0 - 0.025 * ton)
    im = KL.sklej(w, h, [(KL.P([(2, 4), (w - 5, 2), (w - 2, h - 5), (3, h - 2)]), kol, dict(kind="gladki", edge=2, contrast=0.8))], seed + ton)
    r = np.random.default_rng(seed + ton * 7)
    a = np.asarray(im, np.float32).copy()  # przy grzbiecie kartka schodzi w cień
    a[..., :3] *= (1 - 0.34 * np.exp(-np.arange(w, dtype=np.float32) / 42.0))[None, :, None]
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    sm = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = KL.ImageDraw.Draw(sm)

    def wiersz(x, y, dl, gr, al):  # zatarty wiersz: przypadkowe litery maszyny, roztarte tak, że nie da się ich przeczytać
        f, xx = czcionka(gr * 1.9), x
        while xx < x + dl:
            sl_ = "".join(r.choice(list("AEHILMNORSTUWDCG" if gr > 12 else "aeghilmnorstuwdcbk")) for _ in range(int(r.integers(2, 9))))
            d.text((xx, y), sl_, font=f, fill=(52, 46, 52, int(al * 1.5 * r.uniform(0.75, 1.0))))
            xx += f.getlength(sl_ + " ")
    if linie == "tytul":
        for y, dl, gr in ((96, 300, 13), (130, 220, 10), (196, 380, 16), (232, 330, 16), (590, 240, 11), (616, 300, 11), (642, 190, 11), (716, 160, 9)):
            wiersz(w * 0.51 - dl / 2, y, dl, gr, 120)
    elif linie == "tekst":
        for i, y in enumerate(range(70, h - 60, 25)):
            if r.uniform() < 0.16:
                continue
            wciecie = r.choice([84, 84, 190, 250])
            wiersz(wciecie, y, (w - wciecie - 70) * r.uniform(0.6, 1.0) * (0.62 if wciecie > 84 else 1), 9, 150)
    im.alpha_composite(sm.filter(KL.ImageFilter.GaussianBlur(3.8 if linie == "tytul" else 2.6)))
    if numer:  # litery wtopione w stronę: obracają się razem z nią
        for w_, (sl_, mocno) in enumerate((("EPISODE", False), (numer, True))):
            for i, ch in enumerate(sl_):
                li = litera(ch, 96, mocno, seed=i + 9 * w_).rotate(-0.8 * math.sin(i * 2.3 + w_), resample=Image.BICUBIC)
                im.alpha_composite(li, (int(TX - GX + (i - (len(sl_) - 1) / 2) * 60 - li.size[0] / 2), int(TY - SY0 + w_ * 88 + 30 - 0.78 * li.size[1])))
    return im


@KL.klocek
def _stos(w=640, h=800, n=9, seed=207):
    """Grubość scenariusza: brzegi kartek wystające spod wierzchniej strony (prawy i dolny brzeg)."""
    im = Image.new("RGBA", (w + 34, h + 34), (0, 0, 0, 0))
    for i in range(n, 0, -1):
        KL._przyklej(im, KL.sklej(w, h, [(KL.P([(2, 4), (w - 5, 2), (w - 2, h - 5), (3, h - 2)]), KL.sh(BIEL, 0.96 - 0.05 * (i % 3)), dict(kind="gladki", edge=1, contrast=0.4))], seed + i),
                     int(i * 3.2), int(i * 3.0))
    return im


@KL.klocek
def _kalendarz(mies="JANUARY", rok="1975", ile=4, w=236, h=226, seed=209):
    """Kartka z kalendarza: czerwony pasek z miesiącem, duży rok (tylko `ile` pierwszych cyfr), rząd dni."""
    im = KL.sklej(w, h, [(KL.P([(3, 3), (w - 3, 4), (w - 5, h - 4), (4, h - 6)]), (250, 244, 228), dict(kind="gladki", edge=2, contrast=0.6)),
                         (KL.R(5, 6, w - 6, 62), (190, 52, 44), dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 34), mies, 36, (255, 246, 224), waga=800)
        f = KL.font(84, 900)
        if ile:
            KL.napis(d, (w / 2 - f.getlength(rok) / 2, 118), rok[:ile], 84, (44, 34, 40), waga=900, anchor="lm")
        for i in range(14):
            x, y = 26 + (i % 7) * 31, 172 + (i // 7) * 22
            d.rectangle([x, y, x + 20, y + 13], fill=(206, 196, 176, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _spinacz(w=150, h=120, seed=211):
    """Mosiężny spinacz sprężynowy: listwa u góry, dwa pałąki, szczęka u dołu."""
    return KL.sklej(w, h, [(KL.L([(34, 62), (40, 18), (62, 12), (70, 60)], 8), KL.sh(ZLOTO, 0.8), dict(kind="gladki", edge=1)),
                           (KL.L([(80, 60), (88, 12), (110, 18), (116, 62)], 8), KL.sh(ZLOTO, 0.8), dict(kind="gladki", edge=1)),
                           (KL.P([(20, 52), (w - 20, 52), (w - 4, 108), (4, 108)]), ZLOTO, dict(edge=2, shade=0.2)),
                           (KL.R(4, 100, w - 4, 114), KL.sh(ZLOTO, 1.25), dict(kind="gladki", edge=1))], seed)


@KL.klocek
def _sprezyna(w=84, h=260, n=9, seed=213):
    """Papierowa sprężynka: dwa paski złożone w harmonijkę (jak w kartkach, które się otwierają)."""
    parts = []
    k = h / n
    for i in range(n):
        x0, x1 = (8, w - 8) if i % 2 else (w - 8, 8)
        parts.append((KL.L([(x0, i * k + 2), (x1, (i + 1) * k)], 24), (KL.sh(CZERWIEN, 1.15) if i % 2 else KL.sh(CZERWIEN, 0.8)), dict(kind="gladki", edge=2)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def _karta_dwa(w=430, h=236, seed=215):
    """Tabliczka na sprężynce: EPISODE TWO, ta sama czcionka co na stronie tytułowej."""
    im = KL.sklej(w, h, [(KL.P([(5, 8), (w - 6, 3), (w - 3, h - 9), (8, h - 4)]), (252, 246, 230), dict(kind="gladki", edge=3, contrast=0.8)),
                         (KL.R(16, 18, w - 16, 25), CZERWIEN, dict(kind="gladki", cien=0)), (KL.R(16, h - 25, w - 16, h - 18), CZERWIEN, dict(kind="gladki", cien=0))], seed)
    lit = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = KL.ImageDraw.Draw(lit)
    pisz(d, (w / 2, h * 0.34), "EPISODE", 74, (40, 34, 38))
    pisz(d, (w / 2, h * 0.68), "TWO", 98, (24, 18, 22))
    im.alpha_composite(tusz(lit, 0.25, seed))
    return im


# ---------- wariant A: okładka leży na pulpicie ----------

def scena_a(st, t):
    u = uk(st, t)
    with u.obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_KURT):
        st.put(KL.spr("kurtyna", kurtyna(), rim=0, crop=False, pad=0), CX, 300, P_KURT, w=2300, anchor=(0.5, 0.5), shadow=None)
    with u.obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 560, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=2.4, shadow=None)
    with u.obiekt("pulpit", "mebel", rzad="przod", p=P_PULPIT):
        st.put(KL.spr("pulpit", _pulpit(), crop=False, pad=0), CX, 8, P_PULPIT, w=960, anchor=(0.5, 0.0), shadow=(16, 22, 20, 0.5), blur=0)


def _karta(st, u, nazwa, im, k, p, z, w=ST_W, h=ST_H, y=SY0, tyl=None):
    """Karta obracana wokół grzbietu: k = 0 leży z prawej, 1 — z lewej. Wolny brzeg idzie w górę, ku widzowi."""
    th = math.pi * clamp(k)
    c, s = math.cos(th), math.sin(th)
    if abs(c) < 0.03:
        c = math.copysign(0.03, c)
    img = im if c > 0 or tyl is None else tyl
    ciem = 1.0 - 0.30 * s if c > 0 else 0.92 - 0.22 * s
    with u.obiekt(nazwa, "rzecz", p=p):
        st.put(KL.spr(nazwa, img, crop=False, pad=0), GX, y - 34 * s, p, w=w, anchor=(0.0, 0.0), sx=c, sy=1 + 0.10 * s, rot=-9.0 * s * (1 if c > 0 else -1), z=z,
               shadow=(6 + 16 * s, 8 + 18 * s, 8 + 14 * s, 0.42), blur=0, tint=(ciem, ciem, ciem))


def _napis_strony(st, u, alfa, numer="ONE", x=TX, y=TY, p=None, z=0.2):
    """EPISODE / ONE na stronie tytułowej: te same litery i układ co na kartce w maszynie (ujęcie 1)."""
    p = P_STR if p is None else p
    with u.obiekt("napis EPISODE " + numer, "znak", p=p):
        for w_, (sl_, mocno) in enumerate((("EPISODE", False), (numer, True))):
            for i, ch in enumerate(sl_):
                st.put(KL.spr("litera " + ch, litera(ch, 96, mocno, seed=i + 9 * w_), rim=0, crop=False, pad=0), x + (i - (len(sl_) - 1) / 2) * 60, y + w_ * 88 + 30, p,
                       w=96 * 0.9, anchor=(0.5, 0.78), rot=0.8 * math.sin(i * 2.3 + w_), z=z, shadow=None, blur=0, alpha=alfa)


def cz_d_jeden():
    jan, ep = sl("d_jeden", "January"), sl("d_jeden", "Episode")
    return dict(okladka=0.92, kartka=(1.18, 1.72), january=jan, spinacz=jan + 0.42, rok=[jan + 0.62 + 0.13 * i for i in range(4)], najazd1=jan - 0.12, najazd2=ep - 0.1, episode=ep)


def s_d_jeden(st, w, t, T):
    cz = cz_d_jeden()
    jan, ep = cz["january"], cz["episode"]
    # kamera: szeroko → szybko na kalendarz → zjeżdża po stronie za światłem → szybko na EPISODE ONE
    kl_ = [(0.0, (648, 392, 1.20)), (cz["najazd1"], (652, 384, 1.27)), (cz["najazd1"] + 0.34, (738, 266, 1.60)), (jan + 1.35, (730, 272, 1.68)), (ep - 0.16, (652, 420, 1.44))]
    x, y, m = A.tor(t, *kl_)
    kadr(st, t, T, "PO", na=(x, y), ruch_="stoi", pf=P_STR, seed=2, drift=0.6, mnoznik=m, wstrzas=[(0.92, 7), (jan + 0.42, 3)] + [(q, 2) for q in cz["rok"]], wejscie=(0, 46, 0.7))
    najazd(st, t, cz["najazd2"], (640, TY + 58), P_STR, m=1.86, dl=0.32)
    scena_a(st, t)
    u = uk(st, t)
    ok = 0.10 + 0.90 * A.okno(t, 0.0, 0.92) ** 1.35  # okładka już jest w ruchu, opada ciężko
    fl = A.gladko(A.okno(t, 1.18, 1.72))  # czysta kartka ochronna
    with u.obiekt("scenariusz", "rzecz", p=P_STR - 0.004):
        st.put(KL.spr("spód okładki", okladka(660, 832, napis="", seed=33), crop=False, pad=0), GX - 6, SY0 - 14, P_STR - 0.004, w=674, anchor=(0.0, 0.0), z=-0.3, shadow=(14, 18, 16, 0.5), blur=0)
        st.put(KL.spr("stos kartek", _stos(), crop=False, pad=0), GX, SY0, P_STR - 0.002, w=ST_W * 674 / 640, anchor=(0.0, 0.0), z=-0.2, blur=0)
    with u.obiekt("strona tytułowa", "rzecz", p=P_STR):
        st.put(KL.spr("strona tytułowa", _strona(linie="tytul"), crop=False, pad=0), GX, SY0, P_STR, w=ST_W, anchor=(0.0, 0.0), z=0.0, shadow=(3, 4, 5, 0.3), blur=0)
    jasno = A.gladko(A.okno(t, ep - 0.45, ep + 0.1))
    if fl > 0.2:
        _napis_strony(st, u, 0.42 + 0.58 * jasno)
    # kartka z kalendarza wsuwa się pod spinacz
    kl = A.ruch(A.okno(t, jan - 0.02, jan + 0.36), 0.0, 0.05)
    szcz = A.puls(t, jan - 0.22, 0.16, 0.36, 0.07)  # szczęka otwarta, potem cyknięcie
    if kl > 0:
        with u.obiekt("kalendarz", "rzecz", p=P_STR + 0.002):
            ile = sum(t >= q for q in cz["rok"])
            st.put(KL.spr("kalendarz", _kalendarz(ile=ile), crop=False, pad=0), 806 + 150 * (1 - kl), 142 - 300 * (1 - kl), P_STR + 0.002, w=214, anchor=(0.5, 0.0), z=0.3,
                   rot=4 + 20 * (1 - kl) + 2.2 * math.sin((t - jan) * 9) * math.exp(-3 * max(0, t - jan - 0.3)) + sum(1.6 * math.exp(-14 * (t - q)) for q in cz["rok"] if t >= q), shadow=(6, 8, 7, 0.45), blur=0)
        if jan + 1.05 < t < jan + 1.7:
            u.w_kadrze("kalendarz")
            u.napis("kalendarz", (0.06, 0.28, 0.94, 0.74), "1975", oprocz=("spinacz",))
    if fl >= 0.5:
        with u.obiekt("spinacz", "rzecz", p=P_STR + 0.003):
            st.put(KL.spr("spinacz", _spinacz(), crop=False, pad=0), 806, 158 - 8 * szcz, P_STR + 0.003, w=126, anchor=(0.5, 0.95), z=0.4, rot=4, sy=1 - 0.24 * szcz, shadow=(4, 6, 5, 0.45), blur=0)
        kreski(st, t, jan + 0.42, 806, 150, P_STR + 0.004, r=84, ile=9, trwa=0.2, od=180, do=360)
    if fl < 1:
        _karta(st, u, "kartka ochronna", _strona(ton=1), fl, P_STR + 0.004, 0.5)
    else:
        _karta(st, u, "kartka ochronna", _strona(ton=1), 0.985, P_STR + 0.001, 0.05)
    _karta(st, u, "okładka", _okladka_nr(), min(ok, 0.99), P_STR + (0.006 if ok < 1 else -0.003), 0.6 if ok < 1 else -0.25, w=660, h=832, y=SY0 - 12, tyl=_wnetrze())
    # światło lampy: szeroko → na kalendarz → zsuwa się po stronie na napis
    x = A.tor(t, (0.0, 560), (1.7, 660), (jan, 740), (jan + 0.5, 800), (ep - 1.05, 800), (ep + 0.05, 648))
    y = A.tor(t, (0.0, 330), (1.7, 380), (jan, 250), (jan + 0.5, 210), (ep - 1.05, 220), (ep + 0.05, TY + 40))
    r_ = A.tor(t, (0.0, 760), (1.7, 720), (jan + 0.4, 470), (ep - 1.05, 480), (ep + 0.1, 440))
    swieci(st, x, y, r_ * 1.7, P_STR + 0.03, alpha=0.17, barwa=(1.0, 0.86, 0.55))
    swiatlo(st, w, t, barwa=(1.04, 0.98, 0.88), dim=1.04, reflektor=(x, y, P_STR, r_, 0.62))


def cz_d_dwa():
    ep = sl("d_dwa", "Episode")
    N, koniec = 11, ep - 0.12
    # strony przyspieszają jak od przeciągu i urywają się na ostatniej
    return dict(strony=[-0.10 + koniec * (i / N) ** 0.72 for i in range(N)], koniec=koniec, najazd=koniec - 0.22, sprezynka=ep)


def s_d_dwa(st, w, t, T):
    cz = cz_d_dwa()
    ep, koniec, pocz = cz["sprezynka"], cz["koniec"], cz["strony"]
    N = len(pocz)
    kadr(st, t, T, "PO", na=(524, 540), ruch_="stoi", pf=P_STR, seed=3, drift=0.5, mnoznik=1.7, wstrzas=[(ep + 0.02, 8)])
    najazd(st, t, koniec - 0.22, (676, 408), P_STR, m=1.42, dl=0.3)  # szarpnięcie w prawo za ostatnią stroną
    scena_a(st, t)
    u = uk(st, t)
    with u.obiekt("scenariusz", "rzecz", p=P_STR - 0.004):
        st.put(KL.spr("spód okładki", okladka(660, 832, napis="", seed=33), crop=False, pad=0), GX - 6, SY0 - 14, P_STR - 0.004, w=674, anchor=(0.0, 0.0), z=-0.3, shadow=(14, 18, 16, 0.5), blur=0)
    _karta(st, u, "okładka", _okladka_nr(), 0.99, P_STR - 0.003, -0.25, w=660, h=832, y=SY0 - 12, tyl=_wnetrze())
    with u.obiekt("ostatnia strona", "rzecz", p=P_STR):
        st.put(KL.spr("ostatnia strona", _strona(ton=2), crop=False, pad=0), GX, SY0, P_STR, w=ST_W, anchor=(0.0, 0.0), z=0.0, shadow=(3, 4, 5, 0.3), blur=0)
    for i in range(N):
        dl = 0.34 - 0.014 * i
        k = A.gladko(A.okno(t, pocz[i], pocz[i] + dl))
        im = _strona(linie="tytul", numer="ONE") if i == 0 else _strona(ton=i % 5, linie="tekst")
        lezy = k >= 1
        _karta(st, u, f"strona {i}", im, min(k, 0.985), P_STR + (0.001 if lezy else 0.002), 0.05 + 0.004 * i if (lezy or k > 0.5) else 0.05 + 0.004 * (N - i), tyl=_strona(ton=i % 5))
    # EPISODE TWO na papierowej sprężynce
    dt = t - (ep - 0.03)
    if dt > 0:
        k = 1.0 - math.exp(-9.0 * dt) * math.cos(dt * 21) if dt < 1.1 else 1.0
        bx, by = 668, 560
        dl = 210 * max(0.05, k)
        rot = 5.0 * math.sin(dt * 13) * math.exp(-3.4 * dt) - 2.5
        gx, gy = bx + math.sin(math.radians(rot)) * dl, by - math.cos(math.radians(rot)) * dl
        cien_na(st, bx, by, 300, P_STR + 0.003, 0.5, sy=0.3, z=0.6)
        with u.obiekt("sprężynka", "rzecz", p=P_STR + 0.01):
            st.put(KL.spr("sprężynka", _sprezyna(), crop=False), bx, by + 6, P_STR + 0.01, w=78, anchor=(0.5, 1.0), sy=max(0.06, dl / 241 * 1.0), rot=rot, z=0.7, blur=0)
        with u.obiekt("tabliczka EPISODE TWO", "tekst" if dt > 0.35 else "znak", p=P_STR + 0.012):
            st.put(KL.spr("tabliczka", _karta_dwa(), crop=False, pad=0), gx, gy, P_STR + 0.012, w=430 * (0.35 + 0.65 * min(1.0, dt / 0.09)), anchor=(0.5, 0.62), rot=rot * 0.7, z=0.8,
                   shadow=(12, 26, 14, 0.42), blur=0)
        kreski(st, t, ep, bx, by - 150, P_STR + 0.011, r=250, ile=14, trwa=0.24)
    swieci(st, 660, 400, 1000, P_STR + 0.03, alpha=0.15, barwa=(1.0, 0.86, 0.55))
    swiatlo(st, w, t, barwa=(1.04, 0.98, 0.88), dim=1.04, reflektor=(650, 410, P_STR, 640, 0.6))


# ---------- wariant B: okładka stoi pionowo jak kurtyna ----------
BX, BY = 660, 632  # środek i dół okładki na deskach
FX, FY, FW, FH = 662, 136, 284, 122  # naklejka FOUR
OW, OH = 356, 148  # naklejka ONE pod spodem (większa: dlatego wystają rogi)


@KL.klocek
def _rog(strona=-1, seed=217):
    """Dolny róg naklejki ONE odcięty po przekątnej; przekątna leży poziomo u góry arkusza (oś, wokół której róg odskakuje)."""
    im = naklejka("ONE", OW, OH, seed=24, rozmiar=94)
    m = Image.new("L", im.size, 0)
    a = (0, OH * 0.10), (OW * 0.40, OH), (0, OH)
    pts = a if strona < 0 else tuple((OW - x, y) for x, y in a)
    KL.ImageDraw.Draw(m).polygon(pts, fill=255)
    im = im.copy()
    im.putalpha(KL.ImageChops.multiply(im.getchannel("A"), m))
    kat = math.degrees(math.atan2(OH * 0.90, OW * 0.40)) * (1 if strona < 0 else -1)
    ob = im.rotate(kat, resample=Image.BICUBIC, expand=True)
    return ob.crop(ob.getbbox())


ROG_KAT = math.degrees(math.atan2(OH * 0.90, OW * 0.40))


def _naklejki(st, u, t, lewy, prawy, zsuw):
    """FOUR na wierzchu, pod nią ONE. lewy, prawy — o ile rogi ONE wystają (0 schowany, 1 cały); zsuw — FOUR się przekrzywia."""
    p = P_LALKI_TLO
    with u.obiekt("naklejka ONE", "rzecz", p=p):
        st.put(KL.spr("naklejka ONE", naklejka("ONE", OW, OH, seed=24, rozmiar=94), crop=False, pad=0), FX, FY + 34 * zsuw, p, w=OW * (0.78 + 0.22 * zsuw), anchor=(0.5, 0.5), rot=3, z=0.10, shadow=(4, 5, 4, 0.4), blur=0)
        for s_, k in ((-1, lewy), (1, prawy)):
            if k <= 0.02:
                continue
            ox, oy = FX + s_ * (OW * 0.30), FY + OH * 0.05
            st.put(KL.spr(f"róg {s_}", _rog(s_), crop=False, pad=0), ox, oy, p, w=math.hypot(OW * 0.40, OH * 0.90), anchor=(0.5, 0.02), rot=-s_ * ROG_KAT + 3, sy=k, z=0.12, shadow=(3, 5 + 6 * k, 5, 0.45), blur=0)
    with u.obiekt("naklejka FOUR", "rzecz", p=p):
        st.put(KL.spr("naklejka FOUR", naklejka("FOUR", 300, 130, seed=25), crop=False, pad=0), FX - 14 * zsuw, FY - 70 * zsuw, p, w=FW, anchor=(0.5, 0.5), rot=-5 + 0.5 * zsuw, z=0.2, shadow=(5, 7 + 5 * zsuw, 6, 0.45), blur=0)


P_LALKI_TLO = P_LALKI - 0.03  # okładka stoi tuż za Lucasem


def scena_b(st, t):
    u = uk(st, t)
    with u.obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_KURT):
        st.put(KL.spr("kurtyna", kurtyna(), rim=0, crop=False, pad=0), CX, 250, P_KURT, w=2300, anchor=(0.5, 0.5), shadow=None)
    with u.obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 566, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=1.4, shadow=None)
    cien_na(st, BX + 30, BY + 4, 1240, P_LALKI_TLO - 0.004, 0.8, sy=0.10)
    with u.obiekt("okładka", "mebel", rzad="przy_scianie", p=P_LALKI_TLO):
        st.put(KL.spr("okładka stoi", okladka(980, 1160, napis="", seed=35), crop=False, pad=0), BX, BY, P_LALKI_TLO, w=980, anchor=(0.5, 1.0), shadow=(46, 10, 22, 0.5), blur=0)


def _sprezynuje(t, t0, dl=0.6, f=26, tlum=6.0):
    """Róg odskakuje: 0 → 1 z drganiem papieru."""
    if t < t0:
        return 0.0
    dt = t - t0
    return 1.0 - math.exp(-tlum * dt) * math.cos(dt * f)


def cz_d_pytanie():
    four, plan_, kon = max(0.40, sl("d_pytanie", "Star")), max(0.92, sl("d_pytanie", "ever")), koniec_kw("d_pytanie")  # od 25.12.2026: „So did Star Wars ever have a plan?”
    # lewy2 — lewy róg odskakuje drugi raz; v — dłonie na obu końcach; oba — oba rogi naraz
    return dict(four=four, plan=plan_, docisk=plan_ + 0.80, lewy2=kon + 0.02, v=kon + 0.42, oba=kon + 0.70)


def s_d_pytanie(st, w, t, T):
    cz = cz_d_pytanie()
    four, plan_, t_l2, t_v, t_oba = cz["four"], cz["plan"], cz["lewy2"], cz["v"], cz["oba"]
    H_ = 446
    od = 1.12 - 0.17 * A.gladko(A.okno(t, 0.0, T - 0.5))  # powolny odjazd do ciszy
    kadr(st, t, T, "PO", na=(662, 346 - 40 * A.gladko(A.okno(t, 0.0, T - 0.4))), ruch_="stoi", pf=P_LALKI, seed=4, drift=0.6, mnoznik=od)
    scena_b(st, t)
    u = uk(st, t)
    # rogi naklejki ONE
    docisk1, docisk2 = A.gladko(A.okno(t, four + 0.0, four + 0.22)), A.gladko(A.okno(t, plan_ + 0.80, plan_ + 0.98))
    lewy = (1.0 + 0.10 * math.sin(t * 17) * math.exp(-1.6 * t)) * (1 - docisk1)
    prawy = _sprezynuje(t, plan_) * (1 - docisk2)
    if t >= t_l2:
        lewy = _sprezynuje(t, t_l2) * (1 - A.gladko(A.okno(t, t_v - 0.05, t_v + 0.08)))
    if t >= t_oba:
        lewy = 1.12 * _sprezynuje(t, t_oba, f=30, tlum=5)
        prawy = 1.12 * _sprezynuje(t, t_oba, f=30, tlum=5)
    zsuw = A.ruch(A.okno(t, t_oba + 0.02, t_oba + 0.34), 0.0, 0.12)
    plasko = 1 - 0.95 * zsuw  # FOUR zsunięte: ONE rozprostowuje się i widać całe słowo
    _naklejki(st, u, t, max(0.0, lewy) * plasko, max(0.0, prawy) * plasko, zsuw)
    if t > t_oba + 0.6:
        u.napis("naklejka ONE", (0.24, 0.24, 0.76, 0.76), "ONE")
    kreski(st, t, plan_ + 0.02, FX + 130, FY + 86, P_LALKI - 0.02, r=70, ile=7, trwa=0.22, od=-20, do=120)
    for s_ in (-1, 1):
        kreski(st, t, t_oba + 0.02, FX + s_ * 130, FY + 86, P_LALKI - 0.02, r=74, ile=7, trwa=0.24, od=60 if s_ < 0 else -40, do=220 if s_ < 0 else 120)
    u.napis("naklejka FOUR", (0.08, 0.14, 0.92, 0.86), "FOUR")
    # Lucas: wchodzi w ruchu z lewej, przygładza, przebiega na drugą stronę, wraca na środek
    X1, X2, X3 = FX - 206, FX + 192, FX - 4
    x = A.tor(t, (-0.25, X1 - 130), (0.72, X1))
    flip, hop, lean = 1.0, 9.0 * (t < 0.72), 0.0
    if t > plan_ + 0.14:
        k = A.gladko(A.okno(t, plan_ + 0.14, plan_ + 0.72))
        x, hop, lean = X1 + (X2 - X1) * k, 13.0 * (k < 1), 9.0 * math.sin(math.pi * k)
        flip = A.zwrot(t, plan_ + 0.62, 1.0, -1.0, 0.16)
    if t > t_l2 + 0.06:
        k = A.gladko(A.okno(t, t_l2 + 0.06, t_v))
        x, hop, lean = X2 + (X3 - X2) * k, 10.0 * (k < 1), -7.0 * math.sin(math.pi * k)
        flip = -1.0
    lt, pt = (FX - 128, FY + 88), (FX + 126, FY + 76)
    suw = 16 * math.sin((t - four) * 9.5) * A.puls(t, four + 0.1, 0.1, 0.5, 0.2)  # przygładza: dłoń jeździ po rogu
    if t < plan_ + 0.1:
        przod, tyl = A.siega((lt[0] - 4 + suw, lt[1] - 2), t, four - 0.32, four + 0.02, four + 0.92, four + 1.2, 10), 8
        if t > four + 1.14:  # duma: ręce na biodrach
            przod = A.siega((x + 30, 656 - 0.40 * H_), t, four + 1.16, four + 1.44, kat0=10)
            tyl = A.siega((x - 34, 656 - 0.40 * H_), t, four + 1.2, four + 1.48, kat0=8, reka="tyl")
    elif t < t_l2 + 0.02:
        przod, tyl = A.siega((pt[0] - 8, pt[1] - 2), t, plan_ + 0.6, plan_ + 0.86, None, None, 24), 14
    else:
        # flip = -1: ręka przednia sięga w lewo, tylna w prawo
        kk = A.okno(t, t_l2 + 0.1, t_v)
        przod = A.siega((lt[0] + 22, lt[1] + 4), t, t_l2 + 0.08, t_v, None, None, 60)
        tyl = A.siega((pt[0] - 34, pt[1] + 10), t, t_l2 + 0.02, t_v, None, None, 60, reka="tyl") if kk > 0 else 60
    mina = [(0.0, "neutral"), (0.55, "zdziwienie"), (four - 0.2, "neutral"), (four + 0.62, "radosc"), (plan_ + 0.06, "strach"), (plan_ + 0.98, "neutral"), (t_l2 + 0.08, "strach"),
            (t_v + 0.06, "neutral"), (t_oba + 0.06, "strach"), (t_oba + 0.55, "zmeczenie")]
    u.lalka("Lucas", "lucas75", x, H_, y=656, flip=flip, hop=hop, lean=lean, przod=przod, tyl=tyl, lokiec=("przod", "tyl") if four + 1.14 < t < plan_ + 0.1 else ("dol", "dol"), mina=mina, wejscie=False,
            kiwa=-7 + 9 * A.gladko(A.okno(t, four + 1.1, four + 1.35)) + 7 * A.puls(t, four + 1.55, 0.12, 0.02, 0.2) if t < plan_ else (-5 if t < t_oba + 0.5 else 4), shadow=(70, -6, 12, 0.36))
    cien_na(st, x, 657, 190, P_LALKI - 0.002, 0.7, sy=0.16)
    # reflektor z lewej
    swieci(st, 250, 40, 1500, P_LALKI + 0.03, alpha=0.20, barwa=(1.0, 0.90, 0.66), sy=0.8)
    swiatlo(st, w, t, barwa=(1.03, 0.98, 0.92), dim=1.05, reflektor=(640, 300, P_LALKI, 780, 0.8))


# ---------- wariant C: trzy okładki jadą po szynach i nie pasują do siebie (d_trzy) ----------
O3 = (("GENERAL", (164, 40, 42), 0), ("ARTIST", (186, 70, 44), 1), ("SHE", (138, 34, 62), 2))
O3W, O3H, O3Y = 270, 356, 640


@KL.klocek
def _brzeg3(nr=0, w=O3W + 80, h=O3H, seed=241):
    """Okładka z brzegami jak w układance (każda inna, żadna nie pasuje do sąsiedniej), na niej naklejka z rolą."""
    txt, kol, _ = O3[nr]
    x0, x1 = 40, w - 40
    lewy = (((0, 0), (0, 1)), ((0, 0), (0, 0.22), (-30, 0.30), (0, 0.40), (0, 0.60), (30, 0.70), (0, 0.80), (0, 1)), ((0, 0), (0, 0.46), (-34, 0.52), (-34, 0.66), (0, 0.72), (0, 1)))[nr]
    prawy = (((0, 1), (0, 0.72), (34, 0.62), (26, 0.48), (0, 0.42), (0, 0)), ((0, 1), (0, 0.38), (30, 0.30), (30, 0.16), (0, 0.10), (0, 0)), ((0, 1), (0, 0)))[nr]
    pts = [(x0 + dx, 6 + (h - 12) * v) for dx, v in lewy] + [(x1 + dx, 6 + (h - 12) * v) for dx, v in prawy]
    if lewy[0][1] == 0:  # obieg: lewy brzeg z góry na dół, prawy z dołu na górę
        pass
    im = pogniec(KL.sklej(w, h, [(KL.P(pts), kol, dict(kind="gladki", edge=3, contrast=1.1, shade=0.12))], seed + nr), seed + nr, 0.7)

    def rys(d):
        d.rounded_rectangle([x0 + 30, 26, x1 - 30, h - 26], radius=8, outline=ZLOTO + (210,), width=4)
        for v in (0.12, 0.88):
            d.ellipse([w / 2 - 9, h * v - 9, w / 2 + 9, h * v + 9], fill=(196, 152, 74, 255), outline=(110, 78, 34, 255), width=2)
    KL.warstwa(im, rys)
    n = naklejka(txt, 196, 80, seed=60 + nr, rozmiar=42 if len(txt) > 5 else 54).rotate((3, -4, 2)[nr], resample=Image.BICUBIC, expand=True)
    im.alpha_composite(n, (int(w / 2 - n.size[0] / 2), int(h * 0.40 - n.size[1] / 2)))
    return im


@KL.klocek
def _pilnik(w=130, seed=251):
    """Pilnik do paznokci: metalowe ostrze i różowa rączka."""
    return KL.sklej(w, 22, [(KL.P([(w * 0.34, 5), (w * 0.94, 6), (w - 3, 11), (w * 0.94, 16), (w * 0.34, 17)]), (188, 192, 196), GL), (KL.P([(4, 6), (w * 0.36, 3), (w * 0.36, 19), (4, 16)]), (206, 104, 112), GL)], seed)


def cz_d_trzy():
    ma, di = sl("d_trzy", "master"), sl("d_trzy", "different")
    return dict(jada=0.0, zderzenie=ma + 0.02, odskok=ma + 0.12, pilnik=di - 0.1)


def s_d_trzy(st, w, t, T):
    """Trzy okładki zjeżdżają się po szynach, zderzają i nie pasują żadnym brzegiem; Lucas ukradkiem podpiłowuje jedną pilnikiem."""
    cz = cz_d_trzy()
    zd, pi = cz["zderzenie"], cz["pilnik"]
    pat = A.gladko(A.okno(t, pi - 0.4, pi + 0.1))
    kadr(st, t, T, "PO", na=(650 + 26 * pat, 424), ruch_="stoi", pf=P_LALKI, seed=20, drift=0.5, mnoznik=1.36 - 0.10 * A.gladko(A.okno(t, 0.1, zd + 0.3)) + 0.06 * pat, wejscie=(0, 20, 0.4), wstrzas=[(zd, 10)])
    u = uk(st, t)
    with u.obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_KURT):
        st.put(KL.spr("kurtyna", kurtyna(), rim=0, crop=False, pad=0), CX, 250, P_KURT, w=2300, anchor=(0.5, 0.5), shadow=None)
    with u.obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 566, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=1.4, shadow=None)
    klad(st, "szyna", drazek(), CX, O3Y + 12, P_LALKI - 0.02, w=2200, rodzaj="dekoracja", blur=0)
    q = A.okno(t, -0.30, zd) ** 1.6
    dt = max(0.0, t - zd)
    od = math.exp(-5 * dt) * math.sin(dt * 24)
    osi = A.gladko(A.okno(t, zd, zd + 0.3))
    X = [60 + (614 - O3W - 60) * q - 26 * osi - 10 * od, 620 + 0 * q, 1240 + (626 + O3W - 1240) * q + 128 * osi + 14 * od]
    YS = [O3Y, O3Y - (1 - q) * 270 - 4 * abs(od), O3Y]
    pily = A.okno(t, pi, pi + 0.1) * math.sin(t * 34)
    ROT = [-2.5 * osi + 3 * od, 1.6 * osi - 3 * od, 2.4 * osi - 3 * od + 0.4 * pily]
    P3 = P_LALKI - 0.012
    for i in (1, 0, 2):
        pp = P3 + 0.001 * i
        if YS[i] >= O3Y - 6:
            cien_na(st, X[i] + 14, O3Y + 4, O3W + 60, pp - 0.0005, 0.6, sy=0.08)
        else:
            for dx in (-80, 80):
                st.line([(X[i] + dx, -260), (X[i] + dx, YS[i] - O3H + 12)], pp - 0.0004, width=2.0, color=(196, 176, 130), alpha=0.8)
        klad(st, f"okładka {O3[i][0]}", _brzeg3(i), X[i], YS[i], pp, w=O3W + 80, rodzaj="rzecz", rot=ROT[i], cien=(12, 10, 14, 0.45))
        if zd + 0.4 < t < pi - 0.4:
            u.napis(f"okładka {O3[i][0]}", (0.26, 0.30, 0.74, 0.50), O3[i][0])
    for i, x in enumerate((620 - O3W / 2, 620 + O3W / 2)):
        kreski(st, t, zd, x, 470, P_LALKI + 0.004, r=110, ile=12, trwa=0.22)
        kurz(st, t, zd + 0.02 * i, x, O3Y, P_LALKI - 0.005, sila=1.1, ile=7, seed=5 + i)
    # Lucas wychodzi zza trzeciej okładki w szparę i podpiłowuje jej wystający ząb
    LB = X[2] - O3W / 2 - 20  # ząb lewego brzegu trzeciej okładki
    oglada = A.puls(t, pi + 0.42, 0.08, 0.22, 0.10)
    if t > zd + 0.3:
        r = A.chod(t, (zd + 0.3, 1000), (pi - 0.22, 826))

        def przod(s):
            a = A.dlon_z_kata(s, 24)
            k = A.gladko(A.okno(t, pi - 0.35, pi - 0.05)) * (1 - 0.55 * oglada)
            c = (LB - 22 + 11 * pily, 508 + 9 * pily)
            return a[0] + (c[0] - a[0]) * k, a[1] + (c[1] - a[1]) * k
        fl = -1.0 if t < pi - 0.4 or oglada > 0.5 else 1.0
        L = u.lalka("Lucas", "lucas75", r["x"], 330, y=O3Y + 4, flip=fl, hop=r["hop"], lean=6 * A.okno(t, pi - 0.3, pi) * fl, przod=blisko(przod) if fl > 0 else 12, tyl=10, rece=0.004 if fl > 0 else 0.0, glebia=-0.55,
                    mina=[(0, "neutral"), (pi + 0.38, "strach"), (pi + 0.8, "neutral")], wejscie=False, kiwa=6, twarz_zakryta=t < pi - 0.2)
        if t > pi - 0.4 and fl > 0:
            hx, hy = L["przod"]["dlon"]
            klad(st, "pilnik", _pilnik(), hx, hy, P_LALKI + 0.001, w=78, anchor=(0.16, 0.5), rot=-14, z=0.06)
        for i in range(10):  # czerwone opiłki
            q = (t * 2.0 + i * 0.37) % 1.0
            if t > pi + q * 0.5:
                klad(st, f"opiłek {i}", _opilek(i % 3), LB - 6 - 22 * q + 8 * math.sin(i * 3), 512 + 128 * q ** 1.6, P_LALKI + 0.0012, w=9, anchor=(0.5, 0.5), rot=300 * q + i * 40, cien=None)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.0, 1.0, 1.0), dim=1.16)


@KL.klocek
def _opilek(i=0, seed=253):
    return KL.sklej(14, 14, [(KL.P([(2, 5 + i), (11, 2), (12, 9), (4, 12)]), (138, 34, 62), dict(kind="gladki", cien=0))], seed + i)


# =====================================================================================================================
# WARIANT D — OKŁADKA NA STOLE, PATRZYMY Z BRZEGU STOŁU, 1977 (kurtz_srodek)
# =====================================================================================================================
D_X, D_Y0, D_Y1 = 640, 322, 566  # okładka w skrócie: środek, dalszy i bliższy brzeg


@KL.klocek
def _tlo_d(w=2300, h=1000, seed=261):
    """Ciemna montażownia w tle, nieostra: oliwka i smugi taśm."""
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (66, 66, 38), TLO)] + [(KL.R(x, 0, x + 26, 300 + (x * 37) % 180), (150, 98, 40), GL) for x in range(60, w, 176)], seed)
    return im


@KL.klocek
def _stol_d(w=1500, h=420, seed=263):
    """Blat stołu montażowego w skrócie: dalszy brzeg węższy, z przodu gruba krawędź."""
    k = (150, 106, 66)
    im = KL.sklej(w, h, [(KL.P([(170, 4), (w - 170, 4), (w - 6, h - 60), (6, h - 60)]), k, dict(edge=2, contrast=0.8)), (KL.P([(6, h - 62), (w - 6, h - 62), (w - 6, h - 4), (6, h - 4)]), KL.sh(k, 0.74), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: [d.line([(w / 2 + (x - w / 2) * 0.78, 8), (x, h - 66)], fill=KL.sh(k, 0.80) + (170,), width=3) for x in range(40, w, 118)])


@KL.klocek
def _okladka_d(w=620, h=300, seed=265):
    """Czerwona okładka w skrócie: naklejka EPISODE u góry, puste miejsce z resztką kleju pod nią."""
    im = KL.sklej(w, h, [(KL.P([(66, 8), (w - 66, 8), (w - 3, h - 6), (3, h - 6)]), CZERWIEN_CIEN, GL2), (KL.P([(70, 3), (w - 70, 3), (w - 8, h - 16), (8, h - 16)]), CZERWIEN, dict(edge=3)), (KL.P([(w * 0.33, 30), (w * 0.67, 30), (w * 0.685, 82), (w * 0.315, 82)]), BIEL, GL2)], seed)

    def rys(d):
        d.line([(92, 16), (w - 92, 16), (w - 38, h - 30), (38, h - 30), (92, 16)], fill=ZLOTO + (255,), width=4)
        pisz(d, (w / 2, 57), "EPISODE", 42, INKAUST)
        for x, y in ((0.40, 0.46), (0.60, 0.47), (0.41, 0.74), (0.59, 0.73)):
            d.ellipse([w * x - 9, h * y - 4, w * x + 9, h * y + 4], fill=(196, 92, 88, 200))
    return KL.warstwa(im, rys)


@KL.klocek
def _cyfra_d(txt="III", w=190, h=130, seed=267):
    """Wycięta z papieru rzymska cyfra na kremowym kartoniku."""
    im = KL.sklej(w, h, [(KL.P([(8, 6), (w - 10, 3), (w - 4, h - 7), (4, h - 4)]), BIEL, GL2)], seed)
    pisz(ImageDraw.Draw(im), (w / 2, h * 0.53), txt, 92, (150, 34, 40))
    return im


def cz_kurtz_srodek():
    th, fo, fi = sl("kurtz_srodek", "three"), sl("kurtz_srodek", "four"), sl("kurtz_srodek", "five")
    return dict(zjazd=[th + 0.05, fi - 0.22, koniec_kw("kurtz_srodek") + 0.12], klade=[-0.4, fo + 0.10, fi + 0.12])


def s_kurtz_srodek(st, w, t, T):
    """Lucas przyciska do okładki III, Kurtz podaje IV i V; każda po kolei odkleja się i zjeżdża na brzeg stołu."""
    cz = cz_kurtz_srodek()
    zj, kl = cz["zjazd"], cz["klade"]
    klep = max(A.puls(t, q, 0.16, 0.02, 0.12) for q in (0.04, 0.46, 0.88, kl[1] + 0.25, kl[2] + 0.45, kl[2] + 1.1))  # dociska cyfrę dłonią
    st_ = sum(A.puls(t, q + 0.05, 0.12, 0.10, 0.30) for q in zj)
    kadr(st, t, T, "PO", na=(640 + 6 * math.sin(t), 422 + 14 * st_), ruch_="stoi", pf=P_LALKI, seed=34, drift=0.4, mnoznik=1.30 + 0.05 * A.gladko(A.okno(t, 0, T - 1)), wejscie=(36, 0, 0.35), wstrzas=[(q + 0.42, 3) for q in zj])
    u = uk(st, t)
    tlo(st, _tlo_d(), p=P_SC)
    lampa(st, t, 640, KL.lampa("klosz", (150, 120, 60)), h=120, seed=11, w_swiatla=700, alpha=0.32)
    klad(st, "stół", _stol_d(), CX, 726, P_BLAT, w=1360, sy=1.075, rodzaj="mebel", rzad="lalki")
    klad(st, "okładka", _okladka_d(), D_X, D_Y1, P_BLAT + 0.0003, w=500, cien=(6, 8, 9, 0.45))
    cx_, cy_ = D_X, 480  # miejsce na cyfrę
    laduje = ((452, 614), (646, 622), (838, 614))
    poz = {}
    for i, txt in enumerate(("III", "IV", "V")):
        a, b = zj[i], zj[i] + 0.55
        if t < kl[i] - 0.30 and i > 0:
            continue
        if t < kl[i]:  # Kurtz niesie ją nad okładkę
            q = A.gladko(A.okno(t, kl[i] - 0.30, kl[i]))
            x, y, r_, p_ = 820 + (cx_ - 820) * q, 408 + (cy_ - 408) * q - 26 * math.sin(math.pi * q), 14 * (1 - q), P_BLAT + 0.0026
        elif t < a:
            dr = A.okno(t, a - 0.16, a)
            x, y, r_, p_ = cx_, cy_ + 5 * dr, (-2, 2, -1)[i] + 3 * dr * math.sin(t * 40), P_BLAT + 0.0007
        else:
            q = A.okno(t, a, b) ** 1.7
            od = 6 * math.exp(-7 * max(0, t - b)) * math.sin(max(0, t - b) * 24) if t > b else 0
            x, y, r_, p_ = cx_ + (laduje[i][0] - cx_) * q, cy_ + (laduje[i][1] - cy_) * q, (-2, 2, -1)[i] + (-11, 5, 12)[i] * q + od, P_BLAT + 0.0009 + 0.0002 * i
        poz[i] = (x, y)
        klad(st, f"cyfra {txt}", _cyfra_d(txt), x, y, p_, w=138 + 12 * A.okno(t, a, b), sy=0.80 + 0.12 * A.okno(t, a, b), anchor=(0.5, 0.5), rot=r_, cien=(4, 6, 6, 0.42))
        if kl[i] + 0.05 < t < a - 0.1:
            u.napis(f"cyfra {txt}", (0.10, 0.12, 0.90, 0.88), txt)
        for j in range(3):  # klej puszcza
            q = A.okno(t, a - 0.02, a + 0.24)
            if 0 < q < 1:
                st.line([(cx_ - 40 + 40 * j, cy_ + 20), (x - 40 + 40 * j, y - 30)], P_BLAT + 0.0008, width=2.0, color=(226, 206, 150), alpha=0.8 * (1 - q))
    # Lucas z lewej przyciska, Kurtz z prawej podaje
    wol = lambda i: (t < zj[i])
    akt = 0 if t < zj[0] + 0.2 else 1 if t < zj[1] + 0.2 else 2

    def lucas(s):
        g = (cx_ - 122, cy_ - 38)
        c = (cx_ - 58, cy_ - 30 - 34 * klep)
        k = max(A.gladko(A.okno(t, kl[i] - 0.05, kl[i] + 0.15)) * (1 - A.gladko(A.okno(t, zj[i] - 0.05, zj[i] + 0.2))) for i in range(3))
        if t > zj[2]:  # goni ostatnią, za późno
            k2 = A.puls(t, zj[2] + 0.05, 0.25, 0.25, 0.4)
            return g[0] + (cx_ - 84 - g[0]) * k2, g[1] + (cy_ + 6 - g[1]) * k2
        return g[0] + (c[0] - g[0]) * k, g[1] + (c[1] - g[1]) * k

    def kurtz(s):
        g = (820, 414)
        for i in (1, 2):
            if kl[i] - 0.32 < t < kl[i] + 0.35 and i in poz:
                k = 1 - A.gladko(A.okno(t, kl[i] + 0.02, kl[i] + 0.35))
                c = (poz[i][0] + 62, poz[i][1] - 14)
                return g[0] + (c[0] - g[0]) * k, g[1] + (c[1] - g[1]) * k
        return g[0] + 5 * math.sin(t * 5), g[1] + 4 * math.cos(t * 4)
    # zapas cyfr w drugiej ręce Kurtza
    L = u.lalka("Lucas", "lucas77", 398, 410, y=584, flip=1.0, rzad="za_meblem", lean=15 + 3 * st_ - 3 * klep, przod=blisko(lucas), tyl=blisko((484, 420), "tyl"), rece=0.0172, mina=[(0, "radosc"), (zj[0] + 0.1, "zdziwienie"), (zj[1] + 0.1, "zlosc"), (zj[2] + 0.1, "zmeczenie")], wejscie=False, kiwa=4 + 5 * st_ + 5 * klep)
    kapelusz_na(st, t, L, stempel_=True)
    K = u.lalka("Gary Kurtz", "kurtz", 868, 410, y=598, flip=-1.0, rzad="za_meblem", lean=13 + 3 * st_, przod=blisko(kurtz), tyl=blisko((806, 424), "tyl"), rece=0.0172, mina=[(0, "neutral"), (kl[1] - 0.2, "radosc"), (zj[1] + 0.1, "zdziwienie"), (zj[2] + 0.1, "zdziwienie")], wejscie=False, kiwa=8 + 5 * st_)
    for i, txt in ((1, "IV"), (2, "V")):
        if t < kl[i] - 0.30:
            klad(st, f"zapas {txt}", _cyfra_d(txt), 826 + 6 * i + 7 * math.sin(t * 7 + 2 * i), 406 + 5 * i, P_BLAT + 0.0024 - 0.0002 * i, w=104, sy=0.8, anchor=(0.5, 0.5), rot=14 - 9 * i + 2 * math.sin(t * 4), cien=(3, 4, 4, 0.4))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.06, 1.0, 0.90), dim=1.12)


# =====================================================================================================================
# WARIANT E — DWIE STRONY TYTUŁOWE, ZA NIMI PÓŁKA Z CYFRAMI, KWIECIEŃ 1978 (d_skok, liczenie)
# =====================================================================================================================
E1, E2, EY_, EW = 404, 758, 648, 326  # środki stron, dół, szerokość
E_NR = 0.50  # wysokość numeru na stronie (ułamek)


@KL.klocek
def _strona_e(w=640, h=820, seed=281):
    """Strona tytułowa: EPISODE z maszyny, niżej zatarte wiersze; miejsce na numer zostaje puste."""
    im = _strona(w, h, linie="", seed=seed).copy()
    for i, ch in enumerate("EPISODE"):
        im.alpha_composite(litera(ch, 96, False, seed=i), (int(w / 2 + (i - 3) * 66 - litera(ch, 96, False, seed=i).size[0] / 2), int(h * 0.24)))
    r = np.random.default_rng(seed)

    def rys(d):
        for y, dl in ((528, 300), (560, 220)):
            x = w / 2 - dl / 2
            while x < w / 2 + dl / 2:
                q = r.uniform(24, 70)
                d.rounded_rectangle([x, y, min(x + q, w / 2 + dl / 2), y + 12], 4, fill=(120, 112, 108, 90))
                x += q + 14
    return KL.warstwa(im, rys)


@KL.klocek
def _numer_e(txt="TWO"):
    im = Image.new("RGBA", (96 * len(txt), 150), (0, 0, 0, 0))
    for i, ch in enumerate(txt):
        li = litera(ch, 128, True, seed=20 + i)
        im.alpha_composite(li, (int(96 * (i + 0.5) - li.size[0] / 2), int(75 - li.size[1] / 2)))
    return im


@KL.klocek
def _cyfra_e(txt="THREE", w=212, h=112, seed=283):
    """Karta z numerem słownie, tą samą czcionką co okładki; stoi na półce. Bez tekstu — czysty tył."""
    im = KL.sklej(w, h, [(KL.R(4, 8, w - 4, h - 3), (240, 228, 200), dict(edge=3, shade=0.12))], seed)
    if txt:
        pisz(ImageDraw.Draw(im), (w / 2, h / 2 + 5), txt, 54, (150, 34, 40))
    return im


@KL.klocek
def _polka_e(w=360, h=40, seed=285):
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, 22), (140, 96, 58), dict(edge=2)), (KL.P([(50, 20), (74, 20), (50, h - 2)]), (110, 74, 46), GL), (KL.P([(w - 50, 20), (w - 74, 20), (w - 50, h - 2)]), (110, 74, 46), GL)], seed)


def scena_e(st, t):
    u = uk(st, t)
    with u.obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_KURT):
        st.put(KL.spr("kurtyna", kurtyna(), rim=0, crop=False, pad=0), CX, 250, P_KURT, w=2300, anchor=(0.5, 0.5), shadow=None)
    with u.obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 580, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=1.4, shadow=None)


def cz_d_skok():
    ap, tw, fi = sl("d_skok", "april"), sl("d_skok", "two", 2), sl("d_skok", "five")
    return dict(daty=(0.34, ap + 0.02), two=tw, odwraca=(tw + 0.14, tw + 0.44), five=fi + 0.02, spada=fi + 0.98)


def s_d_skok(st, w, t, T):
    """Datownik stempluje obie strony tą samą datą; na lewej zapala się TWO, na półce odwracają się THREE i FOUR, a Lucas wbija pięścią FIVE i obie spadają."""
    cz = cz_d_skok()
    da, tw, fi, sp = cz["daty"], cz["two"], cz["five"], cz["spada"]
    P5 = P_LALKI - 0.02
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 452), (0.8, 470), (da[1] - 0.05, 620), (tw, 604), (T, 606)), 394), ruch_="stoi", pf=P5, seed=46, drift=0.4, mnoznik=A.tor(t, (0, 1.42), (0.8, 1.40), (da[1] - 0.05, 1.24), (tw, 1.27), (T, 1.25)), wejscie=(0, -40, 0.3), wstrzas=[(da[0], 6), (da[1], 6), (fi, 11)])
    najazd(st, t, fi + 0.14, (586, 330), P5, m=1.34, dl=0.30, t1=sp + 0.95, dl1=0.4)
    scena_e(st, t)
    u = uk(st, t)
    ud = math.exp(-6 * (t - fi)) * math.sin((t - fi) * 34) if t > fi else 0.0
    chw = math.sin((t - fi) * 15) * (0.35 + 0.65 * A.okno(t, fi + 0.2, sp)) if t > fi else 0.0  # cyfry chwieją się na brzegu półki, zanim spadną
    # półka z cyframi między stronami; od uderzenia pęka zawias
    PX, PY = 581, 214
    klad(st, "półka", _polka_e(), PX, PY, P_KURT + 0.05, w=310, rodzaj="mebel", rzad="podloga", anchor=(0.5, 0.0), rot=3.5 * ud, blur=0, cien=(8, 10, 10, 0.4))
    for i, (txt, dx, t0, xk, rk) in enumerate((("THREE", -77, sp, -150, -62), ("FOUR", 77, sp + 0.34, 146, 48))):
        y, tu = spada(t, t0, PY + 4, 664, g=2700.0, odbicie=0.10)
        q = A.okno(t, t0, tu)
        ob = A.okno(t, cz["odwraca"][i] - 0.10, cz["odwraca"][i] + 0.10)  # liczy po kolei: TWO, potem THREE, potem FOUR; wcześniej widać czysty tył
        klad(st, f"cyfra {txt}", _cyfra_e(txt if ob > 0.5 else ""), PX + dx * (1 - q * 0.62), y - (3 * abs(ud) if q == 0 else 0), P_KURT + 0.052 if q == 0 else P_LALKI - 0.004 + 0.001 * i, w=148, sx=max(0.08, abs(math.cos(math.pi * ob))), rot=rk * q * (0.9 + 0.1 * math.cos(9 * max(0, t - tu)) * math.exp(-5 * max(0, t - tu))) + (0 if q else (4.5, -4.5)[i] * chw), rodzaj="rzecz", blur=0, cien=(5, 7, 7, 0.45), **(dict(rzad="podloga") if q == 0 else {}))
        kurz(st, t, tu, PX + dx * 0.38, 672, P_LALKI, sila=0.7, ile=6, seed=20 + i)
    for i, (x, d0) in enumerate(((E1, da[0]), (E2, da[1]))):
        odb = 1.6 * math.exp(-9 * (t - d0)) * math.sin((t - d0) * 40) if t > d0 else 0
        klad(st, f"strona {i + 1}", _strona_e(seed=281 + i), x, EY_, P5, w=EW, rodzaj="mebel", rzad="przy_scianie", rot=(-1.2, 1.4)[i] + odb + (0.9 * ud if i else 0.3 * ud), blur=0, cien=(12, 12, 14, 0.45))
        if stempluje(st, t, d0, "datownik", x + (-26, 26)[i], EY_ - 76, P5 + 0.006, w=150, skad=520, nitka=True):
            klad(st, f"data {i + 1}", _data_e(), x + (-26, 26)[i], EY_ - 88, P5 + 0.0004, w=214, anchor=(0.5, 0.5), rot=-3 + 5 * i, cien=None)
            if t > d0 + 0.5:
                u.napis(f"data {i + 1}", (0.06, 0.1, 0.94, 0.9), "APRIL 1978", oprocz=("Lucas",))
        kreski(st, t, d0, x, EY_ - 88, P5 + 0.007, r=120, ile=10, trwa=0.18)
    NY = EY_ - EW * 820 / 640 * (1 - E_NR)
    # TWO zapala się na lewej
    if t > tw - 0.02:
        q = A.ruch(A.okno(t, tw - 0.02, tw + 0.14), 0.0, 0.25)
        klad(st, "numer TWO", _numer_e("TWO"), E1, NY, P5 + 0.0006, w=196 * (0.8 + 0.2 * q), anchor=(0.5, 0.5), rodzaj="znak", cien=None, alpha=min(1, 2 * q))
        swieci(st, E1, NY, 420, P5 + 0.004, alpha=0.14 + 0.22 * A.puls(t, tw, 0.05, 0.05, 0.5), barwa=(1.0, 0.84, 0.46), sy=0.7)
        kreski(st, t, tw, E1, NY, P5 + 0.007, r=130, ile=12, trwa=0.22)
        u.napis("numer TWO", (0.03, 0.1, 0.97, 0.9), "TWO")
    # Lucas niesie naklejkę FIVE i wbija ją pięścią
    wch = A.chod(t, (-0.4, 1290), (1.3, 972), (2.4, 972))
    zam = A.gladko(A.okno(t, tw + 0.1, fi - 0.14)) - A.okno(t, fi - 0.10, fi) ** 1.5 * 1.0
    przy = t >= fi
    NX2 = E2 + 4

    def przod(s):
        g = s["punkt"](238, 318)
        g = (g[0] + 6 * math.sin(t * 5), g[1] + 5 * math.sin(t * 6.3))
        gora = s["punkt"](214, 96)
        k = A.gladko(A.okno(t, tw + 0.1, fi - 0.2))
        a = (g[0] + (gora[0] - g[0]) * k, g[1] + (gora[1] - g[1]) * k)
        u_ = A.okno(t, fi - 0.12, fi) ** 1.6
        od = A.gladko(A.okno(t, fi + 0.5, fi + 0.85))
        c = (NX2 + 58, NY + 4)
        c = (c[0] + (g[0] - c[0]) * od, c[1] + (g[1] - c[1]) * od)
        return a[0] + (c[0] - a[0]) * u_, a[1] + (c[1] - a[1]) * u_
    L = u.lalka("Lucas", "lucas78", wch["x"] - 40 * A.gladko(A.okno(t, fi - 0.16, fi)), 392, y=STOPY - 14, flip=-1.0, hop=wch["hop"], lean=2 - 7 * max(0, zam) + 13 * A.okno(t, fi - 0.12, fi) * (1 - A.gladko(A.okno(t, fi + 0.4, fi + 0.9))), przod=blisko(przod), tyl=14, mina=[(0, "neutral"), (tw, "zdziwienie"), (tw + 0.4, "zlosc"), (sp + 0.1, "strach")], wejscie=False, kiwa=-6 * A.okno(t, sp, sp + 0.2) + 3 * math.sin(t * 2.5), nogi=None)
    if przy:
        klad(st, "naklejka FIVE", naklejka("FIVE", 300, 130), NX2, NY, P5 + 0.0008, w=204, anchor=(0.5, 0.5), rot=-3 + 1.5 * ud, cien=(4, 5, 5, 0.4))
        u.napis("naklejka FIVE", (0.08, 0.12, 0.8, 0.88), "FIVE", oprocz=("Lucas",))
    else:
        hx, hy = L["przod"]["dlon"]
        ob = A.okno(t, fi - 0.62, fi - 0.36)  # do tej chwili widać tylko odwrót naklejki
        klad(st, "naklejka FIVE", naklejka("FIVE" if ob > 0.5 else "", 300, 130), hx - 54, hy - 4, L["p"] + 0.0010, w=204 * 0.80, sx=max(0.08, abs(math.cos(math.pi * ob))), anchor=(0.5, 0.5), rot=-6 + 4 * math.sin(t * 4), cien=(4, 5, 5, 0.4))
    kreski(st, t, fi, NX2, NY, P_LALKI + 0.004, r=150, ile=13, trwa=0.22)
    kurz(st, t, fi, E2, EY_ - 10, P5 + 0.004, sila=1.2, ile=10, seed=46)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.93), dim=1.05)


@KL.klocek
def _data_e(w=300, h=74):
    """Odcisk datownika: APRIL 1978 w ramce."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 5, h - 5], 8, outline=STEMPEL + (255,), width=5)
    pisz(d, (w / 2, h / 2 + 2), "APRIL 1978", 42, STEMPEL)
    return tusz(im, 0.35, 47)


# --------------------------------------------------------------------------------------------------- liczenie
def cz_liczenie():
    ol, fo = sl("liczenie", "old"), sl("liczenie", "four")
    return dict(staja=0.95, klania=ol + 0.05, leci=fo - 0.98, siada=fo + 0.04)


def s_liczenie(st, w, t, T):
    """Dwie okładki na nitkach dojeżdżają do siebie: prawa ma FIVE, lewa kłania się i czeka, aż z góry sfrunie karteczka FOUR."""
    cz = cz_liczenie()
    s0, kl, le, si = cz["staja"], cz["klania"], cz["leci"], cz["siada"]
    P5 = P_LALKI - 0.01
    kadr(st, t, T, "PO", na=(640 - 74 * A.gladko(A.okno(t, 1.2, si)), 408), ruch_="stoi", pf=P5, seed=48, drift=0.4, mnoznik=1.24 + 0.22 * A.gladko(A.okno(t, 1.0, si)), wejscie=(0, 0, 0.3), wstrzas=[(s0, 4), (si, 3)])
    scena_e(st, t)
    u = uk(st, t)
    dj = A.okno(t, -0.25, s0) ** 1.3
    odb = math.exp(-6 * (t - s0)) * math.sin((t - s0) * 24) if t > s0 else 0
    X1, X2 = 210 + (462 - 210) * dj - 7 * odb, 1070 + (818 - 1070) * dj + 7 * odb
    uk_ = A.ruch(A.okno(t, kl, kl + 0.42), 0.08, 0.05) * (1 - A.gladko(A.okno(t, kl + 0.95, kl + 1.4)))
    rot1 = 5 * (1 - dj) + 2.4 * odb + 13 * uk_ + 1.2 * math.sin(t * 2.6)
    rot2 = -5 * (1 - dj) - 2.4 * odb + 1.0 * math.sin(t * 2.2 + 1)
    W_, H_ = 320, 420
    YD = 640
    for nz, x, rot, sq in (("okładka czwarta", X1, rot1, uk_), ("okładka piąta", X2, rot2, 0)):
        for dx in (-90, 90):
            r_ = math.radians(rot)
            xx, yy = x + dx * math.cos(r_) + (H_ - 6) * math.sin(r_), YD + dx * math.sin(r_) - (H_ - 6) * math.cos(r_) * (1 - 0.05 * sq)
            st.line([(x + dx * 0.9, -120), (xx, yy)], P5 - 0.0004, width=2.4, color=(224, 206, 168), alpha=0.9)
        klad(st, nz, okladka(640, 840, seed=31 if nz.endswith("ta") and "piąta" in nz else 37), x, YD, P5, w=W_, rot=rot, sy=1 - 0.05 * sq, rodzaj="mebel", rzad="przy_scianie", blur=0, cien=(12, 12, 14, 0.45))

    def na(x, rot, u_, v, sq=0.0):
        r_ = math.radians(rot)
        dx, dy = W_ * (u_ - 0.5), -H_ * (1 - v) * (1 - 0.05 * sq)
        return x + dx * math.cos(r_) - dy * math.sin(r_), YD + dx * math.sin(r_) + dy * math.cos(r_)
    V = 0.62
    nx, ny = na(X2, rot2, 0.545, V)
    klad(st, "naklejka FIVE", naklejka("FIVE", 300, 130), nx, ny, P5 + 0.0006, w=196, anchor=(0.5, 0.5), rot=rot2 - 2, cien=(3, 4, 4, 0.4))
    if t > 0.3:
        u.napis("naklejka FIVE", (0.08, 0.12, 0.92, 0.88), "FIVE")
    mx, my = na(X1, rot1, 0.545, V, uk_)
    klad(st, "puste miejsce", _puste_e(), mx, my, P5 + 0.0004, w=196, anchor=(0.5, 0.5), rot=rot1, rodzaj="dekoracja", cien=None)
    # nitka z kalendarza spina obie okładki
    a, b = na(X1, rot1, 0.98, 0.20, uk_), na(X2, rot2, 0.02, 0.20)
    zw = 70 * (1 - dj) * 0 + 26 * (1 - abs(odb)) * dj + 6
    st.line([(a[0] + (b[0] - a[0]) * i / 14, a[1] + (b[1] - a[1]) * i / 14 + zw * math.sin(math.pi * i / 14)) for i in range(15)], P5 + 0.0010, width=3.4, color=(206, 60, 52), alpha=1.0)
    for x, y in (a, b):
        klad(st, f"szpilka {int(x > 640)}", _szpilka_e(), x, y, P5 + 0.0012, w=20, anchor=(0.5, 0.5), cien=(2, 3, 3, 0.4))
    # karteczka FOUR sfruwa wahadłem
    if t > le:
        q = A.okno(t, le, si)
        f = 1 - q
        x = mx + 120 * math.sin(q * 3.1 * math.pi) * f ** 0.8 + 24 * f
        y = 60 + (my - 60) * (q ** 1.15)
        kr = A.ruch(A.okno(t, si + 0.22, si + 0.5), 0.0, 0.3)  # w oddechu przekrzywia się i zostaje
        klad(st, "karteczka FOUR", naklejka("FOUR", 300, 130, seed=27), x + 3 * kr, y + 5 * kr, P5 + 0.0030 if q < 1 else P5 + 0.0008, w=196, anchor=(0.5, 0.5), rot=34 * math.cos(q * 3.1 * math.pi) * f + rot1 * q - 9 * kr, sy=1 - 0.35 * f * abs(math.sin(q * 9)), cien=(4 + 14 * f, 5 + 22 * f, 5 + 8 * f, 0.4))
        if t > si + 0.05:
            u.napis("karteczka FOUR", (0.08, 0.12, 0.92, 0.88), "FOUR")
        kreski(st, t, si, mx, my, P_LALKI + 0.004, r=130, ile=10, trwa=0.2)
    rampa(st)
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.93), dim=1.05)


@KL.klocek
def _puste_e(w=300, h=130, seed=291):
    """Puste miejsce po numerze: ślad kleju z rogami."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([4, 4, w - 5, h - 5], 6, fill=(90, 16, 24, 110))
    for i in range(0, w - 20, 26):
        for y in (4, h - 8):
            d.line([(8 + i, y), (22 + i, y)], fill=(236, 200, 160, 235), width=4)
    for i in range(0, h - 20, 26):
        for x in (4, w - 8):
            d.line([(x, 10 + i), (x, 24 + i)], fill=(236, 200, 160, 235), width=4)
    return im


@KL.klocek
def _szpilka_e(d_=40, kol=(206, 60, 52)):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([3, 3, d_ - 4, d_ - 4], fill=kol + (255,), outline=KL.sh(kol, 0.6) + (255,), width=3)
    d.ellipse([10, 8, 20, 17], fill=(255, 226, 214, 230))
    return im


# =====================================================================================================================
# WARIANT F — UCHYLONA OKŁADKA EPISODE ONE, W ŚRODKU BIAŁE STRONY (d_notatki)
# =====================================================================================================================
@KL.klocek
def _teczka_f(w=300, h=216, seed=295):
    """Cienka teczka NOTES (ta sama, co na sznurku w magazynie)."""
    k = (222, 184, 122)
    im = KL.sklej(w, h, [(KL.P([(4, 36), (24, 4), (124, 4), (141, 34), (w - 4, 34), (w - 4, h - 3), (4, h - 3)]), KL.sh(k, 0.86), dict(edge=2)), (KL.R(4, 48, w - 4, h - 3), k, dict(edge=2, shade=0.08))], seed)
    KL.napis(ImageDraw.Draw(im), (w / 2, h * 0.60), "NOTES", 68, (66, 38, 26), waga=900)
    return im


@KL.klocek
def _wnetrze_f():
    """Wewnętrzna strona okładki z teczką w kieszeni; arkusz jest rysowany lustrzanie, żeby po obrocie karty napis był prosty."""
    im = _wnetrze().copy()
    te = _teczka_f().transpose(Image.FLIP_LEFT_RIGHT)
    im.alpha_composite(te, (170, 330))
    return im


def cz_d_notatki():
    sc, inv = sl("d_notatki", "scripts"), sl("d_notatki", "invented")
    return dict(wsuwa=0.86, uchyla=sc - 0.04, otwarta=sc + 0.98, strona2=inv - 0.08, strona3=inv + 0.52)


def s_d_notatki(st, w, t, T):
    """Cienka teczka wsuwa się pod okładkę EPISODE ONE; Lucas otwiera ją jak drzwi, a w środku same białe strony, które świecą."""
    cz = cz_d_notatki()
    ws, uc, ow, s2, s3 = cz["wsuwa"], cz["uchyla"], cz["otwarta"], cz["strona2"], cz["strona3"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 744), (uc, 700), (ow, 660), (s2, 668)), 424), ruch_="stoi", pf=P_STR, seed=55, drift=0.4, mnoznik=A.tor(t, (0, 1.16), (uc, 1.20), (ow, 1.14), (T, 1.34)), wejscie=(40, 0, 0.35))
    scena_a(st, t)
    u = uk(st, t)
    # okładka uchyla się o włos, żeby wpuścić teczkę, potem otwiera się jak drzwi
    szp = 0.075 * A.puls(t, 0.02, 0.30, 0.34, 0.24)
    ot = A.gladko(A.okno(t, uc, ow))
    ok = szp + 0.94 * ot
    with u.obiekt("scenariusz", "rzecz", p=P_STR - 0.004):
        st.put(KL.spr("spód okładki", okladka(660, 832, napis="", seed=33), crop=False, pad=0), GX - 6, SY0 - 14, P_STR - 0.004, w=674, anchor=(0.0, 0.0), z=-0.3, shadow=(14, 18, 16, 0.5), blur=0)
        st.put(KL.spr("stos kartek", _stos(), crop=False, pad=0), GX, SY0, P_STR - 0.002, w=ST_W * 674 / 640, anchor=(0.0, 0.0), z=-0.2, blur=0)
    klad(st, "biała strona 3", _strona(ton=0), GX, SY0, P_STR, w=ST_W, anchor=(0.0, 0.0), cien=(3, 4, 5, 0.3))
    # dwie następne kartki, obie białe
    for nz, t0, z, pp in (("biała strona 2", s3, 0.04, 0.0006), ("biała strona 1", s2, 0.08, 0.0012)):
        k = A.gladko(A.okno(t, t0, t0 + 0.52))
        if k < 0.985:
            _karta(st, u, nz, _strona(ton=1), k, P_STR + pp + (0.0030 if k > 0 else 0), z + (0.4 if k > 0 else 0))
        else:
            _karta(st, u, nz, _strona(ton=1), 0.972, P_STR + 0.0034 - pp, 0.3)
    # teczka wjeżdża z prawej, popycha ją Lucas
    tx = 1066 + (742 - 1066) * A.ruch(A.okno(t, -0.25, ws), 0.0, 0.02)
    if ot < 0.02:  # dalej trzyma się wewnętrznej strony okładki
        klad(st, "teczka NOTES", _teczka_f(), tx, 470, P_STR + 0.0020, w=300, anchor=(0.5, 0.5), rot=2 * math.sin(t * 9) * (t < ws), cien=(5, 7, 7, 0.4))
    _karta(st, u, "okładka", _okladka_nr(), min(ok, 0.985), P_STR + (0.0060 if ot < 0.995 else 0.0016), 0.6, w=660, h=832, y=SY0 - 12, tyl=_wnetrze_f())
    if szp < 0.01 and ot < 0.02 and t > 0.2 or t < 0.02:
        u.napis("okładka", (0.2, 0.36, 0.9, 0.7), "EPISODE ONE", oprocz=("Lucas",))
    # białe światło ze środka
    b = A.gladko(A.okno(t, uc + 0.15, ow)) * (0.75 + 0.25 * A.okno(t, s2, s3 + 0.5)) + 0.16 * (A.puls(t, s2 + 0.2, 0.2, 0.1, 0.4) + A.puls(t, s3 + 0.2, 0.2, 0.1, 0.4))
    if b > 0:
        swieci(st, GX + 330, 420, 1300, P_STR + 0.012, alpha=0.30 * b, barwa=(1.0, 0.99, 0.94))
    # Lucas z prawej: popycha teczkę, chwyta brzeg okładki, potem przerzuca kartki
    LX = 1064
    th = math.pi * min(1, ok)
    brz = (GX + 660 * math.cos(th) - 10, 452 - 34 * math.sin(th))

    def przod(s):
        a = (max(tx + 142, 938), 486)
        g = s["punkt"](238, 316)
        x, y = a
        k = A.gladko(A.okno(t, ws, ws + 0.22))
        c = (max(brz[0], 912), brz[1])
        x, y = x + (c[0] - x) * k, y + (c[1] - y) * k
        k = A.gladko(A.okno(t, uc + 0.28, uc + 0.6))
        x, y = x + (g[0] - x) * k, y + (g[1] - y) * k
        for t0 in (s2, s3):
            k = A.gladko(A.okno(t, t0 - 0.22, t0 - 0.02)) * (1 - A.gladko(A.okno(t, t0 + 0.2, t0 + 0.44)))
            x, y = x + (930 - 40 * A.okno(t, t0, t0 + 0.2) - x) * k, y + (440 - y) * k
        return x, y
    si = sum(A.puls(t, t0 - 0.12, 0.12, 0.1, 0.24) for t0 in (s2, s3))
    u.lalka("Lucas", "lucas78", LX, 470, y=STOPY + 60, flip=-1.0, lean=5 + 5 * (1 - A.okno(t, ws, ws + 0.3)) + 7 * A.puls(t, uc - 0.05, 0.15, 0.2, 0.3) + 6 * si, przod=blisko(przod), tyl=blisko((LX - 30, 560), "tyl"), rece=0.0090, mina=[(0, "neutral"), (uc, "radosc"), (ow - 0.1, "zdziwienie"), (s2 + 0.3, "zdziwienie"), (s3 + 0.3, "zmeczenie")], wejscie=False, kiwa=4 + 4 * si + 3 * math.sin(t * 2.4))
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.95), dim=1.02 + 0.10 * b, reflektor=(660, 420, P_STR, 760, 0.45))
    zaslona(st, t, T, 5)


# ------------------------------------------------------------------------------------------------ G: gruba jak cegła
GY, GW, GH = 640, 372, 452  # dół, szerokość i wysokość okładki na pustej scenie
NAK_G = (("FOUR", -7, 26, -6), ("FIVE", 5, -26, 20), ("TWELVE", -3, 14, 44), ("NINE", 8, -18, -38), ("SIX", -5, 20, 6))  # napis, obrót, przesunięcie


@KL.klocek
def _cegla(w=470, h=560, seed=301):
    """Scenariusz z 1975 r. po wszystkich zmianach: ta sama okładka, a za nią blok kartek gruby jak cegła (widać prawy bok i górę)."""
    ow, oh, gr = 372, 462, 92
    kr = (240, 230, 206)
    im = KL.sklej(w, h, [(KL.P([(14, h - oh - 66), (14 + gr, h - oh - 96), (ow + gr - 2, h - oh - 96), (ow - 4, h - oh - 60)]), KL.sh(kr, 1.02), dict(kind="gladki", edge=2)),
                         (KL.P([(ow - 8, h - oh - 62), (ow + gr - 4, h - oh - 96), (ow + gr - 4, h - 40), (ow - 8, h - 6)]), KL.sh(kr, 0.84), dict(kind="gladki", edge=2)),
                         (KL.P([(ow + gr - 10, h - oh - 98), (ow + gr + 4, h - oh - 102), (ow + gr + 4, h - 38), (ow + gr - 10, h - 34)]), KL.sh(CZERWIEN, 0.72), dict(kind="gladki", edge=2))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for i in range(30):  # brzegi kartek na boku i na górze
            q = (i + 0.5) / 30 + r.uniform(-0.01, 0.01)
            x = ow - 8 + (gr - 6) * q
            dy = -34 * q
            d.line([(x, h - oh - 60 + dy), (x, h - 9 + dy)], fill=KL.sh(kr, r.uniform(0.56, 0.78)) + (210,), width=2)
            d.line([(14 + gr * q + 4, h - oh - 66 - 30 * q), (ow - 6 + (gr - 4) * q, h - oh - 62 - 34 * q)], fill=KL.sh(kr, r.uniform(0.66, 0.84)) + (200,), width=2)
        for x, y, z in ((ow + 14, 150, 26), (ow + 40, 296, 20), (ow + 22, 410, 24)):  # wystające zakładki
            d.polygon([(x, y), (x + z, y - 4), (x + z, y + 12), (x, y + 16)], fill=((214, 64, 52), (240, 190, 70), (88, 140, 150))[x % 3] + (255,))
    im = KL.warstwa(im, rys)
    im.alpha_composite(okladka(640, 860, seed=31).resize((ow, oh + 60), Image.LANCZOS), (0, h - oh - 60))
    return im


@KL.klocek
def _skreslona(txt="FOUR", n=0, w=300, h=130):
    """Naklejka numeru; n od 0 do 4: jak daleko doszła czerwona kreska."""
    im = naklejka(txt, w, h, seed=26 + len(txt)).copy()
    if n:
        q = n / 4
        a, b = (w * 0.10, h * 0.70), (w * 0.92, h * 0.30)
        pts = [(a[0] + (b[0] - a[0]) * q * i / 8, a[1] + (b[1] - a[1]) * q * i / 8 + 4 * math.sin(i * 1.7)) for i in range(9)]
        KL.warstwa(im, lambda d: d.line(pts, fill=(204, 40, 42, 245), width=11, joint="curve"))
    return im


def cz_d_plan():
    se, si, cr, kon = sl("d_plan", "several"), sl("d_plan", "single"), sl("d_plan", "crossed"), koniec_kw("d_plan")
    return dict(puszcza=[se, se + 0.52, si, cr - 0.28, kon - 0.18], odpada_dl=1.05, zostaje=kon + 0.55)


def s_d_plan(st, w, t, T):
    """Okładka gruba jak cegła drży od naklejek; każda dostaje czerwoną kreskę, puszcza i opada jak liść, aż zostaje pierwsze ONE."""
    cz = cz_d_plan()
    pu, dl, zo = cz["puszcza"], cz["odpada_dl"], cz["zostaje"]
    e = A.gladko(A.okno(t, 0.2, T - 0.2))
    P5 = P_LALKI - 0.01
    kadr(st, t, T, "PO", na=(640 + 6 * e, 408 - 28 * e), ruch_="stoi", pf=P5, seed=82, drift=0.4, mnoznik=1.52 - 0.50 * e, wejscie=(0, -40, 0.4), wstrzas=[(q, 2) for q in pu])
    swit = A.gladko(A.okno(t, 1.4, T - 0.4))
    u = uk(st, t)
    with u.obiekt("kurtyna", "dekoracja", rzad="sciana", p=P_KURT):
        st.put(KL.spr("kurtyna", kurtyna(), rim=0, crop=False, pad=0), CX, 250, P_KURT, w=2300, anchor=(0.5, 0.5), shadow=None, tint=(0.62 + 0.62 * swit, 0.62 + 0.42 * swit, 0.74 + 0.22 * swit))
    swieci(st, 640, 700, 3800, P_KURT + 0.01, alpha=0.05 + 0.62 * swit, barwa=(1.0, 0.72, 0.50), sy=0.5)  # świt pod rąbkiem kurtyny
    with u.obiekt("deski", "dekoracja", rzad="podloga", p=P_DESKI):
        st.put(KL.spr("deski", deski(), rim=0, crop=False, pad=0), CX, 566, P_DESKI, w=2400, anchor=(0.5, 0.0), sy=1.4, shadow=None)
    swieci(st, 640, 640, 1500, P_DESKI + 0.004, alpha=0.05 + 0.22 * swit, barwa=(1.0, 0.76, 0.52), sy=0.16)
    # drżenie słabnie z każdą naklejką, która puściła
    n_od = sum(t >= q for q in pu)
    sila = (5 - n_od) / 5
    szarp = max((math.exp(-7 * (t - q)) * (t > q) for q in pu), default=0.0)
    podm = math.exp(-3.2 * t)  # podmuch na wejściu: wszystkie naklejki trzepocą, potem już tylko drżą
    drz = 0.55 * sila * math.sin(t * 47) * (0.6 + 0.4 * math.sin(t * 5.1)) + 1.5 * szarp * math.sin(t * 38)
    X = 612
    cien_na(st, X + 40, GY + 2, 660, P5 - 0.004, 0.75, sy=0.12)
    klad(st, "okładka jak cegła", _cegla(), X - 372 / 2, GY, P5, w=470, anchor=(0.0, 1.0), rodzaj="mebel", rzad="przy_scianie", rot=drz * 0.35, blur=0, cien=(30, 10, 18, 0.45))
    NX, NY = X + 22, GY - 246
    klad(st, "naklejka ONE", naklejka("ONE", OW, OH, seed=24, rozmiar=94), NX, NY, P5 + 0.0006, w=246, anchor=(0.5, 0.5), rot=3 + drz * 0.5, cien=(4, 5, 5, 0.4))
    LAD = ((330, 660, -10), (930, 668, 8), (474, 692, 6), (800, 696, -9), (1050, 634, 14))  # gdzie lądują
    for i in range(4, -1, -1):
        txt, r0, dx, dy = NAK_G[i]
        t0 = pu[i]
        x0, y0 = NX + dx, NY + dy
        n = int(round(4 * A.okno(t, t0 - 0.34, t0 - 0.12)))
        W_ = 236 if len(txt) < 6 else 270
        im = _skreslona(txt, n) if len(txt) < 6 else _skreslona(txt, n, 370, 130)
        if t < t0:
            na = A.okno(t, t0 - 0.30, t0)  # róg puszcza: naklejka nabrzmiewa i drga mocniej
            wierzch = i == n_od
            fala = math.sin(t * 53 + 2 * i)
            klad(st, f"naklejka {txt}", im, x0, y0 - 3 * na, P5 + 0.0012 + 0.0005 * (4 - i), w=W_, anchor=(0.5, 0.5), rot=r0 + drz * (0.6 + 0.3 * i) + (1.2 + 3 * na) * fala * wierzch + 7 * podm * math.sin(t * 24 + 1.7 * i), cien=(4 + 4 * na, 6 + 8 * na, 6, 0.45))
            if wierzch and t > (pu[i - 1] + 0.15 if i else 0.1) and t < t0 - 0.36:
                u.napis(f"naklejka {txt}", (0.08, 0.14, 0.92, 0.86), txt)
        else:
            x1, y1, r1 = LAD[i]
            x, y, rr, sq = lisc(t, t0, x0, y0, x1, y1, dl=dl, seed=i)
            q = A.okno(t, t0, t0 + dl)
            pl = A.gladko(A.okno(q, 0.72, 1.0))  # kładzie się na deskach
            klad(st, f"naklejka {txt}", im, x, y, P5 + 0.0060 + 0.0006 * i, w=W_ * (1 - 0.10 * pl), sy=sq * (1 - 0.56 * pl), anchor=(0.5, 0.5), rot=(r0 + rr) * (1 - pl) + r1 * pl, cien=(5, 12 - 8 * pl, 8 - 3 * pl, 0.42))
            if q < 0.3:
                kreski(st, t, t0, x0 + 90, y0 - 30, P5 + 0.010, r=52, ile=6, trwa=0.16, od=-80, do=40)
    if t > zo:
        u.napis("naklejka ONE", (0.2, 0.2, 0.8, 0.8), "ONE")
    kurz(st, t, pu[4] + dl, LAD[4][0], 652, P5 + 0.004, sila=0.4, ile=4, seed=82)
    swieci(st, 560, 330, 1000, P5 + 0.02, alpha=0.16, barwa=(1.0, 0.92, 0.72))
    swiatlo(st, w, t, barwa=(1.0 + 0.05 * swit, 0.99, 0.98 - 0.05 * swit), dim=0.98 + 0.06 * swit, reflektor=(630, 420, P5, 700 + 900 * swit, 0.62 + 0.3 * swit))
