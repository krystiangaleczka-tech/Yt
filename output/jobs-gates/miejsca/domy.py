"""Miejsce: dwa domy na wzgórzach, między nimi czerwona nitka z dwoma papierowymi kubkami (motyw przewodni filmu).

Z lewej ciepły dom Jobsa ze spadzistym dachem (morela, orzech), z prawej chłodny, płaski dom Gatesa (mokry granit, morska
zieleń). Noc albo zmierzch, dolina z rzeką mgły, świerki. Wariant `blisko` pokazuje same duże okna.
Ujęcia: kurtyna, hak_nigdy, hak_pytanie, sad_pytanie; k_odp bierze stąd domy jako wspomnienie.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, SW, sl

MIEJSCE = "domy"
PLENER = True
OKNO_L, OKNO_P = (300, 420), (980, 420)  # środki dużych okien w planie ogólnym
P_NIT = W.P_SC + 0.03


@KL.klocek
def dom_jobsa(seed=501):
    """Dom Jobsa (arkusz 720 × 660): duże okno (380, 300, 640, 524), drzwi, komin."""
    im = KL.fasada(720, 660, (206, 142, 98), wzor="cegla", okna=[(380, 300, 640, 524), (90, 300, 210, 420)], drzwi=[(110, 460, 220, 660)], dach="spadzisty",
                   dach_kol=(112, 66, 50), opaska=(246, 232, 204), cokol=(628, (120, 84, 62)), seed=seed).copy()
    return im


@KL.klocek
def dom_gatesa(seed=503):
    """Dom Gatesa (arkusz 760 × 560): duże okno (120, 170, 380, 394), wąskie okna, płaski dach."""
    return KL.fasada(760, 560, (92, 122, 128), wzor="panele", okna=[(120, 170, 380, 394), (470, 170, 690, 250)], drzwi=[(520, 320, 630, 560)], dach="plaski",
                     dach_kol=(52, 70, 76), opaska=(176, 204, 204), cokol=(528, (56, 72, 78)), seed=seed)


@KL.klocek
def dolina(noc=True, seed=505):
    """Dwa wzgórza i dolina (arkusz 2600 × 460); dół pełny."""
    a, b = ((52, 62, 60), (40, 60, 64)) if noc else ((112, 104, 70), (76, 100, 92))
    parts = [(KL.P([(0, 60), (300, 30), (760, 40), (1000, 120), (1180, 220), (1300, 244), (1420, 222), (1600, 124), (1840, 36), (2300, 28), (2600, 60), (2600, 460), (0, 460)]), KL.mix(a, b, 0.5), dict(edge=3)),
             (KL.P([(0, 60), (300, 30), (760, 40), (1000, 120), (1180, 220), (1290, 246), (1240, 460), (0, 460)]), a, dict(edge=3, shade=0.2)),
             (KL.P([(1300, 246), (1420, 222), (1600, 124), (1840, 36), (2300, 28), (2600, 60), (2600, 460), (1380, 460)]), b, dict(edge=3, shade=0.2))]
    import random
    r = random.Random(seed)
    for _ in range(46):
        x, y = r.uniform(20, 2560), r.uniform(150, 440)
        parts.append((KL.P([(x, y), (x + 8, y - 26), (x + 14, y), (x + 24, y - 20), (x + 26, y + 2)]), KL.sh(a if x < 1300 else b, r.uniform(1.12, 1.4)), dict(edge=1, cien=0.2)))
    return KL.sklej(2600, 460, parts, seed)


@KL.klocek
def gory(noc=True, seed=509):
    """Dwa pasma gór w dali (arkusz 2600 × 420), bez własnego nieba."""
    import random
    r = random.Random(seed)
    parts = []
    for k, (y, kol) in enumerate(((70, (66, 76, 122) if noc else (150, 104, 128)), (150, (44, 56, 92) if noc else (118, 88, 112)))):
        pts, x = [(0, 420), (0, y + 60)], 0
        while x < 2600:
            x += r.uniform(110, 220)
            pts += [(x, y + r.uniform(-60, 0)), (x + r.uniform(80, 150), y + r.uniform(60, 110))]
        parts.append((KL.P([(min(2600, a), b) for a, b in pts] + [(2600, 420)]), kol, dict(edge=2, shade=0.2)))
    return KL.sklej(2600, 420, parts, seed)


@KL.klocek
def tytul(seed=507):
    """Tytuł filmu na dwóch wierszach (arkusz 1000 × 210)."""
    w, h = 1000, 210
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (246, 236, 212), dict(edge=3, shade=0.08)), (KL.R(24, 178, w - 24, 188), R.NITKA, dict(kind="gladki", edge=1))], seed)

    def rys(d):
        KL.napis(d, (w / 2, 60), "WHY STEVE JOBS AND BILL GATES", 52, R.TUSZ, waga=900)
        KL.napis(d, (w / 2, 128), "COULDN'T TALK", 78, (176, 40, 38), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, pora="noc", jasno=(1.0, 1.0), blisko=False, ruch=0.0):
    """Niebo, dalekie góry, domy na wzgórzach. Zwraca środki okien (lewe, prawe) i skalę arkuszy domów."""
    noc = pora == "noc"
    W.niebo(st, "noc" if noc else "zmierzch", seed=511, **({"ksiezyc": (1430, 130)} if noc else {}))
    if not blisko:
        st.put(KL.spr("góry w dali", gory(noc)), 640, 300, W.P_WIDOK - 0.05, w=2600, anchor=(0.5, 0.0), shadow=None)
    sk = 1.05 if blisko else 0.5
    ol, op = ((330, 330), (950, 330)) if blisko else (OKNO_L, OKNO_P)
    st.put(KL.spr("dolina tło", dolina(noc, seed=506)), 640, 474 if not blisko else 640, W.P_SC - 0.05, w=2600, anchor=(0.5, 0.0), shadow=None, tint=(0.8, 0.86, 1.0))
    for i, (dom, uc, vc, sw, (cx, cy), okna_, ciep) in enumerate((
            (dom_jobsa(), 510, 412, 720, ol, {"duze": (380, 300, 640, 524), "male": (90, 300, 210, 420), "drzwi": (110, 460, 220, 660)}, (244, 190, 110)),
            (dom_gatesa(), 250, 282, 760, op, {"duze": (120, 170, 380, 394), "male": (470, 170, 690, 250), "drzwi": (520, 320, 630, 560)}, (150, 206, 204)))):
        x0, y0 = cx - uc * sk, cy - vc * sk
        ok = {k + str(i): (x0 + a * sk, y0 + b * sk, x0 + c * sk, y0 + d * sk) for k, (a, b, c, d) in okna_.items()}
        drz = ok.pop("drzwi" + str(i))
        st.put(KL.spr("za drzwiami", KL.sklej(60, 60, [(KL.R(0, 0, 60, 60), (74, 50, 40) if i == 0 else (46, 62, 68), dict(kind="gladki"))], 5)), (drz[0] + drz[2]) / 2, drz[1] - 4,
               W.P_ZA_FASADA, h=drz[3] - drz[1] + 10, anchor=(0.5, 0.0), sx=1.2, shadow=None)
        j = {k: jasno[i] if k.startswith("duze") else (jasno[i] * 0.8 if noc else jasno[i]) for k in ok}
        W.wnetrza_okien(st, ok, j, cieplo=ciep, ciemno=(40, 40, 56), seed=515 + i)
        scena.okna[i] = (ok, j)
        if i == 0:
            st.put(KL.spr("komin", KL.sciana(70, 150, (150, 88, 66), wzor="cegla", seed=517)), x0 + 560 * sk, y0 + 10 * sk, W.P_SC - 0.003, h=150 * sk, anchor=(0.5, 0.0), shadow=None)
        st.put(KL.spr("dom " + "JG"[i], dom, rim=2), x0, y0, W.P_SC, w=sw * sk, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
        st.put(KL.spr("fundament", KL.sciana(sw, 340, (112, 100, 88) if i == 0 else (78, 88, 92), wzor="kamien", seed=519 + i)), x0, y0 + dom.size[1] * sk - 8, W.P_SC - 0.001,
               w=sw * sk, anchor=(0.0, 0.0), shadow=None)
        W.ramy_okien(st, ok, j, rama=(246, 232, 204) if i == 0 else (184, 212, 212), szpr=(1, 1), bez_szprosu=("duze" + str(i),), tint=(1.0, 0.72, 0.4) if i == 0 else (0.5, 1.0, 0.95),
                     poswiata=0.34 if noc else 0.16)
    st.put(KL.spr("dolina", dolina(noc)), 640, 440 if not blisko else 420, W.P_SC + 0.02, w=2600, anchor=(0.5, 0.0), shadow=None)
    for i, (x, y, h, sd) in enumerate(((90, 610, 210, 521), (1210, 604, 250, 523), (1130, 640, 170, 525), (450, 650, 130, 527))):
        if not blisko or i in (0, 1):
            st.put(KL.spr(f"świerk {sd}", KL.drzewo(int(h * 1.4), "iglaste", seed=sd)), x if not blisko else (20, 1262)[i % 2], y + (40 if blisko else 0), W.P_SC + 0.024 + 0.002 * i, h=h,
                   anchor=(0.5, 1.0), shadow=None, tint=(0.62, 0.7, 0.86) if noc else (0.95, 0.8, 0.72))
    for x, flp, sd in ((60, 1, 529), (1240, -1, 531)):
        W.pierwszy_plan(st, "krzaki", x, w=520, h=110, kolor=(26, 34, 38) if noc else (50, 48, 42), seed=sd)
    return ol, op, sk


scena.okna = {}


def osoba(st, t, strona, okno, sk, gdzie="ucho", h=None, mina="neutral", **kw):
    """Jobs (0) albo Gates (1) w dużym oknie, z kubkiem; zwraca (punkt nitki, plan, szkielet)."""
    h = h or 470 * sk
    key = ("jobs83", "gates81")[strona]
    x, y = okno[0] + (-14 if strona == 0 else 14) * sk, okno[1] + 0.892 * h - 26 * sk
    reka = "tyl" if gdzie == "ucho" else "przod"
    kw[reka] = R.cel_kubka(gdzie)
    kw.setdefault("przod", 14)
    kw.setdefault("tyl", 10)
    szk = K.lalka(st, t, key, key, x, h=h, y=y, rzad="korytarz", flip=(1, -1)[strona], mina=mina, **kw)
    pkt = R.kubek_w_dloni(st, t, f"kubek {key}", szk, gdzie, reka, h=30 * h / 312 * 1.25)
    return (pkt[0] if pkt else okno), szk


def brzegi(ol, op, sk):
    """Punkty, w których nitka przechodzi przez ramy obu okien."""
    return (ol[0] + 126 * sk, ol[1] + 6 * sk), (op[0] - 126 * sk, op[1] + 6 * sk)


def s_kurtyna(st, w, t, T):
    """TYT: za rozsuwającą się kurtyną dwa domy nocą; tytuł zjeżdża na nitkach; na „proving” nitka napina się i drga."""
    t_p = sl("kurtyna", "proving")
    A.kadr(st, t, T, "PO", na=(640, 372), ruch_="dojazd", pf=0.72, seed=2)
    ol, op, sk = scena(st, w, t)
    for i, o in enumerate((ol, op)):
        osoba(st, t, i, o, sk, "usta" if (i == 0) == (t < t_p) else "ucho")
    a, b = brzegi(ol, op, sk)
    n = A.gladko(A.okno(t, t_p, t_p + 0.18))
    R.nitka(st, a, b, P_NIT, zwis=74 * (1 - n) + 5 * math.sin(t * 2) * (1 - n), drg=9 * n * math.exp(-1.2 * max(0, t - t_p)) + 1.5, t=t, gr=4)
    k = SW.pr(t, 0.6, 1.15)
    SW.zawies(st, KL.spr("tytuł", tytul()), 640, 76, W.P_TEKST, k, t, 97, "tytuł", drop=420, sway=0.8, h=172, shadow=(5, 8, 8, 0.45), blur=0)
    W.swiatlo(st, w, t, dim=0.96, extra=(0.96, 0.98, 1.05))


def s_hak_nigdy(st, w, t, T):
    """PO: nitka zwisa luźno; na „never” okna gasną; na „truth” nitka się napina i okna zapalają się, w każdym sylwetka z
    kubkiem; na „calling” po nitce biegnie drganie tam i z powrotem."""
    t_n, t_t, t_c = sl("hak_nigdy", "never"), sl("hak_nigdy", "truth"), sl("hak_nigdy", "calling")
    A.kadr(st, t, T, "PO", na=(610, 370), do=(672, 366), ruch_="panorama", pf=0.72, seed=4, wstrzas=[(t_t, 2.0)], wejscie=(-110, 0, 1.0))
    j = 1.0 - A.okno(t, t_n, t_n + 0.08) + A.okno(t, t_t, t_t + 0.12)
    ol, op, sk = scena(st, w, t, jasno=(j, 1.0 - A.okno(t, t_n + 0.35, t_n + 0.43) + A.okno(t, t_t + 0.1, t_t + 0.22)))
    if t >= t_t:
        osoba(st, t, 0, ol, sk, "usta", mowi=(t_c, t_c + 0.8))
        osoba(st, t, 1, op, sk, "ucho", mina=[(0, "neutral"), (t_c + 0.8, "zdziwienie")])
    a, b = brzegi(ol, op, sk)
    n = A.ruch(A.okno(t, t_t, t_t + 0.3), 0.0, 0.1)
    f = None
    if t >= t_c:
        q = (t - t_c) / 0.85
        f = q if q < 1 else 2 - q
        f = f if q < 2 else None
    R.nitka(st, a, b, P_NIT, zwis=150 * (1 - n) + 12 * math.sin(t * 2.2) * (1 - n), drg=(15 if f is not None else 3 * n), fala=f, t=t, gr=4)
    if t >= t_c:
        R_ = A.puls(t, t_c + 0.85, 0.05, 0.1, 0.3)
        st.put(W.J.glow(), *b, P_NIT + 0.002, w=150, anchor=(0.5, 0.5), mode="add", alpha=0.5 * R_, shadow=None, tint=(1.0, 0.6, 0.5))
    W.swiatlo(st, w, t, dim=0.94, extra=(0.94, 0.97, 1.06))


def s_hak_pytanie(st, w, t, T):
    """PP: duże okna; obaj z kubkami przy uchu, na „hard” biorą oddech i otwierają usta, na „talk” milkną i patrzą w kubki, nitka opada."""
    t_h, t_t = sl("hak_pytanie", "hard"), sl("hak_pytanie", "talk")
    A.kadr(st, t, T, "PP", na=(640, 352), ruch_="odjazd", pf=0.72, seed=6, wejscie=(100, 0, 1.0))
    ol, op, sk = scena(st, w, t, blisko=True)
    faza = 0 if t < t_h else (1 if t < t_t else 2)
    pkt = []
    for i, o in enumerate((ol, op)):
        if faza == 0:
            p_, _ = osoba(st, t, i, o, sk, "ucho", kiwa=4 * math.sin(t * 5 + i))
        elif faza == 1:
            p_, _ = osoba(st, t, i, o, sk, "usta", mina="zdziwienie", lean=(-2.5 if i == 0 else 2.5) * A.puls(t, t_h, 0.3, 0.2, 0.3))
        else:
            q = A.gladko(A.okno(t, t_t, t_t + 0.4))
            p_, _ = osoba(st, t, i, o, sk, "przed", kiwa=12 * q)
        pkt.append(p_)
    a, b = brzegi(ol, op, sk)
    q = A.gladko(A.okno(t, t_t, T))
    R.nitka(st, a, b, P_NIT, zwis=6 + 190 * q, drg=2.5 * (faza < 2), t=t, gr=5)
    W.swiatlo(st, w, t, dim=0.96, extra=(0.98, 0.98, 1.03))


def s_sad_pytanie(st, w, t, T):
    """PO, zmierzch: nitka drga od krzyku; na „stole” telewizor na spadochronie; na „fighting” okna błyskają jak ostrzał; na
    „twenty” nad nitką przelatują kartki kalendarza."""
    t_s, t_f, t_20 = sl("sad_pytanie", "stole"), sl("sad_pytanie", "fighting"), sl("sad_pytanie", "twenty")
    A.kadr(st, t, T, "PO", na=(670, 372), do=(606, 366), ruch_="panorama", pf=0.72, seed=8, wejscie=(-90, 0, 1.0))
    blysk = [1.0, 1.0]
    if t_f <= t < t_20 + 1.2:
        i = int((t - t_f) / 0.17)
        blysk = [1.0 if i % 2 == 0 else 0.25, 1.0 if i % 2 == 1 else 0.25]
    ol, op, sk = scena(st, w, t, pora="zmierzch", jasno=blysk)
    for i, o in enumerate((ol, op)):
        osoba(st, t, i, o, sk, "usta", mina="zlosc", mowi=(0.0, T), lean=(2 if i == 0 else -2) * abs(math.sin(t * 7 + i)))
    a, b = brzegi(ol, op, sk)
    R.nitka(st, a, b, P_NIT, zwis=4, drg=11 + 5 * math.sin(t * 9), t=t, gr=4)
    # telewizor na spadochronie
    if t >= t_s - 0.1:
        dt = t - t_s + 0.1
        x, y = 640 + 60 * math.sin(dt * 1.5), 60 + 118 * dt
        rot = 9 * math.cos(dt * 1.5)
        for dx in (-62, -20, 20, 62):
            st.line([(x + dx, y - 78), (x + dx * 0.35, y + 6)], P_NIT + 0.004, width=1.6, color=(60, 50, 50), alpha=0.9)
        st.put(KL.spr("spadochron", spadochron()), x, y - 62, P_NIT + 0.005, w=170, anchor=(0.5, 1.0), rot=rot * 0.6, shadow=(3, 5, 5, 0.3))
        W.rzecz(st, t, "telewizor", R.telewizor(), x, y, 92, P_NIT + 0.006, anchor=(0.5, 0.0), rot=rot)
    # kartki kalendarza
    for i in range(20):
        dt = t - t_20 - 0.075 * i
        if 0 <= dt <= 1.5:
            x = 200 + 640 * dt + 14 * math.sin(dt * 9 + i)
            y = 330 - 160 * math.sin(math.pi * dt / 1.5) - 40 * (i % 4) + 26 * math.sin(dt * 7 + i * 2)
            st.put(KL.spr("kartka roku " + str(1989 + i % 6), R.kartka(70, 78, txt=str(1989 + i), kolor=(250, 242, 222), seed=540 + i)), x, y, W.P_LALKI + 0.001 * i, h=54, anchor=(0.5, 0.5),
                   rot=34 * math.sin(dt * 6 + i), shadow=(2, 4, 4, 0.3))
    W.swiatlo(st, w, t, dim=1.0, extra=(1.04, 0.97, 0.96))


@KL.klocek
def spadochron(w=230, h=100, seed=533):
    parts = []
    for i in range(5):
        x0, x1 = w * i / 5, w * (i + 1) / 5
        hh = lambda x: h - math.sin(math.pi * x / w) * (h - 8)  # noqa: E731
        parts.append((KL.P([(x0, h), (x0, hh(x0)), ((x0 + x1) / 2, hh((x0 + x1) / 2)), (x1, hh(x1)), (x1, h), ((x0 + x1) / 2, h - 10)]), (R.NITKA, R.KREM)[i % 2], dict(edge=1, shade=0.15)))
    return KL.sklej(w, h, parts, seed)
