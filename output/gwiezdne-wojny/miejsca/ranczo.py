"""Ranczo na wzgórzu (`ranczo`): dąb z huśtawką, skrzynka na listy, wzgórza jak tablice na szynach.

Warianty: A — lata 80., cztery pory roku przesuwają się za dębem (`czekanie`, `czekanie_dzieci`); B–E dochodzą w aktach 6 i 7.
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
    par = [(KL.P([(560, h - 3), (590, 640), (584, 470), (620, 400), (690, 396), (714, 480), (706, 640), (752, h - 3)]), PIEN, dict(edge=3, shade=0.2)),
           (KL.L([(640, 450), (520, 372), (330, 346), (150, 356)], 38), PIEN, dict(edge=2)), (KL.L([(340, 348), (230, 300), (170, 236)], 20), PIEN, GL2),
           (KL.L([(650, 430), (640, 280), (560, 130)], 40), PIEN, dict(edge=2)), (KL.L([(668, 440), (790, 320), (880, 180)], 36), PIEN, dict(edge=2)), (KL.L([(644, 300), (740, 170), (750, 70)], 22), PIEN, GL2),
           (KL.L([(590, 190), (470, 120), (420, 60)], 18), PIEN, GL2), (KL.L([(840, 250), (920, 240)], 14), PIEN, GL2)]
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
    return dict(okladki=[0.62, th - 0.04, sto - 0.36], siada=sto + 0.40, lato=(-0.35, 1.25), jesien=(wa - 0.05, wa + 0.55), zima=(six - 0.02, six + 0.50))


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
    kadr(st, t, T, "PO", na=(660 - 184 * e, 414 + 40 * e), ruch_="stoi", pf=P_LALKI, seed=57, drift=0.5, mnoznik=1.34 + 0.14 * A.gladko(A.okno(t, 0.6, la)) - 0.08 * e, wejscie=(24, 0, 0.3))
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
