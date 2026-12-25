"""Ranczo na wzgórzu (`ranczo`): dąb z huśtawką, skrzynka na listy, wzgórza jak tablice na szynach.

Warianty: A — lata 80., cztery pory roku przesuwają się za dębem (`czekanie`, `czekanie_dzieci`); B — zima 2011, skrzynka z telefonem
(`d_telefon`); C — wiosna 2012, huśtawka i zbocze (`d_corka`); D — jesień 2012, sznur przez trawę (`d_doradca`); E — 2026,
sama linia grzbietu pod zachodzące słońce (`d_trzy2026`).
"""
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_PRZOD, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

DOM_R, SKRZ, PIEN = (242, 234, 217), (184, 57, 47), (108, 80, 58)
#        niebo              wzgórze dalekie    środkowe           bliskie            trawa              korona
PORY = {"wiosna": ((178, 214, 226), (158, 186, 150), (150, 182, 96), (128, 166, 80), (138, 170, 82), (126, 162, 76)),
        "lato": ((168, 207, 224), (206, 184, 132), (222, 180, 88), (216, 169, 74), (222, 180, 90), (84, 114, 62)),
        "jesien": ((232, 202, 164), (180, 142, 118), (204, 136, 70), (190, 114, 54), (200, 138, 72), (206, 112, 46)),
        "zima": ((190, 204, 216), (156, 170, 186), (176, 188, 192), (158, 172, 176), (176, 182, 172), None)}
OSX, OSY, SZN = 760, 262, 290  # gałąź, na której wisi huśtawka, i długość sznurów
DABX = 1070


@KL.klocek
def _tablica_r(pora="lato", w=1560, h=940, seed=3001):
    """Tablica jednej pory roku: niebo, trzy pasma wzgórz, biały dom z gankiem, na dole drewniana szyna."""
    nb, w1, w2, w3, _t, _k = PORY[pora]
    r = np.random.default_rng(seed)
    par = [(KL.R(0, 0, w, h), nb, dict(TLO, contrast=0.5))]
    if pora in ("wiosna", "lato"):
        par += [(KL.E(1180, 330, 62, 62), (255, 236, 176), GL)]
    for cx, cy, s in ((330, 330, 1.0), (820, 250, 0.8), (1330, 420, 0.7)):
        k = KL.mix(nb, (255, 255, 255), 0.55 if pora != "zima" else 0.25)
        par.append((KL.M(KL.E(cx, cy, 90 * s, 24 * s), KL.E(cx - 40 * s, cy - 18 * s, 44 * s, 30 * s), KL.E(cx + 34 * s, cy - 22 * s, 52 * s, 36 * s)), k, GL2))
    par += [(KL.P([(0, 640), (220, 560), (480, 620), (760, 540), (1060, 612), (1320, 556), (w, 610), (w, h), (0, h)]), w1, GL2),
            (KL.P([(0, 700), (180, 690), (430, 640), (700, 700), (980, 654), (1280, 690), (w, 650), (w, h), (0, h)]), w2, GL2)]
    # dom z gankiem na środkowym wzgórzu
    dx, dy = 366, 652
    par += [(KL.R(dx, dy - 62, dx + 128, dy), DOM_R, GL2), (KL.P([(dx - 12, dy - 58), (dx + 30, dy - 96), (dx + 98, dy - 96), (dx + 140, dy - 58)]), (134, 92, 72), GL2), (KL.R(dx + 92, dy - 112, dx + 106, dy - 80), (150, 104, 84), GL),
            (KL.R(dx + 54, dy - 40, dx + 74, dy), (122, 84, 64), GL)] + [(KL.R(dx + x, dy - 42, dx + x + 20, dy - 20), (250, 214, 132) if pora in ("jesien", "zima") else (122, 160, 176), GL) for x in (18, 90)]
    par += [(KL.P([(0, 800), (300, 740), (640, 790), (980, 744), (1300, 780), (w, 742), (w, h), (0, h)]), w3, GL2)]
    im = KL.sklej(w, h, par, seed)

    def rys(d):
        for _ in range(170):  # kępki trawy na bliskim wzgórzu
            x, y = r.uniform(10, w - 10), r.uniform(815, h - 20)
            d.line([(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 18))], fill=KL.sh(w3, r.uniform(0.78, 1.18)) + (255,), width=2)
        for i in range(9):  # płot
            x = 60 + 34 * i
            d.line([(x, 770 - i * 1.4), (x, 744 - i * 1.4)], fill=(250, 246, 234, 255), width=5)
        d.line([(56, 752), (338, 740)], fill=(250, 246, 234, 255), width=4)
    KL.warstwa(im, rys)
    KL._przyklej(im, KL.sklej(18, h, [(KL.R(0, 0, 18, h), (150, 108, 70), GL2)], seed + 1), 0, 0)
    KL._przyklej(im, KL.sklej(18, h, [(KL.R(0, 0, 18, h), (150, 108, 70), GL2)], seed + 2), w - 18, 0)
    return im


@KL.klocek
def _laka(pora="lato", w=1560, h=190, seed=3011):
    """Pas trawy pod dębem, też tablica na szynie (jedzie bliżej widza)."""
    k = PORY[pora][4]
    im = KL.sklej(w, h, [(KL.P([(0, 26), (260, 10), (700, 18), (1100, 6), (w, 22), (w, h), (0, h)]), k, dict(TLO, edge=2))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(330):
            x, y = r.uniform(6, w - 6), r.uniform(36, h - 4)
            d.line([(x, y), (x + r.uniform(-5, 5), y - r.uniform(8, 20))], fill=KL.sh(k, r.uniform(0.78, 1.2)) + (255,), width=3)
        if pora in ("wiosna", "jesien"):
            for _ in range(70):
                x, y = r.uniform(6, w - 6), r.uniform(40, h - 10)
                d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=((250, 240, 214) if pora == "wiosna" else (186, 84, 40)) + (255,))
    return KL.warstwa(im, rys)


@KL.klocek
def _dab(w=960, h=800, seed=3021):
    """Dąb: gruby pień, długa gałąź w lewo na huśtawkę, konary; koronę kładzie `_korona`."""
    # pień i wszystkie konary to jeden wycięty kształt: osobno doklejone konary wyglądały na oderwane (recenzja 25.12.2026)
    par = [(KL.M(KL.P([(560, h - 3), (590, 640), (584, 470), (620, 400), (690, 396), (714, 480), (706, 640), (752, h - 3)]),
                 KL.L([(640, 450), (520, 372), (330, 346)], 38), KL.L([(345, 347), (230, 344)], 30), KL.L([(240, 344), (150, 352)], 20), KL.L([(160, 351), (96, 362)], 11),
                 KL.L([(430, 362), (320, 328), (236, 290)], 19), KL.L([(244, 294), (170, 236)], 12),
                 KL.L([(650, 430), (640, 280), (560, 130)], 40), KL.L([(668, 440), (790, 320), (880, 180)], 36), KL.L([(644, 300), (740, 170), (750, 70)], 22),
                 KL.L([(590, 190), (470, 120), (420, 60)], 18), KL.L([(840, 250), (920, 240)], 14)), PIEN, dict(edge=3, shade=0.2))]
    im = KL.sklej(w, h, par, seed)
    r = np.random.default_rng(seed)
    return KL.warstwa(im, lambda d: [d.line([(x, y), (x + r.uniform(-6, 6), y + r.uniform(20, 46))], fill=KL.sh(PIEN, 0.72) + (200,), width=3) for x, y in zip(r.uniform(604, 696, 26), r.uniform(440, 720, 26))])


@KL.klocek
def _korona(pora="lato", w=960, h=800, seed=3031):
    """Korona z wycinanych kęp; zimą zostaje kilka liści."""
    r = np.random.default_rng(seed)
    if pora == "zima":
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        for x, y in ((180, 250), (432, 74), (758, 84), (880, 190), (560, 140), (300, 352)):
            d.ellipse([x - 9, y - 5, x + 9, y + 6], fill=(150, 96, 58, 255))
        return im
    k = PORY[pora][5]
    kepy = [(200, 220, 120, 74), (120, 290, 88, 52), (330, 130, 150, 92), (470, 210, 140, 84), (560, 90, 170, 86), (740, 110, 180, 100), (850, 230, 106, 80), (660, 230, 150, 78), (400, 280, 90, 44), (790, 320, 92, 48)]
    par = [(KL.M(*[KL.E(cx + rx * 0.72 * math.cos(a), cy + ry * 0.70 * math.sin(a), rx * 0.42, ry * 0.46) for a in np.linspace(0, 2 * math.pi, 9)[:-1]], KL.E(cx, cy, rx * 0.86, ry * 0.86)), KL.sh(k, [0.86, 0.94, 1.0, 1.08, 0.9][i % 5]), dict(kind="gladki", edge=2, contrast=0.8)) for i, (cx, cy, rx, ry) in enumerate(kepy)]
    im = KL.sklej(w, h, par, seed)

    def rys(d):
        for cx, cy, rx, ry in kepy:
            for _ in range(int(rx * 0.34)):
                a, q = r.uniform(0, 6.28), math.sqrt(r.uniform(0, 0.8))
                x, y = cx + rx * q * math.cos(a), cy + ry * q * math.sin(a)
                c = KL.sh(k, r.uniform(0.74, 1.28)) if pora != "wiosna" or r.random() < 0.7 else (250, 232, 226)
                d.ellipse([x - 7, y - 4, x + 7, y + 4], fill=c + (255,))
    return KL.warstwa(im, rys)


@KL.klocek
def _siedzisko(w=152, h=22, seed=3041):
    return KL.sklej(w, h, [(KL.R(2, 3, w - 2, h - 3), (178, 128, 80), dict(edge=2, shade=0.2)), (KL.E(14, h / 2, 5, 5), (84, 62, 48), GL), (KL.E(w - 14, h / 2, 5, 5), (84, 62, 48), GL)], seed)


@KL.klocek
def skrzynka_l(otwarta=False, w=170, h=250, seed=3051):
    """Czerwona skrzynka na listy na słupku; chorągiewka; po otwarciu ciemne wnętrze i klapka w dół."""
    par = [(KL.R(74, 96, 96, h - 2), (150, 112, 76), dict(edge=2)), (KL.R(48, 104, 122, 116), KL.sh((150, 112, 76), 0.8), GL2),
           (KL.M(KL.R(16, 46, 154, 106), KL.E(85, 48, 69, 40)), SKRZ, dict(edge=2, shade=0.25))]
    if otwarta:
        par += [(KL.M(KL.R(26, 52, 144, 100), KL.E(85, 54, 59, 34)), (52, 26, 28), GL), (KL.P([(20, 104), (150, 104), (160, 128), (10, 128)]), KL.sh(SKRZ, 1.15), GL2)]
    else:
        par += [(KL.R(30, 60, 140, 66), KL.sh(SKRZ, 0.7), GL), (KL.R(76, 74, 94, 84), (240, 214, 150), GL)]
    par += [(KL.R(150, 20, 157, 84), (236, 220, 180), GL), (KL.R(157, 20, 169, 42), (240, 190, 70), GL2)]
    return KL.sklej(w, h, par, seed)


@KL.klocek
def pusta_w(czesc="okladka", stara=0, w=210, h=280, seed=3061):
    """Pusta czerwona okładka z trzech; stara=1 — wyżółkła i wyblakła. czesc: okladka | spod (tył z kartkami) | strona."""
    k = (176, 46, 48) if not stara else (214, 164, 98)
    if czesc == "strona":
        return KL.sklej(w, h, [(KL.R(4, 6, w - 8, h - 6), (248, 242, 226) if not stara else (238, 218, 166), dict(kind="gladki", edge=2, contrast=0.5))], seed + 3)
    if czesc == "spod":
        return KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), KL.sh(k, 0.8), GL2)] + [(KL.R(6 + i, 7 + i, w - 7 - 2 * i, h - 8 - i), (244 - 6 * i, 236 - 7 * i, 216 - 14 * i * (1 + stara)), GL) for i in (2, 1, 0)], seed + 5)
    im = KL.sklej(w, h, [(KL.R(2, 2, w - 2, h - 2), k, dict(kind="gladki", edge=3, contrast=0.9)), (KL.R(2, 2, 26, h - 2), KL.sh(k, 0.82), GL2)], seed)

    def rys(d):
        d.rounded_rectangle([38, 18, w - 16, h - 18], 8, outline=((230, 186, 98) if not stara else (232, 208, 150)) + (235,), width=4)
        for y in (54, h / 2, h - 54):
            d.ellipse([9, y - 6, 21, y + 6], fill=(214, 172, 90, 255))
        if stara:
            d.polygon([(w - 60, h), (w, h - 74), (w, h)], fill=(236, 206, 140, 110))
            d.polygon([(26, 0), (110, 0), (26, 60)], fill=(236, 206, 140, 90))
    return KL.warstwa(im, rys)


OKR = ((214, 2.0), (290, -3.0), (366, 4.0))  # trzy puste okładki oparte przy skrzynce: x, obrót


def puste(st, t, od=(-9, -9, -9), stara=0.0, przewraca=None):
    """Trzy puste okładki przy skrzynce; od — kiedy każda staje; przewraca — od kiedy wiatr przerzuca kartki."""
    for i, (x, r) in enumerate(OKR):
        if t < od[i]:
            continue
        p = P_LALKI - 0.0040 + 0.0004 * i
        st_ = 1 - A.okno(t, od[i], od[i] + 0.12)
        ods = 5 * math.exp(-7 * (t - od[i])) * math.sin(20 * (t - od[i])) if t - od[i] < 0.7 else 0
        y, rr = 700 + 3 * i, r + ods
        if przewraca is not None and t > przewraca:
            tw = t - przewraca - 0.05 * i
            klad(st, f"okładka pusta {i + 1}", pusta_w("spod", int(stara > 0.5), seed=3061 + i), x, y, p, w=118, rodzaj="mebel", rot=rr)
            for j in range(4, -1, -1):  # okładka i kartki przekręcają się wokół grzbietu, jedna za drugą
                q = A.gladko(A.okno(tw, 0.13 * j, 0.13 * j + 0.34))
                c = math.cos(math.pi * q)
                if abs(c) < 0.03 or (q >= 1 and j < 4):
                    c = -1.0 if q >= 1 else math.copysign(0.03, c)
                if tw < 0 and j > 0:
                    continue
                czesc = "okladka" if j == 0 else "strona"
                with uk(st, t).obiekt(f"kartka {i + 1}.{j}", "rzecz", p=p + 0.00006 * (5 - j if c > 0 else j + 1)):
                    st.put(KL.spr(f"kartka {czesc} {i} {c > 0}", pusta_w(czesc if c > 0 or j else "spod", int(stara > 0.5), seed=3061 + i), rim=0, crop=False, pad=0), x - 58 + 8 * abs(math.sin(math.pi * q)) * (1 if c < 0 else -1) * 0, y - 1, p + 0.00006 * (5 - j if c > 0 else j + 1), w=116, anchor=(0.0, 1.0), sx=c, rot=rr - 10 * math.sin(math.pi * q), shadow=(3, 4, 5, 0.3), blur=0)
            continue
        klad(st, f"okładka pusta {i + 1}", pusta_w("okladka", 0, seed=3061 + i), x, y - 16 * st_, p, w=118, rodzaj="mebel", rot=rr)
        if stara > 0:
            klad(st, f"okładka pusta {i + 1} wyżółkła", pusta_w("okladka", 1, seed=3061 + i), x, y - 16 * st_, p + 0.00002, w=118, rodzaj="mebel", rot=rr, alpha=stara, cien=None)
        kurz(st, t, od[i] + 0.04, x, 704, p + 0.002, sila=0.5, ile=5, seed=31 + i, trwa=0.4) if od[i] > 0 else None


def pory(st, t, plan):
    """Tablice pór roku na szynach. plan — [(pora, od, do)]; pierwsza stoi od początku. Zwraca (stara, nowa, przejście) dla korony."""
    kor = (plan[0][0], plan[0][0], 1.0)
    for i, (pora, a, b) in enumerate(plan):
        if i and t < a:
            break
        if i + 1 < len(plan) and t > plan[i + 1][2] + 0.05:
            continue
        q = 1.0 if i == 0 else A.okno(t, a, b)
        q = q * q * (3 - 2 * q)
        x = -140 + 1580 * (1 - q)
        u = uk(st, t)
        with u.obiekt(f"tablica {pora}", "dekoracja", rzad="sciana", p=P_SC + 0.0004 * i):
            st.put(KL.spr(f"tablica {pora}", _tablica_r(pora, seed=3001 + i), rim=0, crop=False, pad=0), x, -262, P_SC + 0.0004 * i, w=1560, anchor=(0.0, 0.0), shadow=(-10, 6, 16, 0.4) if i else None)
        qq = 1.0 if i == 0 else A.okno(t, a + 0.06 * (b - a), b)
        qq = qq * qq * (3 - 2 * qq)
        with u.obiekt(f"łąka {pora}", "dekoracja", rzad="podloga", p=P.droga + 0.0004 * i):
            st.put(KL.spr(f"łąka {pora}", _laka(pora, seed=3011 + i), rim=0, crop=False, pad=0), -140 + 1580 * (1 - qq), 574, P.droga + 0.0004 * i, w=1560, anchor=(0.0, 0.0), shadow=(-8, 0, 12, 0.35) if i else None)
        if i:
            m = a + 0.45 * (b - a)
            kor = (plan[i - 1][0], pora, A.okno(t, m, m + 0.22))
    return kor


def dab(st, t, kor, p=P_LALKI - 0.012):
    """Dąb i korona; przy zmianie pory korona przygina się i podmienia."""
    st0, st1, q = kor
    x, y = DABX - 655 + 480, 716
    klad(st, "dąb", _dab(), x, y, p, w=960, rodzaj="mebel", rzad="lalki")
    ug = 1 - 0.07 * math.sin(math.pi * q) if q < 1 else 1.0
    szum = 0.35 * math.sin(t * 1.7) + 0.2 * math.sin(t * 3.1)
    for pora, al in ((st0, 1 - q), (st1, q)):
        if al > 0.01:
            klad(st, f"korona {pora}", _korona(pora), x, y - 800 * (1 - ug), p + 0.0006, w=960, rodzaj="dekoracja", rot=szum, sy=ug, alpha=min(1.0, al * 1.6), cien=(8, 10, 12, 0.35))


def hustawka(st, t, kat, p=P_LALKI - 0.0022, ox=OSX, oy=OSY, dl=SZN):
    """Huśtawka na dwóch sznurach; kat w stopniach (dodatni — w prawo). Zwraca (x, y) środka siedziska."""
    a = math.radians(kat)
    x, y = ox + dl * math.sin(a), oy + dl * math.cos(a)
    with uk(st, t).obiekt("sznury huśtawki", "dekoracja", p=p):
        for s in (-1, 1):
            st.line([(ox + 58 * s, oy - 4), (x + 62 * s * math.cos(a), y - 62 * s * math.sin(a))], p, 6, (206, 178, 126), alpha=1.0)
    klad(st, "siedzisko huśtawki", _siedzisko(), x, y, p + 0.0003, w=152, anchor=(0.5, 0.5), rot=-kat, cien=(4, 7, 7, 0.35))
    return x, y


def cz_czekanie():
    th, sto, wa, six = (sl("czekanie", x) for x in ("third", "stopped", "wait", "sixteen"))
    return dict(okladki=[min(0.62, th - 0.56), th - 0.04, sto - 0.36], siada=sto + 0.40, lato=(-0.35, 1.25), jesien=(wa - 0.05, wa + 0.55), zima=(six - 0.02, six + 0.50))


def s_czekanie(st, w, t, T):
    """Pusta huśtawka się kołysze, pory roku jadą na szynach; Lucas opiera trzy puste okładki przy skrzynce, siada i czeka; okładki żółkną."""
    cz = cz_czekanie()
    ok, si = cz["okladki"], cz["siada"]
    kadr(st, t, T, "PO", na=(640, 386), ruch_="stoi", pf=P_LALKI, seed=56, drift=0.4, mnoznik=A.tor(t, (0, 1.16), (si, 1.08), (T, 1.03)), wejscie=(30, 0, 0.35))
    u = uk(st, t)
    kor = pory(st, t, [("wiosna", 0, 0), ("lato",) + cz["lato"], ("jesien",) + cz["jesien"], ("zima",) + cz["zima"]])
    dab(st, t, kor)
    # kapelusz ze stemplem wisi na ułamanej gałązce
    klad(st, "kapelusz na dębie", kapelusz(True), 584, 150, P_LALKI - 0.0100, w=104, anchor=(0.5, 0.22), rot=6 * math.sin(t * 2.2) - 5, cien=(4, 6, 7, 0.35))
    klad(st, "skrzynka na listy", skrzynka_l(), 120, 704, P_LALKI - 0.0060, w=150, rodzaj="mebel", rzad="lalki")
    zol = A.gladko(A.okno(t, cz["jesien"][0], cz["zima"][1]))
    puste(st, t, od=ok, stara=zol)
    # huśtawka: sama się buja, Lucas ją łapie i siada
    zl = si - 0.18
    amp = 17 * (1 - 0.35 * A.okno(t, 0, zl - 0.3)) * (1 - A.gladko(A.okno(t, zl - 0.35, zl))) + 5.0 * A.gladko(A.okno(t, si + 0.35, si + 1.1))
    kat = amp * math.sin(3.7 * t + 0.6)
    hx, hy = hustawka(st, t, kat)
    ch = A.chod(t, (-0.42, -80), (ok[0] - 0.10, 150), (ok[0] + 0.12, 150), (ok[1] - 0.08, 226), (ok[1] + 0.12, 226), (ok[2] - 0.08, 302), (ok[2] + 0.10, 302), (si - 0.05, OSX - 8))
    s = A.gladko(A.okno(t, si - 0.02, si + 0.26))
    schyl = max(A.puls(t, q, 0.16, 0.03, 0.18) for q in ok)
    KEY, H = "lucas85", 392
    ys = y_siedzi(KEY, H, hy - 6)
    x = ch["x"] + (hx - ch["x"]) * s
    nast = next((i for i, q in enumerate(ok) if t < q + 0.02), None)

    def przod(z):
        if s > 0.5:
            return hx + 62, hy - 122
        if nast is None:
            return z["punkt"](214, 330)
        a, b = z["punkt"](206, 330), (OKR[nast][0] + 10, 616)
        return a[0] + (b[0] - a[0]) * schyl, a[1] + (b[1] - a[1]) * schyl
    L = u.lalka("Lucas", KEY, x, H, y=STOPY + (ys - STOPY) * s, flip=1.0, hop=ch["hop"], lean=ch["lean"] + 13 * schyl * (s < 0.1) + (3 - 0.8 * kat) * s, siedzi=s > 0.5, nogi=STOPY if s > 0.5 else None, przod=blisko(przod), tyl=blisko(lambda z: (hx - 58, hy - 114), "tyl") if s > 0.5 else -20 * math.sin(t * 9) * (ch["hop"] > 0.5), mina=[(0, "neutral"), (si + 0.2, "radosc"), (cz["zima"][0] + 0.2, "neutral")], wejscie=False, kiwa=4 * math.sin(t * 2.1) * s + 6 * A.puls(t, cz["jesien"][0] + 0.2, 0.3, 0.3, 0.4))
    if nast is not None:  # niesie jeszcze nieoparte okładki
        dx, dy = L["przod"]["dlon"]
        for j in range(3 - nast):
            klad(st, f"okładka niesiona {j}", pusta_w("okladka", 0, seed=3061 + 2 - j), dx + 8 + 6 * j, dy + 62 - 4 * j, L["p"] + 0.0024 - 0.0002 * j, w=112, rot=4 - 3 * j + 4 * math.sin(t * 9 + j), z=0.06 - 0.01 * j, cien=(5, 7, 7, 0.4))
    # liście z dębu przy jesieni, kilka zostaje na czapce trawy
    r = np.random.default_rng(77)
    for i in range(16):
        a = cz["jesien"][0] + 0.05 + 0.055 * i
        if a < t < a + 1.5:
            f = (t - a) / 1.5
            klad(st, f"liść {i}", _lisc(i % 3), 560 + 640 * r.random() - 260 * f + 24 * math.sin(f * 9 + i), 190 + 60 * (i % 4) + 470 * f, P_LALKI + 0.004, w=24, anchor=(0.5, 0.5), rot=420 * f + 50 * i, alpha=1 - A.okno(f, 0.85, 1.0), cien=(3, 5, 5, 0.3))
        else:
            r.random()
    rampa(st)
    swiatlo(st, w, t, barwa=(1.04, 1.01, 0.95), dim=1.08)
    odslona(st, t, 5)


@KL.klocek
def _lisc(i=0, seed=3071):
    k = [(206, 112, 46), (222, 160, 62), (176, 78, 44)][i]
    return KL.sklej(34, 24, [(KL.P([(2, 12), (12, 3), (24, 5), (32, 12), (22, 20), (10, 21)]), k, GL2)], seed + i)


# ------------------------------------------------------------------------------------------------ huśtawka z bliska
@KL.klocek
def _pudlo_l(w=230, h=130, seed=3081):
    """Kartonowe pudło jak samolot: skrzydło z boku, śmigło, przód i tył z tektury."""
    k = (200, 158, 104)
    im = KL.sklej(w, h, [(KL.P([(8, 40), (196, 34), (204, h - 8), (22, h - 6)]), k, dict(edge=2, shade=0.15)), (KL.P([(8, 40), (196, 34), (198, 48), (10, 54)]), KL.sh(k, 1.16), GL2),
                         (KL.P([(8, 42), (4, 6), (34, 8), (48, 42)]), KL.sh(k, 0.9), GL2), (KL.P([(70, 78), (150, 74), (128, 116), (44, 120)]), KL.sh(k, 1.1), dict(edge=3)), (KL.R(200, 62, 214, 84), (92, 74, 60), GL)], seed)
    return KL.warstwa(im, lambda d: [d.line([(24, 64), (24, h - 14)], fill=(170, 128, 82, 255), width=5)] + [d.ellipse([88, 86, 110, 108], fill=(206, 70, 56, 255))])


@KL.klocek
def _smiglo_l(w=16, h=92, seed=3083):
    return KL.sklej(w, h, [(KL.E(w / 2, 23, 6, 22), (206, 70, 56), GL2), (KL.E(w / 2, h - 23, 6, 22), (206, 70, 56), GL2), (KL.E(w / 2, h / 2, 6, 6), (240, 200, 90), GL)], seed)


def cz_czekanie_dzieci():
    ki, pr = sl("czekanie_dzieci", "kids"), sl("czekanie_dzieci", "problem")
    return dict(pcha=0.0, lapie=ki + 0.04, puszcza=ki + 1.30, wiatr=pr - 0.10)


def s_czekanie_dzieci(st, w, t, T):
    """Lucas popycha huśtawkę z dzieckiem w kartonowym samolocie, łapie je na wysokości oczu, a wiatr przerzuca puste kartki za nimi."""
    cz = cz_czekanie_dzieci()
    la, pu, wi = cz["lapie"], cz["puszcza"], cz["wiatr"]
    e = A.gladko(A.okno(t, pu + 0.25, wi + 0.1))
    kadr(st, t, T, "PO", na=(660 - 146 * e, 414 + 40 * e), ruch_="stoi", pf=P_LALKI, seed=57, drift=0.5, mnoznik=1.34 + 0.14 * A.gladko(A.okno(t, 0.6, la)) - 0.08 * e, wejscie=(24, 0, 0.3))
    u = uk(st, t)
    kor = pory(st, t, [("lato", 0, 0)])
    dab(st, t, kor)
    klad(st, "kapelusz na dębie", kapelusz(True), 584, 150, P_LALKI - 0.0100, w=104, anchor=(0.5, 0.22), rot=6 * math.sin(t * 2.2) - 5, cien=(4, 6, 7, 0.35))
    klad(st, "skrzynka na listy", skrzynka_l(), 120, 704, P_LALKI - 0.0060, w=150, rodzaj="mebel", rzad="lalki")
    puste(st, t, stara=1.0, przewraca=wi)  # zostały wyżółkłe z poprzedniego ujęcia
    # huśtawka: start przy dłoniach Lucasa, w górę w prawo i z powrotem do jego rąk dokładnie na „kids”
    LEWO, PRAWO = -30.0, 27.0
    if t < la:
        f = t / la  # jeden pełny ruch: lewo → prawo → lewo
        kat = LEWO + (PRAWO - LEWO) * 0.5 * (1 - math.cos(2 * math.pi * f))
    elif t < pu:
        kat = LEWO - 2.5 * math.sin((t - la) * 9.0) * math.sin(math.pi * A.okno(t, la, pu))
    else:
        kat = LEWO + (16 - LEWO) * 0.5 * (1 - math.cos(2 * math.pi * (t - pu) / 1.75))
    hx, hy = hustawka(st, t, kat)
    a = math.radians(kat)
    trz = A.okno(t, la - 0.03, la + 0.08) * (1 - A.okno(t, pu - 0.02, pu + 0.12))
    # dziecko w pudle, ręce jak skrzydła
    rot = -kat * 0.8
    DZ = 236
    cx, cy = hx - 14 * math.sin(a), hy - 8
    d_ = u.lalka("dziecko", "dziecko", cx - 6, DZ, y=y_siedzi("dziecko", DZ, cy - 46), siedzi=True, flip=1.0 if t < la - 0.25 or t > pu + 0.1 else -1.0, lean=-rot * 0.55, przod=lambda s: s["punkt"](330, 176 + 26 * math.sin(t * 8)), tyl=lambda s: s["punkt"](-20, 176 - 26 * math.sin(t * 8)), rzad="lalki", mina="radosc", mowi=[(0.1, 0.9), (la + 0.1, pu - 0.1)], wejscie=False, kiwa=5 * math.sin(t * 7), nogi=None)
    klad(st, "kartonowy samolot", _pudlo_l(), cx + 12, cy + 4, d_["p"] + 0.0022, w=212, rot=rot, anchor=(0.45, 0.94), z=0.05, cien=(6, 10, 10, 0.4))
    n = (cx + 12 + 116 * math.cos(math.radians(rot)) + 44 * math.sin(math.radians(rot)) * 1, cy - 42 + 116 * math.sin(math.radians(rot)))
    klad(st, "śmigło", _smiglo_l(), n[0], n[1], d_["p"] + 0.0024, w=15, sy=0.35 + 0.65 * abs(math.cos(t * 17)), rot=rot, anchor=(0.5, 0.5), z=0.05, cien=None)
    # Lucas: popycha, łapie, buczy razem z nią, puszcza
    pch = 1 - A.okno(t, 0.10, 0.42)
    wyc = A.gladko(A.okno(t, la - 0.34, la - 0.04)) * (1 - A.gladko(A.okno(t, pu + 0.08, pu + 0.5)))
    LX = 410 + 10 * pch + 14 * trz * math.sin((t - la) * 9) * 0.4

    def do(dy, dx):
        return lambda s: (max(cx - 78 + dx, s["bark_przod"][0] + 20), cy - 46 + dy)
    rk = max(pch, wyc)
    L = u.lalka("Lucas", "lucas85", LX, 392, y=STOPY, flip=1.0, lean=9 * pch + 5 * wyc - 3 * trz, przod=blisko(do(0, 6)) if rk > 0.05 else blisko(lambda s: s["punkt"](212, 330)), tyl=blisko(do(26, 0), "tyl") if rk > 0.05 else 12, mina=[(0, "radosc"), (wi + 0.15, "zdziwienie")], mowi=[(la + 0.12, pu - 0.05)], wejscie=False, hop=3 * abs(math.sin(t * 6)) * trz, kiwa=7 * math.sin((t - la) * 9) * trz + 4 * math.sin(t * 2))
    if t > wi - 0.25:  # wiatr: smugi i liście lecą w prawo nad okładkami
        for i in range(7):
            f = (t - wi + 0.25) * (0.9 + 0.12 * (i % 3)) - 0.09 * i
            if 0 < f < 1:
                klad(st, f"liść na wietrze {i}", _lisc(i % 3), 20 + 760 * f, 500 + 34 * (i % 4) + 30 * math.sin(f * 11 + i), P_LALKI + 0.004, w=22, anchor=(0.5, 0.5), rot=600 * f + 40 * i, cien=(3, 5, 5, 0.3))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.05, 1.02, 0.94), dim=1.09)


# =====================================================================================================================
# WARIANTY B, C, D — TE SAME WZGÓRZA OD DRUGIEJ STRONY, 2011–2012
# =====================================================================================================================
#        niebo              słońce             dalekie            środkowe           trawa              korona
PORY12 = {"zima": ((217, 201, 162), (252, 240, 204), (150, 152, 158), (142, 152, 128), (125, 145, 96), "zima"),
          "wiosna": ((206, 224, 218), (255, 246, 214), (158, 182, 172), (150, 184, 122), (136, 172, 90), "wiosna"),
          "jesien": ((172, 178, 184), None, (128, 132, 146), (146, 134, 104), (152, 142, 92), "jesien")}
CIEN12 = (91, 95, 120)


@KL.klocek
def _wzgorza12(pora="zima", w=2300, h=1120, seed=3101):
    """Niebo i dwa pasma wzgórz; dom z gankiem tym razem po prawej (patrzymy z drugiej strony)."""
    nb, sl_, w1, w2, _t, _k = PORY12[pora]
    par = [(KL.R(0, 0, w, h), nb, dict(TLO, contrast=0.5))]
    if sl_:
        sx, sy = (720, 560) if pora == "zima" else (1560, 420)
        par += [(KL.E(sx, sy, 84, 84), KL.mix(nb, sl_, 0.5), GL), (KL.E(sx, sy, 58, 58), sl_, GL)]
    for cx, cy, q in ((760, 440, 1.1), (1230, 372, 0.9), (1640, 470, 1.0), (460, 520, 0.8)):
        k = KL.mix(nb, (255, 255, 255), 0.45) if pora != "jesien" else KL.sh(nb, 0.92)
        par.append((KL.M(KL.E(cx, cy, 104 * q, 22 * q), KL.E(cx - 44 * q, cy - 16 * q, 48 * q, 26 * q), KL.E(cx + 38 * q, cy - 18 * q, 56 * q, 30 * q)), k, GL2))
    par += [(KL.P([(0, 760), (380, 676), (720, 730), (1080, 650), (1420, 722), (1800, 664), (w, 730), (w, h), (0, h)]), w1, GL2)]
    dx, dy = 1486, 770
    par += [(KL.R(dx, dy - 62, dx + 128, dy + 20), DOM_R, GL2), (KL.P([(dx - 12, dy - 58), (dx + 30, dy - 96), (dx + 98, dy - 96), (dx + 140, dy - 58)]), (134, 92, 72), GL2), (KL.R(dx + 20, dy - 112, dx + 34, dy - 80), (150, 104, 84), GL)]
    par += [(KL.R(dx + x, dy - 42, dx + x + 20, dy - 20), (250, 214, 132), GL) for x in (18, 56, 92)]
    par += [(KL.P([(0, 800), (300, 770), (700, 806), (1080, 762), (1500, 772), (1900, 752), (w, 780), (w, h), (0, h)]), w2, GL2)]
    im = KL.sklej(w, h, par, seed)
    r = np.random.default_rng(seed)

    def rys(d):
        for i in range(12):
            x = 1180 + 26 * i
            d.line([(x, 790 - i), (x, 766 - i)], fill=(250, 246, 234, 255), width=5)
        d.line([(1176, 774), (1470, 762)], fill=(250, 246, 234, 255), width=4)
        for _ in range(150):
            x, y = r.uniform(10, w - 10), r.uniform(830, h - 20)
            d.line([(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 18))], fill=KL.sh(w2, r.uniform(0.8, 1.16)) + (255,), width=2)
    return KL.warstwa(im, rys)


def _y12(x, zbocze):
    """Linia trawy: płasko albo plateau i zbocze w dół w prawo."""
    return 600.0 if not zbocze or x < 700 else 600 + 0.22 * (x - 700) * min(1.0, (x - 700) / 120)


@KL.klocek
def _trawa12(pora="zima", zbocze=False, w=2300, h=420, seed=3111):
    """Bliska trawa (x = 0 arkusza to −510, y = 0 to 560 sceny) z długim cieniem dębu."""
    k = PORY12[pora][4]
    gora = [(x, _y12(x - 510, zbocze) - 560 + 5 * math.sin(x * 0.021)) for x in range(0, w + 60, 60)]
    im = KL.sklej(w, h, [(KL.P([(0, h)] + gora + [(w, h)]), k, dict(TLO, edge=3))], seed)
    r = np.random.default_rng(seed)

    def rys(d):
        if pora != "jesien":  # niskie słońce: długie cienie w prawo
            x0 = 640 if zbocze else 1470
            g = _y12(x0 - 510, zbocze) - 560
            d.polygon([(x0, g + 16), (x0 + 60, g + 16), (x0 + 760, g + 150), (x0 + 620, g + 160)], fill=CIEN12 + (70,))
        for _ in range(620):
            x = r.uniform(6, w - 6)
            y = r.uniform(_y12(x - 510, zbocze) - 560 + 12, h - 4)
            d.line([(x, y), (x + r.uniform(-5, 5), y - r.uniform(8, 20))], fill=KL.sh(k, r.uniform(0.78, 1.2)) + (255,), width=3)
        if pora != "zima":
            for _ in range(80):
                x = r.uniform(6, w - 6)
                y = r.uniform(_y12(x - 510, zbocze) - 560 + 18, h - 10)
                d.ellipse([x - 4, y - 3, x + 4, y + 3], fill=((250, 240, 214) if pora == "wiosna" else (186, 84, 40)) + (255,))
    return KL.warstwa(im, rys)


def scena_12(st, t, pora, zbocze=False):
    u = uk(st, t)
    tlo(st, _wzgorza12(pora))
    with u.obiekt("trawa", "dekoracja", rzad="podloga", p=P_LALKI - 0.020):
        st.put(KL.spr("trawa", _trawa12(pora, zbocze), rim=0, crop=False, pad=0), -510, 560, P_LALKI - 0.020, w=2300, anchor=(0.0, 0.0), shadow=None)


def dab12(st, t, cx, baza, k, pora, p):
    """Dąb od drugiej strony (pień z lewej, gałąź w prawo). Zwraca (x, y) gałęzi z huśtawką."""
    u = uk(st, t)
    with u.obiekt("dąb", "mebel", rzad="lalki", p=p):
        st.put(KL.spr("dąb", _dab(), rim=1, crop=False, pad=0), cx, baza, p, w=960 * k, anchor=(0.5, 1.0), sx=-1, shadow=(6, 8, 10, 0.35), blur=0)
    klad(st, "korona", _korona(PORY12[pora][5]), cx, baza, p + 0.0006, w=960 * k, rodzaj="dekoracja", sx=-1, rot=0.35 * math.sin(t * 1.7) + 0.2 * math.sin(t * 3.1), cien=(8, 10, 12, 0.35))
    return cx + 135 * k, baza - 454 * k


def hustawka12(st, t, kat, ox, oy, k, p, dl=290):
    a = math.radians(kat)
    x, y = ox + dl * k * math.sin(a), oy + dl * k * math.cos(a)
    with uk(st, t).obiekt("sznury huśtawki", "dekoracja", p=p):
        for q in (-1, 1):
            st.line([(ox + 58 * k * q, oy - 4), (x + 62 * k * q * math.cos(a), y - 62 * k * q * math.sin(a))], p, 6 * k, (206, 178, 126), alpha=1.0)
    klad(st, "siedzisko huśtawki", _siedzisko(), x, y, p + 0.0003, w=152 * k, anchor=(0.5, 0.5), rot=-kat, cien=(4, 7, 7, 0.35))
    return x, y


@KL.klocek
def _sluchawka12(w=112, seed=3121):
    """Słuchawka: dwa kubki i uchwyt, czerwono-czarna, z boku."""
    h = 46
    k = (52, 48, 56)
    return KL.sklej(w, h, [(KL.P([(12, 6), (w - 12, 6), (w - 6, 22), (w - 30, 20), (30, 20), (6, 22)]), k, dict(edge=2, shade=0.2)), (KL.P([(3, 16), (31, 16), (35, h - 6), (1, h - 6)]), k, dict(edge=2)), (KL.P([(w - 31, 16), (w - 3, 16), (w - 1, h - 6), (w - 35, h - 6)]), k, dict(edge=2)),
                           (KL.R(3, h - 12, 33, h - 7), (156, 150, 146), GL), (KL.R(w - 33, h - 12, w - 3, h - 7), (156, 150, 146), GL)], seed)


@KL.klocek
def _miesiac12(m="JUN", w=112, h=96, seed=3123):
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (250, 244, 226), dict(kind="gladki", edge=2)), (KL.R(3, 3, w - 3, 28), (200, 52, 44), GL2)], seed + len(m))
    d = ImageDraw.Draw(im)
    KL.napis(d, (w / 2, 61), m, 40, (48, 44, 50), waga=900)
    return im


def sznur12(st, t, pts, p, nazwa="sznur telefonu", gr=6):
    """Sznur telefonu: gruba ciemna linia i jasny skręt na wierzchu."""
    with uk(st, t).obiekt(nazwa, "dekoracja", p=p):
        st.line(pts, p, gr + 3, (34, 32, 40), alpha=0.35, z=-0.05)
        st.line(pts, p + 0.00004, gr, (58, 54, 64), alpha=1.0)
        st.line([(x - 1, y - 2) for x, y in pts], p + 0.00006, 1.8, (150, 144, 150), alpha=0.8)


MIES = ("JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC")


def cz_d_telefon():
    lu, pi, ph = (sl("d_telefon", x) for x in ("Lucas", "picked", "phone"))
    return dict(kartki=[-0.52 + 0.24 * i for i in range(7)], otwiera=lu + 0.05, wyciaga=pi - 0.05, owija=pi + 0.42, halo=ph + 0.12)


def s_d_telefon(st, w, t, T):
    """Z dębu odlatuje siedem miesięcy, jeden za drugim; Lucas otwiera skrzynkę i wyciąga słuchawkę, a sznur owija huśtawkę."""
    cz = cz_d_telefon()
    ka, ot, wy, ow, ha = cz["kartki"], cz["otwiera"], cz["wyciaga"], cz["owija"], cz["halo"]
    e = A.gladko(A.okno(t, 0.25, ot - 0.1))       # za kartkami do Lucasa
    b = A.gladko(A.okno(t, wy + 0.25, ow + 0.62))  # za sznurem z powrotem, szerzej
    kadr(st, t, T, "PO", na=(820 - 390 * e + 232 * b, 372 + 22 * e - 14 * b), ruch_="stoi", pf=P_LALKI, seed=64, drift=0.4, mnoznik=1.30 + 0.08 * e - 0.22 * b, wejscie=(-30, 0, 0.3))
    u = uk(st, t)
    scena_12(st, t, "zima")
    K = 0.80
    ox, oy = dab12(st, t, 880, 662, K, "zima", P_LALKI - 0.0120)
    klad(st, "kapelusz na dębie", kapelusz(True), 1048, 256, P_LALKI - 0.0112, w=88, anchor=(0.5, 0.22), rot=6 * math.sin(t * 2.2) - 5, cien=(4, 6, 7, 0.35))
    szarp = math.exp(-2.4 * (t - ow - 0.15)) * math.sin((t - ow - 0.15) * 9) * 11 if t > ow + 0.15 else 0.0
    hx, hy = hustawka12(st, t, 5 * math.sin(2.6 * t) * (1 - A.okno(t, ow, ow + 0.2)) + szarp, ox, oy, K, P_LALKI - 0.0080)
    # skrzynka na listy z telefonem w środku
    SX, SY = 540, 712
    otw = t >= ot + 0.16
    klad(st, "skrzynka na listy", skrzynka_l(otw), SX, SY, P_LALKI - 0.0030, w=196, rodzaj="mebel", rzad="lalki", rot=2.4 * math.exp(-8 * (t - ot - 0.16)) * math.sin(28 * (t - ot)) if otw else 0.0)
    WX, WY = SX, SY - 200  # otwór skrzynki
    # Lucas dochodzi, otwiera, wyciąga słuchawkę
    ch = A.chod(t, (-0.4, 120), (ot - 0.34, 352))
    sieg = A.gladko(A.okno(t, ot - 0.22, ot + 0.02))
    sluch = A.gladko(A.okno(t, wy, wy + 0.34))
    uch = A.gladko(A.okno(t, wy + 0.34, wy + 0.66))

    def przod(s):
        a = s["punkt"](214, 330)
        kl_ = (SX - 74, SY - 186 + 40 * A.puls(t, ot + 0.10, 0.10, 0.05, 0.2))
        b_ = (a[0] + (kl_[0] - a[0]) * sieg, a[1] + (kl_[1] - a[1]) * sieg)
        g = (s["bark_przod"][0] + 36, s["bark_przod"][1] - 62)
        w1 = (SX - 40 - 60 * sluch, WY - 30 * math.sin(math.pi * min(1, sluch)))
        w1 = (w1[0] + (g[0] - w1[0]) * uch, w1[1] + (g[1] - w1[1]) * uch)
        f = A.gladko(A.okno(t, ot + 0.35, wy))
        c = (b_[0] + (SX - 40 - b_[0]) * f, b_[1] + (WY - b_[1]) * f)
        return w1 if t >= wy else c
    L = u.lalka("Lucas", "lucas12", ch["x"], 392, y=STOPY, flip=1.0, hop=ch["hop"], lean=ch["lean"] + 6 * sieg * (1 - sluch) - 4 * sluch * (1 - uch), przod=blisko(przod), tyl=-16 * math.sin(t * 9) * (ch["hop"] > 0.5) if t < ot - 0.3 else blisko(lambda s: s["punkt"](120, 372), "tyl"), mina=[(0, "neutral"), (ot + 0.2, "zdziwienie"), (wy + 0.3, "radosc")], mowi=[(ha, ha + 0.75)], wejscie=False, kiwa=4 * uch * math.sin(t * 6))
    if t >= wy - 0.02:
        dx, dy = L["przod"]["dlon"]
        rs = -10 + (-72) * uch
        klad(st, "słuchawka", _sluchawka12(), dx + 4 - 14 * uch, dy - 4 - 8 * uch, L["p"] + (0.0030 if uch < 0.5 else -0.0006), w=92, anchor=(0.5, 0.35), rot=rs, z=0.06 if uch < 0.5 else -0.02, cien=(4, 6, 6, 0.4))
        # sznur: ze słuchawki do skrzynki, a od skrzynki po trawie do huśtawki
        a_ = math.radians(rs)
        kx, ky = dx + 4 - 40 * math.cos(a_), dy - 4 - 40 * math.sin(a_) + 12
        zw = 46 * (1 - 0.7 * A.okno(t, wy, wy + 0.2)) + 26
        sznur12(st, t, krzywa((kx, ky), ((kx + WX) / 2 - 10, max(ky, WY) + zw), (WX - 6, WY + 10)), L["p"] + 0.0028, "sznur przy słuchawce", 5)
    bieg = A.okno(t, wy + 0.12, ow + 0.02)
    if bieg > 0:
        lin = krzywa((WX + 34, WY + 22), (WX + 92, 640), (WX + 190, 668), (WX + 300, 640), (hx - 96, hy + 56), (hx - 40, hy + 6), n=9)
        lin = [(x, y + 9 * math.sin(i * 1.1 - t * 14) * (1 - A.okno(t, ow, ow + 0.4))) for i, (x, y) in enumerate(lin)]
        m = max(2, int(len(lin) * bieg))
        sznur12(st, t, lin[:m], P_LALKI - 0.0026)
        # trzy zwoje wokół sznurów huśtawki, jeden za drugim
        for i in range(3):
            q = A.okno(t, ow + 0.02 + 0.15 * i, ow + 0.17 + 0.15 * i)
            if q > 0:
                yy = hy - 14 - 34 * i
                pe = [(hx + 60 * K * 1.12 * math.cos(math.pi * (1 - v)), yy + 13 * math.sin(math.pi * v) - 12 * v) for v in np.linspace(0, q, 14)]
                sznur12(st, t, pe, P_LALKI - 0.0024, f"zwój {i + 1}", 5)
        if t > ow + 0.47:
            kon = krzywa((hx + 60 * K * 1.12, hy - 94), (hx + 108, hy - 40 + 10 * math.sin(t * 8)), (hx + 92, hy + 26 + 8 * math.sin(t * 7)), n=8)
            sznur12(st, t, kon, P_LALKI - 0.0024, "koniec sznura", 5)
    kreski(st, t, ot + 0.16, SX, SY - 210, P_LALKI + 0.004, r=96, ile=8, trwa=0.18)
    # siedem kartek kalendarza odlatuje z dębu w lewo, nad głową Lucasa
    for i, m in enumerate(MIES):
        f = (t - ka[i]) / 1.45
        if 0 <= f < 1:
            q = f ** 1.08
            x = 1010 - 1150 * q
            y = 316 - 104 * math.sin(math.pi * min(0.72, q * 1.0)) - 12 * (i % 3) + 16 * math.sin(f * 7 + i)
            klad(st, f"kartka {m}", _miesiac12(m), x, y, P_LALKI + 0.0060 + 0.0002 * i, w=86, anchor=(0.5, 0.5), rot=9 * math.sin(f * 8 + i), sy=0.72 + 0.28 * abs(math.cos(f * 6 + i)), cien=(6, 9, 9, 0.35))
    swiatlo(st, w, t, barwa=(1.06, 1.0, 0.90), dim=1.06)


# ---------------------------------------------------------------------------------------------------- C: wiosna 2012
@KL.klocek
def _rezerwa(w=190, h=92, seed=3131):
    """Kartka RESERVED z dwiema dziurkami na sznurek."""
    im = KL.sklej(w, h, [(KL.P([(4, 6), (w - 5, 3), (w - 3, h - 5), (6, h - 3)]), (250, 244, 226), dict(kind="gladki", edge=2))], seed)
    d = ImageDraw.Draw(im)
    pisz(d, (w / 2, h * 0.58), "RESERVED", 33, (176, 40, 44))
    for x in (22, w - 22):
        d.ellipse([x - 5, 12, x + 5, 22], fill=(90, 70, 60, 255))
    return im


@KL.klocek
def _rulon(w=150, seed=3133):
    """Gruby rulon z boku: zwoje papieru i czerwony brzeg ostatniej kartki."""
    im = KL.sklej(w, w, [(KL.E(w / 2, w / 2, w / 2 - 4, w / 2 - 4), (246, 238, 218), dict(kind="gladki", edge=3))], seed)

    def rys(d):
        pt = []
        for i in range(260):
            a = i * 0.19
            q = 6 + (w / 2 - 14) * i / 260
            pt.append((w / 2 + q * math.cos(a), w / 2 + q * math.sin(a)))
        d.line(pt, fill=(168, 152, 126, 255), width=3)
        d.arc([7, 7, w - 8, w - 8], 200, 250, fill=(200, 52, 44, 255), width=8)
        d.ellipse([w / 2 - 8, w / 2 - 8, w / 2 + 8, w / 2 + 8], fill=(96, 78, 64, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _rok12(rok="2013", w=96, h=62, seed=3135):
    im = KL.sklej(w, h, [(KL.R(0, 2, w, h - 2), (248, 242, 224), dict(kind="gladki", edge=1)), (KL.R(0, 2, w, 15), (200, 52, 44), GL)], seed + int(rok) % 7)
    d = ImageDraw.Draw(im)
    KL.napis(d, (w / 2, 39), rok, 30, (48, 44, 50), waga=800)
    return im


def cz_d_corka():
    ye, da, fa = sl("d_corka", "years"), sl("d_corka", "daughter"), sl("d_corka", "father")
    return dict(dochodzi=da - 0.45, wiesza=da + 0.05, patrzy=sl("d_corka", "chose") - 0.1, wysuwa=fa - 0.42, toczy=fa - 0.05, lata=ye)


def s_d_corka(st, w, t, T):
    """Lucas wnosi pod górę rulon dziesięciu lat kalendarza, wiesza na huśtawce RESERVED, a rulon wysuwa się spod pachy i toczy w dół."""
    cz = cz_d_corka()
    do, wi, pa, wys, to = cz["dochodzi"], cz["wiesza"], cz["patrzy"], cz["wysuwa"], cz["toczy"]
    e = A.gladko(A.okno(t, 0.2, wi))
    n = A.gladko(A.okno(t, to + 0.70, to + 0.98))
    kadr(st, t, T, "PO", na=(742 - 124 * e - 46 * n, 400 + 10 * e + 24 * n), ruch_="stoi", pf=P_LALKI, seed=67, drift=0.4, mnoznik=1.22 + 0.06 * e + 0.66 * n, wejscie=(40, 10, 0.35))
    u = uk(st, t)
    scena_12(st, t, "wiosna", zbocze=True)
    K = 0.86
    ox, oy = dab12(st, t, 420, 640, K, "wiosna", P_LALKI - 0.0120)
    klad(st, "kapelusz na dębie", kapelusz(True), 612, 212, P_LALKI - 0.0112, w=90, anchor=(0.5, 0.22), rot=5 * math.sin(t * 2.0) - 4, cien=(4, 6, 7, 0.35))
    dot = math.exp(-2.6 * (t - wi)) * math.sin((t - wi) * 7) * 6 if t > wi else 0.0
    kat = 3.2 * math.sin(2.2 * t) * (1 - A.okno(t, do - 0.2, do + 0.1)) + dot + 2.2 * math.sin(2.2 * (t - pa)) * A.okno(t, pa, pa + 0.6)
    hx, hy = hustawka12(st, t, kat, ox, oy, K, P_LALKI - 0.0080)
    # Lucas: pod górę od prawej, z rulonem pod pachą
    ch = A.chod(t, (-0.4, 1010), (do, 716))
    X = ch["x"]
    KEY, H = "lucas12", 372
    gy = _y12(X, True) + 34
    # kiedy rulon jest pod pachą, tylna ręka go obejmuje; przednia wiesza kartkę
    si = A.gladko(A.okno(t, wi - 0.42, wi))
    od_ = A.gladko(A.okno(t, wi + 0.30, wi + 0.62))
    zl = A.gladko(A.okno(t, to + 0.10, to + 0.40))
    RW = 142
    ob = A.gladko(A.okno(t, wys, to))
    cel_k = (hx + 6, hy - 10)

    def przod(s):
        a = s["punkt"](214, 322)
        q = si * (1 - od_)
        x, y = a[0] + (cel_k[0] + 40 - a[0]) * q, a[1] + (cel_k[1] - 16 - a[1]) * q
        g = (hx + 44, hy - 88)  # potem trzyma sznur huśtawki
        return x + (g[0] - x) * od_, y + (g[1] - y) * od_
    r_x, r_y = X + 72, gy - 192
    L = u.lalka("Lucas", KEY, X, H, y=gy, flip=-1.0, hop=ch["hop"], lean=ch["lean"] - 4 * (1 - e) - 5 * si * (1 - od_), przod=blisko(przod), tyl=blisko(lambda s: (r_x + 4, r_y + 62 - 6 * ob), "tyl"), rece=0.0060, mina=[(0, "zmeczenie"), (do + 0.1, "neutral"), (wi, "radosc"), (to + 0.05, "zdziwienie"), (to + 0.42, "radosc")], wejscie=False, kiwa=6 * od_ * math.sin(t * 2.4) - 8 * A.puls(t, to, 0.12, 0.10, 0.2))
    # rulon: pod pachą, wysuwa się, toczy ze wzgórza i zostawia lata
    if t < wys:
        rx, ry, rr = r_x, r_y + 2.5 * math.sin(t * 9) * (ch["hop"] > 0.5), 2 * math.sin(t * 9)
    elif t < to:
        rx, ry, rr = r_x + 26 * ob, r_y + (_y12(r_x + 26, True) + 40 - RW / 2 - r_y) * ob ** 1.8, 40 * ob
    else:
        v = t - to
        rx = r_x + 26 + 230 * v + 380 * v * v
        ry = _y12(rx, True) + 40 - RW / 2 - 16 * abs(math.sin(v * 9)) * math.exp(-1.5 * v)
        rr = 40 + math.degrees((rx - r_x - 26) / (RW / 2))
    if t > to:  # wstęga lat na trawie
        x0 = r_x + 40
        m = int((rx - x0) / 74)
        for i in range(max(0, min(10, m))):
            xx = x0 + 40 + 74 * i
            yy = _y12(xx, True) + 26
            klad(st, f"rok {2013 + i}", _rok12(str(2013 + i)), xx, yy, P_LALKI - 0.0040, w=76, anchor=(0.5, 0.5), rot=math.degrees(math.atan2(_y12(xx + 30, True) - _y12(xx - 30, True), 60)) + 2 * math.sin(i * 2), sy=0.8, cien=(3, 4, 4, 0.35))
    klad(st, "rulon dziesięciu lat", _rulon(), rx, ry, L["p"] - 0.0010 if t < to else L["p"] + 0.0030, w=RW, anchor=(0.5, 0.5), rot=rr, z=0.04, cien=(8, 11, 11, 0.42))
    if t < to:
        klad(st, "etykieta rulonu", _dziesiec(), rx + 14, ry - 16, L["p"] - 0.0008, w=92, anchor=(0.5, 0.5), rot=-6, z=0.05, cien=(3, 4, 4, 0.4))
        if 0.3 < t < wys:
            u.napis("etykieta rulonu", (0.06, 0.1, 0.94, 0.9), "10 YEARS", oprocz=("Lucas",))
    # kartka RESERVED
    if t >= wi - 0.42:
        if t < wi:
            dx, dy = L["przod"]["dlon"]
            klad(st, "kartka RESERVED", _rezerwa(), dx - 40 * si, dy + 6, L["p"] + 0.0082, w=128, anchor=(0.5, 0.2), rot=-8 * (1 - si), cien=(5, 7, 7, 0.4))
        else:
            klad(st, "kartka RESERVED", _rezerwa(), hx, hy + 8, P_LALKI - 0.0070, w=140, anchor=(0.5, 0.12), rot=-kat + 5 * math.exp(-3 * (t - wi)) * math.sin((t - wi) * 14), cien=(5, 7, 7, 0.4))
            if t > wi + 0.7:
                u.napis("kartka RESERVED", (0.04, 0.25, 0.96, 0.95), "RESERVED")
    kreski(st, t, to, r_x + 26, _y12(r_x, True) + 30, P_LALKI + 0.006, r=96, ile=8, trwa=0.18)
    swiatlo(st, w, t, barwa=(1.03, 1.03, 0.97), dim=1.10)


@KL.klocek
def _dziesiec(w=150, h=74, seed=3137):
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (200, 52, 44), dict(kind="gladki", edge=2))], seed)
    d = ImageDraw.Draw(im)
    KL.napis(d, (w / 2, 26), "10", 38, (252, 244, 224), waga=900)
    KL.napis(d, (w / 2, 55), "YEARS", 25, (252, 244, 224), waga=900)
    return im


# ---------------------------------------------------------------------------------------------------- D: jesień 2012
@KL.klocek
def _kolo12(w=150, seed=3141):
    """Koło sterowe: drewniany pierścień, osiem szprych z uchwytami, mosiężna piasta."""
    c, R = w / 2, w * 0.33
    k = (150, 96, 56)
    par = []
    for i in range(4):
        a = math.pi * i / 4
        par.append((KL.L([(c - (w / 2 - 5) * math.cos(a), c - (w / 2 - 5) * math.sin(a)), (c + (w / 2 - 5) * math.cos(a), c + (w / 2 - 5) * math.sin(a))], w * 0.055), KL.sh(k, 0.9), GL2))
    im = KL.sklej(w, w, par, seed)
    pie = Image.new("RGBA", (w, w), (0, 0, 0, 0))
    d = ImageDraw.Draw(pie)
    d.ellipse([c - R - 7, c - R - 7, c + R + 7, c + R + 7], outline=KL.sh(k, 0.66) + (255,), width=20)
    d.ellipse([c - R - 5, c - R - 5, c + R + 5, c + R + 5], outline=KL.sh(k, 1.12) + (255,), width=14)
    d.ellipse([c - 17, c - 17, c + 17, c + 17], fill=(112, 82, 40, 255))
    d.ellipse([c - 14, c - 14, c + 14, c + 14], fill=(206, 160, 84, 255))
    im.alpha_composite(pie)
    return im


@KL.klocek
def _gniazdko(w=96, h=210, seed=3143):
    """Puste gniazdko na słupku: dwie szparki i uziemienie."""
    im = KL.sklej(w, h, [(KL.R(38, 70, 58, h - 2), (150, 112, 76), dict(edge=2)), (KL.R(8, 6, w - 8, 92), (240, 236, 224), dict(kind="gladki", edge=3))], seed)

    def rys(d):
        d.rounded_rectangle([20, 18, w - 20, 80], 12, fill=(222, 216, 200, 255), outline=(160, 152, 138, 255), width=3)
        for x in (36, 56):
            d.rectangle([x, 32, x + 6, 50], fill=(36, 32, 36, 255))
        d.ellipse([w / 2 - 6, 58, w / 2 + 6, 70], fill=(36, 32, 36, 255))
    return KL.warstwa(im, rys)


@KL.klocek
def _wtyczka(w=92, h=48, seed=3145):
    return KL.sklej(w, h, [(KL.R(62, 11, w - 3, 18), (206, 200, 186), GL), (KL.R(62, 30, w - 3, 37), (206, 200, 186), GL), (KL.P([(4, 18), (24, 6), (64, 4), (64, h - 4), (24, h - 6), (4, 30)]), (58, 54, 64), dict(edge=2, shade=0.2))], seed)


def cz_d_doradca():
    ta, ad, no = sl("d_doradca", "took"), sl("d_doradca", "advise"), sl("d_doradca", "nobody")
    return dict(rysuje=(0.1, 2.6), olbrzym=ta, jedzie=ad - 0.25, wtyczka=no + 0.04, najazd=sl("d_doradca", "listen") - 0.1)


def s_d_doradca(st, w, t, T):
    """Lucas na huśtawce doradza do słuchawki; olbrzym za wzgórzem kręci kołem; sznur biegnie przez trawę do wtyczki obok pustego gniazdka."""
    cz = cz_d_doradca()
    je, wt, nj = cz["jedzie"], cz["wtyczka"], cz["najazd"]
    e = A.okno(t, je, wt)
    e = e * e * (3 - 2 * e)
    kadr(st, t, T, "PO", na=(500 + 484 * e, 392 + 138 * e), ruch_="stoi", pf=P_LALKI, seed=71, drift=0.4, mnoznik=1.22 + 0.06 * A.okno(t, 0, je) + 0.52 * e + 0.05 * A.okno(t, wt, T), wejscie=(-30, 0, 0.35))
    u = uk(st, t)
    tlo(st, _wzgorza12("jesien"))
    # olbrzym za wzgórzem, plecami, kręci kołem
    kr = 40 * math.sin(1.9 * (t - cz["olbrzym"])) * A.okno(t, cz["olbrzym"] - 0.2, cz["olbrzym"] + 0.3)
    og = u.lalka("olbrzym", "olbrzym", 900, 660, y=1010, flip=1.0, rzad="sciana", glebia=0.02, przod=lambda s: (1030 + 40 * math.sin(math.radians(kr)), 440 + 22 * math.cos(math.radians(kr))), tyl=lambda s: (1024 - 30 * math.sin(math.radians(kr)), 500), wejscie=False, lean=3 * math.sin(1.9 * t), mina="neutral", twarz_zakryta=True)
    klad(st, "koło sterowe olbrzyma", _kolo12(), 1046, 466, og["p"] + 0.004, w=150, anchor=(0.5, 0.5), rot=2.2 * kr, rodzaj="rzecz", cien=(4, 6, 7, 0.35))
    with u.obiekt("bliskie wzgórze", "dekoracja", rzad="podloga", p=0.62):
        st.put(KL.spr("bliskie wzgórze", _garb12(), rim=0, crop=False, pad=0), -510, 470, 0.62, w=2300, anchor=(0.0, 0.0), shadow=(0, -5, 10, 0.3))
    with u.obiekt("trawa", "dekoracja", rzad="podloga", p=P_LALKI - 0.020):
        st.put(KL.spr("trawa", _trawa12("jesien"), rim=0, crop=False, pad=0), -510, 560, P_LALKI - 0.020, w=2300, anchor=(0.0, 0.0), shadow=(0, -4, 8, 0.25))
    K = 0.84
    ox, oy = dab12(st, t, 232, 652, K, "jesien", P_LALKI - 0.0120)
    kat = 5.5 * math.sin(2.0 * t + 0.4)
    hx, hy = hustawka12(st, t, kat, ox, oy, K, P_LALKI - 0.0080)
    H = 352
    ry0, ry1 = cz["rysuje"]
    rys_ = A.okno(t, ry0, ry0 + 0.25) * (1 - A.gladko(A.okno(t, je + 0.1, je + 0.5)))
    fa = 5.2 * t

    def tyl(s):  # rysuje palcem w powietrzu ósemki
        a = s["punkt"](196, 330)
        b = (hx + 122 + 34 * math.sin(fa), hy - 142 + 34 * math.sin(2 * fa))
        return a[0] + (b[0] - a[0]) * rys_, a[1] + (b[1] - a[1]) * rys_
    L = u.lalka("Lucas", "lucas12", hx, H, y=y_siedzi("lucas12", H, hy - 6), siedzi=True, nogi=hy + 92, flip=1.0, lean=2 - 0.8 * kat, przod=blisko(tyl), tyl=blisko(lambda s: (s["bark_przod"][0] + 30, s["bark_przod"][1] - 54), "tyl"), rece=0.0030, mina=[(0, "neutral"), (0.5, "radosc"), (3.0, "neutral")], mowi=[(0.1, 2.9)], wejscie=False, kiwa=4 * math.sin(t * 5))
    klad(st, "deska huśtawki", _siedzisko(), hx, hy - 2, L["p"] + 0.0006, w=152 * K, anchor=(0.5, 0.5), rot=-kat, cien=(3, 5, 5, 0.35))  # siedzi NA desce: deska przed udami
    dx, dy = L["tyl"]["dlon"]
    klad(st, "słuchawka", _sluchawka12(), dx - 8, dy - 10, L["p"] - 0.0006, w=80, anchor=(0.5, 0.35), rot=-82 + 4 * math.sin(t * 5), z=-0.02, cien=(4, 6, 6, 0.4))
    # ślad palca: kreska w powietrzu, znika za ruchem
    if rys_ > 0.5:
        sl_ = [(hx + 122 + 34 * math.sin(5.2 * (t - 0.04 * i)) + 14, hy - 154 + 34 * math.sin(10.4 * (t - 0.04 * i))) for i in range(26) if t - 0.05 * i > ry0]
        if len(sl_) > 2:
            with u.obiekt("kreska w powietrzu", "dekoracja", p=P_LALKI + 0.006):
                st.line(sl_, P_LALKI + 0.006, 6, (252, 248, 234), alpha=0.95)
    # sznur przez całą trawę; fala od mówienia biegnie do końca i odbija się od wtyczki
    WX, WY = 1000, 668
    pt = krzywa((dx - 6, dy + 34), (hx + 26, 560), (hx + 60, 660), (620, 684), (760, 662), (880, 690), (WX - 36, WY + 2), n=10)
    pt = [(x, y + (7 * math.sin(i * 0.55 - t * 9) * math.exp(-0.5 * abs(x - 620) / 400) if y > 640 else 0)) for i, (x, y) in enumerate(pt)]
    sznur12(st, t, pt, P_LALKI - 0.0030, gr=6)
    drg = 3 * math.sin(t * 9) * (1 - A.okno(t, nj - 0.6, nj))
    klad(st, "wtyczka", _wtyczka(), WX - 40, WY + 0.4 * drg, P_LALKI - 0.0024, w=74, anchor=(0.0, 0.5), rot=drg, cien=(5, 6, 6, 0.45))
    klad(st, "puste gniazdko", _gniazdko(), 1112, 706, P_LALKI - 0.0050, w=96, rodzaj="mebel", rzad="lalki")
    if t > wt + 0.1:
        u.w_kadrze("puste gniazdko", "puste gniazdko w kadrze")
        u.w_kadrze("wtyczka", "wtyczka w kadrze")
    r = np.random.default_rng(81)
    for i in range(16):  # liście niesione wiatrem
        a = -1.0 + 0.45 * i
        f = (t - a) / 2.2
        y0 = 480 + 170 * r.random()
        if 0 < f < 1:
            klad(st, f"liść {i}", _lisc(i % 3), 120 + 1180 * f, y0 + 34 * math.sin(f * 9 + i), P_LALKI + 0.004, w=22, anchor=(0.5, 0.5), rot=560 * f + 50 * i, cien=(3, 5, 5, 0.3))
    swiatlo(st, w, t, barwa=(0.98, 1.0, 1.02), dim=1.04)


@KL.klocek
def _garb12(w=2300, h=420, seed=3147):
    """Wzgórze, zza którego wystaje olbrzym."""
    k = (138, 128, 92)
    im = KL.sklej(w, h, [(KL.P([(0, 90), (380, 60), (800, 84), (1240, 30), (1560, 20), (1900, 62), (w, 50), (w, h), (0, h)]), k, dict(TLO, edge=3))], seed)
    r = np.random.default_rng(seed)
    return KL.warstwa(im, lambda d: [d.line([(x, y), (x + r.uniform(-4, 4), y - r.uniform(8, 18))], fill=KL.sh(k, r.uniform(0.8, 1.16)) + (255,), width=2) for x, y in zip(r.uniform(10, w - 10, 260), r.uniform(110, h - 10, 260))])


# ------------------------------------------------------------------------------------------------ E: 2026, ostatnie światło
ZL26, SIN26, DAB26, TR26 = (240, 176, 74), (111, 100, 128), (60, 58, 46), (203, 191, 157)


@KL.klocek
def _niebo26(w=2300, h=1120, seed=3201):
    """Zachód z dartych pasów papieru: od sinego fioletu do niskiego złota, wielkie słońce i dalekie wzgórza w kontrze."""
    r = np.random.default_rng(seed)
    kol = [SIN26, (134, 108, 130), (164, 120, 122), (196, 138, 106), (224, 156, 88), ZL26, (250, 202, 112)]
    par = [(KL.R(0, 0, w, h), kol[0], dict(TLO, contrast=0.6))]
    for i, y in enumerate((250, 372, 482, 580, 664, 738)):
        gora = [(x, y + 16 * math.sin(x * 0.0052 + i * 1.7) + r.uniform(-5, 5)) for x in range(-40, w + 80, 80)]
        par.append((KL.P([(-40, h)] + gora + [(w + 40, h)]), kol[i + 1], dict(kind="gladki", edge=3, contrast=0.6)))
    sx, sy = 1296, 742
    par += [(KL.E(sx, sy, 172, 172), KL.mix(kol[6], (255, 238, 176), 0.4), GL2), (KL.E(sx, sy, 122, 122), (255, 240, 186), GL2)]
    for cx, cy, q in ((560, 330, 1.2), (1720, 420, 1.0), (980, 500, 0.8)):  # chmury jak kreski
        par.append((KL.M(KL.E(cx, cy, 190 * q, 11 * q), KL.E(cx - 70 * q, cy - 9 * q, 90 * q, 10 * q), KL.E(cx + 84 * q, cy + 9 * q, 110 * q, 9 * q)), KL.mix(kol[4], (255, 226, 170), 0.35), GL2))
    par += [(KL.P([(0, 852), (360, 800), (760, 842), (1160, 796), (1560, 838), (1960, 790), (w, 826), (w, h), (0, h)]), (150, 118, 116), GL2),
            (KL.P([(0, 906), (420, 868), (900, 894), (1380, 862), (1860, 890), (w, 868), (w, h), (0, h)]), (122, 100, 104), GL2)]
    return KL.sklej(w, h, par, seed)


def _y26(x):
    """Grzbiet: łagodny garb, najwyżej przy x = 560, dalej w dół w prawo."""
    return 588 + 0.000085 * (x - 560) ** 2


@KL.klocek
def _grzbiet26(w=2900, h=420, seed=3211):
    """Bliski grzbiet z siwą trawą (x = 0 arkusza to −800, y = 0 to 540 sceny); krawędź w złotym świetle, dół w cieniu."""
    gora = [(x, _y26(x - 800) - 540 + 4 * math.sin(x * 0.023)) for x in range(0, w + 60, 50)]
    im = KL.sklej(w, h, [(KL.P([(0, h)] + gora + [(w, h)]), TR26, dict(TLO, edge=3))], seed)
    a = np.asarray(im, np.float32).copy()
    yy = np.arange(h, dtype=np.float32)[:, None] - np.interp(np.arange(w), [q[0] for q in gora], [q[1] for q in gora])[None, :]
    k = np.clip(yy / 230.0, 0, 1)[..., None]
    a[..., :3] = a[..., :3] * (1 - k) + a[..., :3] * k * np.array([0.52, 0.47, 0.56], np.float32)
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA")
    r = np.random.default_rng(seed)

    def rys(d):
        for _ in range(900):
            x = r.uniform(6, w - 6)
            y0 = _y26(x - 800) - 540
            g = r.random() ** 1.7
            y = y0 + 10 + g * (h - y0 - 20)
            c = KL.mix(KL.mix((250, 220, 150), TR26, min(1, g * 3)), (112, 98, 104), g)
            d.line([(x, y), (x + r.uniform(4, 15), y - r.uniform(10, 24))], fill=KL.sh(c, r.uniform(0.86, 1.14)) + (255,), width=3)  # kładą się z wiatrem
    return KL.warstwa(im, rys)


@KL.klocek
def _tasma26(d_=78, seed=3221):
    """Rolka taśmy klejącej z boku: kremowy krąg, tekturowy środek."""
    c = d_ / 2
    im = KL.sklej(d_, d_, [(KL.E(c, c, c - 3, c - 3), (238, 214, 158), GL2), (KL.E(c, c, c * 0.52, c * 0.52), (164, 122, 82), GL2), (KL.E(c, c, c * 0.40, c * 0.40), (88, 66, 58), GL)], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([c - q, c - q, c + q, c + q], outline=(206, 178, 122, 190), width=2) for q in (c * 0.66, c * 0.82)])


def cz_d_trzy2026():
    to, th = sl("d_trzy2026", "today"), sl("d_trzy2026", "three")
    sta = min(5.05, koniec_kw("d_trzy2026") + 0.30)   # staje z pustymi rękami tuż po „make”
    return dict(wiatr=to - 0.10, okladki=[to, to + 0.16, to + 0.32], siega=[min(1.75, th - 1.10), min(2.45, th - 0.45)], goni=th - 0.04, znika=[sta - 0.75, sta - 0.43, sta - 0.10], staje=sta)


def s_d_trzy2026(st, w, t, T):
    """Siwy Lucas idzie grzbietem pod słońce; wiatr wyciąga mu spod swetra trzy puste okładki, on goni je, a taśma rozwija się za nim od huśtawki."""
    cz = cz_d_trzy2026()
    ok, go, zn, sta = cz["okladki"], cz["goni"], cz["znika"], cz["staje"]
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 470), (go - 0.3, 520), (sta, 850), (T, 862)), 380), ruch_="stoi", pf=P_LALKI, seed=80, drift=0.4, mnoznik=A.tor(t, (0, 1.20), (go, 1.16), (sta, 1.06), (T, 1.04)), wejscie=(30, 0, 0.35))
    u = uk(st, t)
    tlo(st, _niebo26())
    swieci(st, 790, 440, 1250, P_SC + 0.02, alpha=0.42, barwa=(1.0, 0.86, 0.52))
    with u.obiekt("trawa", "dekoracja", rzad="podloga", p=P_LALKI - 0.020):
        st.put(KL.spr("grzbiet 2026", _grzbiet26(), rim=0, crop=False, pad=0), -800, 540, P_LALKI - 0.020, w=2900, anchor=(0.0, 0.0), shadow=None)
    # dąb i huśtawka: ciemne pod słońce; wiatr dmie coraz mocniej
    wi = 0.35 + 0.65 * A.okno(t, cz["wiatr"], cz["wiatr"] + 0.4) * (1 - 0.6 * A.okno(t, sta - 0.5, T))
    K, bx = 0.80, 128
    with u.obiekt("dąb", "mebel", rzad="lalki", p=P_LALKI - 0.0120):
        st.put(KL.spr("dąb", _dab(), rim=1, crop=False, pad=0), bx, _y26(bx) + 44, P_LALKI - 0.0120, w=960 * K, anchor=(0.5, 1.0), sx=-1, shadow=None, blur=0, tint=(0.56, 0.60, 0.62))
    klad(st, "korona", _korona("lato"), bx, _y26(bx) + 44, P_LALKI - 0.0114, w=960 * K, rodzaj="dekoracja", sx=-1, rot=(0.5 * math.sin(t * 2.3) + 0.3 * math.sin(t * 4.1) + 0.5) * wi, cien=None, tint=(0.62, 0.50, 0.58))
    ox, oy = bx + 135 * K, _y26(bx) + 44 - 454 * K
    kat = (9 + 5 * wi) * math.sin(2.1 * t + 0.5) + 5 * wi
    hx, hy = hustawka12(st, t, kat, ox, oy, K, P_LALKI - 0.0080)
    # Lucas: idzie, staje, wyciąga ręce, biegnie, zostaje na grzbiecie z pustymi rękami
    H = 330
    ch = A.chod(t, (-0.4, 330), (ok[0] + 0.10, 484), (go, 500), (sta, 930), (T, 934), krok=9.0)
    X, bieg = ch["x"], A.okno(t, go, go + 0.25) * (1 - A.gladko(A.okno(t, sta - 0.45, sta)))
    gy = _y26(X) + 34
    podsk = 26 * A.puls(t, cz["siega"][0], 0.16, 0.02, 0.16) + 30 * A.puls(t, cz["siega"][1], 0.16, 0.02, 0.16)
    opad = A.gladko(A.okno(t, sta, sta + 0.45))

    def lot(i, q):
        """Okładka i w chwili q: (x, y, obrót, sx)."""
        t0 = ok[i]
        sx0, sy0 = 520, _y26(500) - 128  # brzeg swetra
        cx, cy = (688, 752, 672)[i], (330, 246, 176)[i]
        if q < go + 0.15 * i:
            e = 1 - (1 - A.okno(q, t0, t0 + 0.62)) ** 2.2
            wis = A.okno(q, t0 + 0.4, t0 + 0.9)
            x = sx0 + (cx - sx0) * e + wis * (26 * math.sin(2.3 * q + 2 * i) + 16 * (q - t0 - 0.5))
            y = sy0 + (cy - sy0) * e - (50, 0, -34)[i] * math.sin(math.pi * e) + wis * 20 * math.sin(3.1 * q + 1.3 * i)
            return x, y, 200 * e * (1, -1, 1)[i] + 14 * math.sin(3.4 * q + i) * wis - 200 * (1, -1, 1)[i], 1.0 - 0.55 * abs(math.sin(2.7 * q + 1.1 * i)) * wis
        a = go + 0.15 * i
        x0, y0, r0, s0 = lot(i, a - 1e-4)
        v = (q - a) / (zn[i] - a)
        x = x0 + (1290 + 60 * i - x0) * v ** 1.12
        ziem = _y26(x) - 52
        pod = (118 - 30 * i) * abs(math.cos(math.pi * (1.6 + 0.4 * i) * v)) * (1 - 0.35 * v)  # turla się i podskakuje po trawie
        zej = A.gladko(A.okno(v, 0, 0.26))
        y = y0 + (ziem - pod - y0) * zej + 230 * A.okno(v, 0.86, 1.0) ** 1.5
        return x, y, r0 + 760 * v, s0 + (0.86 - s0) * zej
    for i in range(3):
        if ok[i] - 0.02 < t < zn[i]:
            x, y, rot, sx = lot(i, t)
            v = A.okno(t, go, zn[i])
            pp = P_LALKI + 0.0066 - (0.0286 + 0.0016 * i) * A.gladko(A.okno(v, 0.55, 0.8)) + 0.0004 * i  # na końcu wpada za grzbiet
            e = A.okno(t, ok[i], ok[i] + 0.3)
            klad(st, f"pusta okładka {i + 1}", pusta_w(seed=3061 + i), x, y, pp, w=86 * (0.75 + 0.25 * e), anchor=(0.5, 0.5), rot=rot, sx=max(0.25, sx), cien=(5, 8, 8, 0.35), tint=(0.92, 0.86, 0.86), rzad="lalki" if v < 0.5 else "podloga")

    def przod(s):
        a = s["punkt"](212, 330)
        g = max((A.puls(t, q - 0.12, 0.2, 0.06, 0.2) for q in cz["siega"]), default=0)
        x, y, *_ = lot(0 if t < 2.2 else 1, min(t, go))
        c = (x - 30, y + 24)
        q = max(g, 0.75 * bieg)
        if bieg > 0.05:
            c = (s["bark_przod"][0] + 130, s["bark_przod"][1] - 26 + 12 * math.sin(t * 13))
        z = 0.45 * A.puls(t, ok[0] + 0.10, 0.12, 0.35, 0.25)  # łapie się za sweter
        b = (s["bark_przod"][0] + 34, s["bark_przod"][1] + 92)
        a = (a[0] + (b[0] - a[0]) * z * 2, a[1] + (b[1] - a[1]) * z * 2)
        return a[0] + (c[0] - a[0]) * q, a[1] + (c[1] - a[1]) * q
    L = u.lalka("Lucas", "lucas26", X, H, y=gy - podsk, flip=1.0, hop=ch["hop"] * (1 + 0.8 * bieg), lean=ch["lean"] + 11 * bieg - 3 * opad - 5 * A.puls(t, ok[0], 0.1, 0.2, 0.3), przod=blisko(przod), tyl=blisko(lambda s: (s["bark_tyl"][0] - 26 - 44 * bieg, s["bark_tyl"][1] + 104 - 30 * bieg), "tyl"), rece=0.0030,
                mina=[(0, "neutral"), (ok[0], "zdziwienie"), (go - 0.1, "strach"), (sta - 0.2, "zmeczenie")], wejscie=False, kiwa=-9 * A.okno(t, ok[1], ok[1] + 0.3) * (1 - bieg) + 6 * opad, tint=(0.80, 0.74, 0.76))
    # taśma: koniec przykleił się do huśtawki i rozwija się za Lucasem
    dx, dy = L["tyl"]["dlon"]
    rx, ry = dx - 6, dy + 16
    n, pts = 22, []
    for i in range(n + 1):
        q = i / n
        zwis = min(120.0, 0.30 * (rx - hx)) * math.sin(math.pi * q) * (1 - 0.55 * bieg)
        x = hx + 40 + (rx - 30 - hx - 40) * q
        y = hy + (ry - hy) * q + zwis + (10 * wi) * math.sin(q * 15 - t * 9) * math.sin(math.pi * q)
        pts.append((x, min(y, _y26(x) + 30)))
    with u.obiekt("taśma klejąca", "dekoracja", p=L["p"] - 0.0012):
        st.line(pts, L["p"] - 0.0012, 10, (244, 220, 164), alpha=1.0)
        st.line([(x, y + 3) for x, y in pts], L["p"] - 0.00115, 2, (190, 156, 104), alpha=0.8)
    klad(st, "rolka taśmy", _tasma26(), rx, ry, L["p"] - 0.0008, w=54, anchor=(0.5, 0.5), rot=-(X - 330) * 2.4, cien=(4, 6, 6, 0.35))
    r = np.random.default_rng(80)
    for i in range(20):  # źdźbła i liście z wiatrem, za lalką, żeby nie zasłaniały twarzy
        a0, y0, sp = -0.9 + 0.34 * i, r.uniform(210, 640), r.uniform(1.0, 1.5)
        f = (t - a0) / sp
        if 0 < f < 1:
            klad(st, f"liść {i}", _lisc(i % 3), -60 + 1560 * f, y0 + 30 * math.sin(f * 8 + i), P_LALKI - 0.003, w=16, anchor=(0.5, 0.5), rot=600 * f + 40 * i, cien=None, tint=(0.8, 0.66, 0.6))
    swieci(st, 800, 470, 1500, P_LALKI + 0.012, alpha=0.13, barwa=(1.0, 0.82, 0.48))
    swiatlo(st, w, t, barwa=(1.06, 0.99, 0.90), dim=1.02)
