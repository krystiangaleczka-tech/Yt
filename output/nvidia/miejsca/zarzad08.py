"""Miejsce: sala zarządu NVIDII, Santa Clara, jesień 2008 (PLAN_MIEJSC: zarzad08).

Paleta: ciemne drewno, zgaszona zieleń, szarość deszczu. Panele z ciemnego drewna, zielony dywan, z lewej wysokie
okno na miasto w deszczu, na ścianie zegar 30 DAYS (motyw: firma zawsze 30 dni od bankructwa), z prawej biała
tablica z napisem CUDA. Długi stół z zielonymi fotelami, na jego końcu chip na podstawce (rekwizyt-bohater).
Jensen u szczytu stołu; trzech analityków z Wall Street wchodzi z lewej kulisy z tabliczkami KILL CUDA!
Ujęcia: wallstreet_bunt (PP: KILL CUDA!), samotny_cuda (Z, scena poważna: Jensen podkreśla CUDA).
"""
import math

import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "zarzad08"
DREWNO, ZIELEN, MOSIADZ = (78, 54, 38), (70, 94, 74), (196, 160, 92)
CZERWIEN, ZIELONY_MARKER = (214, 50, 44), (40, 150, 70)
OKNO = (70, 130, 360, 430)
ZEGAR = (790, 236)  # środek górnej krawędzi zegara 30 DAYS
ZEGAR_D = 132
TABLICA = (940, 300, 1210, 520)
CUDA = (0.36, 0.62)  # środek napisu CUDA na tablicy (ułamki)
CUDA_ROZM = 34
STOL_X, STOL_H = 540, 150  # długi stół przy ścianie (lalki stoją przed nim), blat y 558
FU_CHIP = 0.97
X_JEN = 905  # Jensen u szczytu stołu
X_AN = {"analityk1": 600, "analityk2": 420, "analityk3": 240}  # analitycy po wejściu z lewej kulisy
X_JEN_TAB = 950  # Jensen przy tablicy (samotny_cuda)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, DREWNO, wzor="panele", wzor_kolor=KL.sh(DREWNO, 0.86), gzyms=(-6, KL.sh(DREWNO, 0.6)),
                     boazeria=(470, KL.sh(DREWNO, 0.72), "listwy"), cokol=(566, (40, 30, 24)), otwory=[("okno", OKNO)], x0=W.SC_X0, y0=W.SC_Y0, seed=1901)


@KL.klocek
def chip_na_podstawce(seed=1903):
    """Chip GPU na podstawce z ciemnego drewna (arkusz 90 × 100): zielone podłoże, srebrna pokrywa, limonkowy rdzeń CUDA."""
    w, h = 90, 100
    parts = [(KL.R(10, 82, 80, 100), (54, 38, 28), dict(edge=2, shade=0.2)), (KL.R(40, 66, 50, 84), MOSIADZ, dict(edge=1)),
             (KL.R(8, 4, 82, 70), (40, 104, 64), dict(edge=2)), (KL.R(20, 14, 70, 60), (196, 200, 206), dict(edge=2, shade=0.2)),
             (KL.R(36, 28, 54, 46), (150, 208, 58), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (45, 92), "GT200", 9, (236, 220, 180), waga=800))


@KL.klocek
def tabliczka_kill(tyl=False, seed=1905):
    """Tabliczka protestu KILL CUDA! na kiju (arkusz 170 × 180): czerwona plansza 170 × 76, kij do dołu.
    tyl — odwrotna strona planszy (bez napisu): tak ją widać, kiedy analityk niesie ją planszą w dół. Niesiona napisem
    w dół pokazywała „KILL CUDA!” do góry nogami (ocena próbki 17.12, cz. 2 1:32–1:33)."""
    w, h = 170, 180
    parts = [(KL.R(78, 60, 92, h), (150, 116, 80), dict(edge=1)), (KL.R(0, 0, w, 76), KL.sh(CZERWIEN, 0.78) if tyl else CZERWIEN, dict(edge=2, shade=0.15))]
    im = KL.sklej(w, h, parts, seed)
    if tyl:
        return im
    return KL.warstwa(im, lambda d: KL.napis(d, (w / 2, 38), "KILL CUDA!", 23, (252, 244, 232), waga=900))


@KL.klocek
def marker_zielony(seed=1907):
    """Zielony marker (arkusz 22 × 96), końcówka na dole."""
    return KL.sklej(22, 96, [(KL.R(2, 0, 20, 34), ZIELONY_MARKER, dict(edge=1)), (KL.R(2, 34, 20, 80), (236, 236, 230), dict(edge=1)),
                             (KL.P([(5, 80), (17, 80), (13, 96), (9, 96)]), ZIELONY_MARKER)], seed)


def deszcz(st, t, prost, n=44, seed=5, ulewa=1.0):
    """Deszcz za szybą: ukośne kreski między widokiem a ramą, spadają szybko."""
    x0, y0, x1, y1 = prost
    for k in range(int(n * ulewa)):
        f = (k * 0.618 + seed * 0.1) % 1.0
        sp = 1.6 + 0.5 * (k % 3)
        q = ((k * 0.377) + t * sp) % 1.0
        px = x0 - 20 + (x1 - x0 + 40) * f - 30 * q
        py = y0 - 30 + (y1 - y0 + 60) * q
        st.line([(px, py), (px - 5, py + 22)], W.P_WIDOK + 0.02, width=1.6, color=(206, 216, 230), alpha=0.55)


def punkt_cuda(du=0.0, dv=0.0):
    """Punkt na tablicy względem środka napisu CUDA (px kadru)."""
    x0, y0, x1, y1 = TABLICA
    return x0 + (x1 - x0) * CUDA[0] + du, y0 + (y1 - y0) * CUDA[1] + dv


PODKR = ((-46, 30, 42, 30), (-30, 39, 38, 38))  # dwa podkreślenia CUDA: (du0, dv0, du1, dv1) względem środka napisu


def scena(st, w, t, podkr=(0.0, 0.0), blysk=0.0, chip=True):
    """Sala: panele, okno z deszczem, zegar 30 DAYS ze wskazówkami, tablica CUDA (podkr — postęp dwóch podkreśleń),
    długi stół z fotelami i chipem. blysk — błyskawica za oknem (0..1)."""
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", ZIELEN, KL.sh(ZIELEN, 0.85), seed=1909))
    W.okno(st, OKNO, KL.okno(OKNO[2] - OKNO[0], OKNO[3] - OKNO[1], KL.sh(DREWNO, 1.2), szpr=(2, 2)),
           KL.widok(460, 460, "miasto", "deszcz", seed=1911, akcent=(230, 210, 150)))
    deszcz(st, t, OKNO)
    if blysk > 0:
        cx, cy = (OKNO[0] + OKNO[2]) / 2, (OKNO[1] + OKNO[3]) / 2
        st.put(W.J.glow(), cx, cy, W.P_WIDOK + 0.03, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.85 * blysk, shadow=None,
               tint=(0.86, 0.9, 1.0))
        st.put(W.J.glow(), 860, 360, W.P_DEKO + 0.01, w=1700, anchor=(0.5, 0.5), mode="add", alpha=0.3 * blysk, shadow=None,
               tint=(0.8, 0.86, 1.0))  # światło błyskawicy pada przez okno na ściany
    zx, zy = ZEGAR
    W.deko(st, "zegar 30 DAYS", W.zegar30(), zx, zy, h=ZEGAR_D * 1.42)
    W.zegar30_wskazowki(st, t, zx, zy + ZEGAR_D * 0.5, ZEGAR_D * 0.98, W.P_DEKO)
    x0, y0, x1, y1 = TABLICA
    notatki = (("STOCK −80%", 0.5, 0.15, 18, (190, 44, 40)), ("Q3: CUT COSTS", 0.5, 0.3, 15, (60, 64, 80)))
    W.deko(st, "tablica CUDA", KL.tablica(x1 - x0, y1 - y0, "biala", rama_kol=(150, 120, 90), notatki=notatki, seed=1913), (x0 + x1) / 2,
           y0, w=x1 - x0)
    cx, cy = punkt_cuda()
    W.deko(st, "napis CUDA", napis_cuda(), cx, cy, h=CUDA_ROZM + 6, p=W.P_DEKO + 0.002, anchor=(0.5, 0.5), cien=None)
    for i, q in enumerate(podkr):
        if q > 0:
            du0, dv0, du1, dv1 = PODKR[i]
            a, b = punkt_cuda(du0, dv0), punkt_cuda(du0 + (du1 - du0) * q, dv0 + (dv1 - dv0) * q)
            st.line([a, b], W.P_DEKO + 0.003, width=5, color=ZIELONY_MARKER)
    W.deko(st, "obraz", KL.plakat(110, 140, KL.sh(ZIELEN, 0.8), "", motyw="gora", akcent=MOSIADZ, seed=1915), 560, 210, h=130)
    for x in (380, 760):
        W.lampa(st, t, x, KL.lampa("klosz", (190, 160, 100)), h=60, y=-14, seed=1917 + x, swiatlo_=(1.0, 0.86, 0.6), alpha=0.2,
                w_swiatla=520)
    for i, x in enumerate((330, 470, 610, 750)):
        W.mebel(st, t, f"fotel {i}", f"z08_fotel_{i}", KL.fotel(180, 320, kolor=KL.sh(ZIELEN, 1.1), nogi=(44, 32, 26), seed=1919 + i), x,
                230, rzad="przy_scianie", glebia=-3.0)
    W.mebel(st, t, "długi stół", "z08_stol", KL.stol(760, 180, blat=KL.sh(DREWNO, 1.05), nogi=KL.sh(DREWNO, 0.8), styl="proste", seed=1925),
            STOL_X, STOL_H, rzad="przy_scianie")
    geo = W.na_meblu(st, t, "chip na podstawce", chip_na_podstawce(), "długi stół", FU_CHIP, 64) if chip else None
    W.rampa(st)
    return geo


@KL.klocek
def napis_cuda(seed=1927):
    """Napis CUDA markerem na tablicy (arkusz 140 × 46)."""
    from PIL import Image, ImageDraw
    im = Image.new("RGBA", (140, 46), (0, 0, 0, 0))
    KL.napis(ImageDraw.Draw(im), (70, 23), "CUDA", 40, (34, 110, 58), waga=900)
    return im


def chip_cel(st, t):
    """Punkt nad chipem na stole (dłoń Jensena kładzie się na nim)."""
    x, y = K.uk(st, t).powierzchnia("długi stół", "blat", FU_CHIP)
    return x, y - 40


def s_wallstreet_bunt(st, w, t, T):
    """PP: Jensen u szczytu stołu, z lewej kulisy wchodzi trzech analityków (dwaj niosą tabliczki napisem w dół);
    na „money pit” pierwszy wskazuje Jensena (MONEY PIT!); na „wanted it gone” tabliczki KILL CUDA! idą w górę,
    kamera szarpie; Jensen kładzie dłoń na chipie."""
    t_mp, t_wa, t_go = sl("wallstreet_bunt", "money"), sl("wallstreet_bunt", "wanted"), sl("wallstreet_bunt", "gone")
    A.kadr(st, t, T, "PP", na=(620, 400), ruch_="dojazd", seed=108, wstrzas=[(t_wa + 0.15, 9)])
    scena(st, w, t)
    cx, cy = chip_cel(st, t)
    # Jensen: patrzy na wchodzących; po „wanted” kładzie dłoń na chipie
    pj = A.siega((cx, cy + 6), t, t_wa + 0.3, t_wa + 0.8, kat0=8, luk=10)
    jen_szk = K.lalka(st, t, "jensen", "jensen", X_JEN, flip=-1, przod=pj, tyl=8,
                      mina=[(0.0, "neutral"), (t_mp + 0.2, "zlosc")], kiwa=-3 * A.okno(t, t_wa + 0.3, t_wa + 0.8))
    # analitycy wchodzą kolejno z lewej kulisy
    wej = {"analityk1": (0.0, 1.3), "analityk2": (0.25, 1.45), "analityk3": (0.5, 1.6)}
    for nm, x in X_AN.items():
        t0, t1 = wej[nm]
        ch = A.chod(t, (t0, -90), (t1, x))
        if nm == "analityk1":
            # palec opada, zanim kamera najedzie na Jensena: w najeździe analityk jest za kadrem, a jego wyciągnięta
            # ręka wchodziła z lewej krawędzi bez właściciela (przegląd 18.12.2026, Wytyczne 1.41); machnięcie „precz”
            # na „gone” wypadało w tym samym najeździe, więc odpada
            pa = A.wskazuje(t, t_mp - 0.15, t_wa + 0.1, kat=96)
            K.lalka(st, t, nm, nm, flip=1, przod=pa, tyl=8, mowi=[(t_mp - 0.1, t_mp + 0.6)],
                    mina=[(0.0, "neutral"), (t_mp - 0.1, "zlosc")], **ch)
            continue
        # tabliczka: niesiona planszą w dół (widać jej tył), na „wanted” obraca się i idzie w górę przed siebie —
        # napis wychodzi na przód dopiero w drugiej połowie obrotu, więc nigdy nie stoi do góry nogami
        k = A.gladko(A.okno(t, t_wa - 0.05, t_wa + 0.3))
        pomp = 8 * A.puls(t, t_go - 0.1, 0.12, 0.15, 0.25)
        kat = 14 + (100 - 14) * k + pomp
        szk = K.lalka(st, t, nm, nm, flip=1, przod=kat, tyl=8, mowi=[(t_wa, t_go + 0.3)] if nm == "analityk2" else None,
                      mina=[(0.0, "neutral"), (t_wa, "zlosc")], **ch)
        if szk is not None:
            W.w_dloni(st, t, f"tabliczka {nm}", tabliczka_kill(tyl=k < 0.5), szk, (0.5, 0.9), 128, rot=180 * (1 - k))
    # nad wyciągniętą ręką analityka, nad tabliczką zegara: w (745, 352) zasłaniał „30 DAYS” (kontrola napisu 17.12);
    # bardziej w lewo (610, 300) albo niżej (700, 320) wychodzi ze strefy tekstu przy najeździe na Jensena
    W.okrzyk(st, t, "MONEY PIT!", 760, 310, t_mp, trwanie=1.0, styl="neutralny")
    # ocena 16.12.2026: „rada nadzorcza po dynamicznym krachu 2008 nagle staje w miejscu” — na „wanted it gone”
    # szybki najazd na twarz Jensena (złość), tabliczki KILL CUDA! zostają w kadrze za nim
    if jen_szk is not None:
        W.najazd(st, t, t_wa + 0.2, *W.twarz(jen_szk), m=2.45, dl=0.25)  # 2,7 → 2,45: tablica CUDA cała w kadrze (17.12)
    W.zawieszka_czas(st, t, "SANTA CLARA, 2008", t0=0.1, trwanie=1.6, x=520, y=92)
    W.swiatlo(st, w, t, dim=0.9, extra=(0.94, 0.98, 1.02))


def s_samotny_cuda(st, w, t, T):
    """PŚ → Z, scena poważna: analitycy odchodzą w lewo w mrok, kamera dojeżdża do Jensena; na „refused” Jensen kręci głową i odwraca się do tablicy;
    na „CUDA” staje przy niej i bierze marker; na „every single chip” dwa razy podkreśla CUDA; zegar 30 DAYS tyka,
    na „rage” za oknem błyska."""
    t_re, t_cu, t_ev, t_ch, t_ra = (sl("samotny_cuda", s) for s in ("refused", "CUDA", "every", "chip", "rage"))
    A.kadr(st, t, T, "PS", na=(640, 420), do=(940, 440), typ_do="Z", ruch_="przejazd", od=0.2, przez=0.8, seed=109)  # analitycy w mrok, potem Jensen (szybciej: ocena 16.12.2026)
    p1 = A.gladko(A.okno(t, t_ev, t_ev + 0.55))
    p2 = A.gladko(A.okno(t, t_ch - 0.1, t_ch + 0.4))
    blysk = A.puls(t, t_ra, 0.05, 0.08, 0.35) + 0.5 * A.puls(t, t_ra + 0.5, 0.04, 0.05, 0.25)
    scena(st, w, t, podkr=(p1, p2), blysk=blysk)
    # analitycy odchodzą w lewo w mrok, tabliczki KILL CUDA! wciąż w górze (marsz protestu)
    for i, (nm, x) in enumerate(X_AN.items()):
        znak = nm != "analityk1"
        szk = K.lalka(st, t, nm, nm, flip=A.zwrot(t, 0.15 + 0.1 * i, 1, -1), przod=100 if znak else 30 * (1 - A.okno(t, 0.0, 0.3)) + 8,
                      tyl=8, mina="zlosc" if t < 0.5 else "neutral", **A.chod(t, (0.3 + 0.1 * i, x), (2.3 + 0.1 * i, -150)))
        if szk is not None and znak:
            W.w_dloni(st, t, f"tabliczka {nm}", tabliczka_kill(), szk, (0.5, 0.9), 128)
    # Jensen: kręci głową na „refused”, obraca się i idzie do tablicy, bierze marker z półki, dwa razy podkreśla
    fl = A.zwrot(t, t_re + 0.3, -1, 1)
    ch = A.chod(t, (t_re + 0.4, X_JEN), (t_cu, X_JEN_TAB))
    # pochylenie 8 → 13: w najeździe na plan Jensena dłoń sięga o paralaksę dalej (kontrola układu 18.12.2026)
    ch["lean"] = ch.get("lean", 0.0) + 12 * A.gladko(A.okno(t, t_ev - 0.2, t_ev + 0.2)) * (1 - A.gladko(A.okno(t, t_ch + 0.45, t_ch + 0.9)))
    pol = (TABLICA[0] + 40, TABLICA[3] + 4)  # półka tablicy z markerem
    t_mk = t_cu + 0.25  # bierze marker
    if t < t_ev - 0.15:
        pj = A.siega(pol, t, t_cu - 0.1, t_mk, kat0=8, luk=8)
    else:
        def pj(s, t=t):
            if t < t_ch - 0.1:
                du0, dv0, du1, dv1 = PODKR[0]
                q = p1
                if t < t_ev:
                    q = 0.0
            else:
                du0, dv0, du1, dv1 = PODKR[1]
                q = p2
            if t_ev + 0.55 <= t < t_ch - 0.1:  # między kreskami dłoń wraca na początek drugiej
                k = A.gladko(A.okno(t, t_ev + 0.55, t_ch - 0.1))
                a = punkt_cuda(*PODKR[0][2:])
                b = punkt_cuda(*PODKR[1][:2])
                return a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k
            return punkt_cuda(du0 + (du1 - du0) * q, dv0 + (dv1 - dv0) * q)
        if t > t_ch + 0.4:  # opuszcza rękę z markerem zaraz po drugiej kresce (marker nie zasłania CUDA dłużej niż 1 s)
            pj = A.siega(pj, t, -2, -1.9, t_ch + 0.4, t_ch + 0.95, kat0=10, luk=0)
    kr = 6 * math.sin((t - t_re) * 14) * A.okno(t, t_re - 0.05, t_re + 0.3) * (1 - A.okno(t, t_re + 0.3, t_re + 0.5))
    # w najeździe na plan Jensena tablica (plan dekoracji) odjeżdża o paralaksę: dłoń z markerem przesunięta o tyle
    # samo, żeby końcówka szła po kresce (zmierzone w kadrze 2,0×: ok. 33 px w lewo, 8 px w dół)
    k_nj = (1.0 - (1.0 - A.okno(t, t_ev - 0.15, t_ev + 0.1)) ** 3) * (1.0 - A.gladko(A.okno(t, t_ch + 0.4, t_ch + 0.8)))  # po kreskach bez poprawki
    if k_nj > 0 and callable(pj):
        pj0 = pj

        def pj(s, pj0=pj0, k=k_nj):
            r = pj0(s)
            return (r[0] + 33 * k, r[1] - 8 * k) if isinstance(r, tuple) else r
    jen = K.lalka(st, t, "jensen", "jensen", flip=fl, przod=pj, tyl=8, mina=[(0.0, "neutral"), (t_re, "zlosc"), (t_cu, "neutral")],
                  kiwa=kr - 3 * A.okno(t, t_ch + 0.6, t_ch + 1.2), **ch)
    # na „every single chip” szybki najazd na podkreślane CUDA, na „rage” kamera wraca (błysk za oknem)
    # przegląd 18.12.2026: najazd na plan tablicy (2,6×) wypychał Jensena za lewą krawędź — kreska rysowała się sama,
    # a potem z krawędzi wchodziła ręka z markerem bez właściciela (Wytyczne 1.41); najazd na plan Jensena, kadr
    # między jego twarzą a napisem, tak że widać, kto podkreśla
    if jen is not None:
        W.najazd(st, t, t_ev - 0.15, punkt_cuda(-30, -20), jen["p"], m=2.0, dl=0.25, t1=t_ra - 0.25, dl1=0.35)
    if jen is not None and t >= t_mk:
        W.w_dloni(st, t, "zielony marker", marker_zielony(), jen, (0.5, 0.95), 52, rot=-20)
    elif t < t_mk:
        W.rzecz(st, t, "zielony marker", marker_zielony(), pol[0], pol[1], 52, W.P_DEKO + 0.004, anchor=(0.5, 1.0), rot=-90)
    W.swiatlo(st, w, t, dim=0.86 - 0.1 * A.okno(t, 0.0, t_cu) + 0.25 * blysk, extra=(0.92, 0.96, 1.04))
