"""Płaskowyż Aubrac: jeden dom ze szkła i kamienia na pustym wzgórzu, osiem pór roku i dnia.

Stałe: dom (RZ.dom_z_bliska), murek, płot, drzewo z huśtawką z opony, krowa. Zmieniają się niebo, trawa albo śnieg i punkt widzenia.
"""
import math

import rzeczy as RZ
import wspolne as W
from wspolne import A, K, KL, P, sl

PLENER = True
P_DOM = P.wzgorza - 0.02
K.RZEDY["za_szyba"] = P_DOM - 0.002
GLEBA = 612  # górna krawędź pierwszej łąki


def ziemia(st, t, niebo, dal, srodek, blisko, chmury=None, snieg=False, y=GLEBA, seed=0, amp=30, **kw):
    """Niebo i cztery pasy ziemi: dal, wzgórze domu, łąka, pierwszy plan (pod rampę)."""
    W.niebo_barwy(st, niebo[0], niebo[1], chmury, t=t, seed=181 + seed, **kw)
    W.pas(st, 392, P.gory_dal, KL.mix(dal, niebo[1], 0.45), amp=70, faza=0.6 + seed, okresy=1.7, trawa=False, seed=1401 + seed)
    W.pas(st, 438, P.gory, dal, amp=56, faza=2.2 + seed, okresy=1.1, trawa=False, seed=1402 + seed)
    W.pas(st, 520, P.droga, srodek, amp=46, faza=3.6 + seed * 0.4, okresy=0.8, trawa=not snieg, seed=1403 + seed)
    W.pas(st, y, P.drzewa, blisko, amp=amp, faza=1.2, okresy=1.2, trawa=not snieg, seed=1404 + seed)


def dom(st, t, x, y, w=900, h=300, bras=None, menu=None, wnetrze=(214, 168, 100), p=P_DOM, **kw):
    """Dom z bliska: za wyciętymi szybami wnętrze i Bras. bras — słownik {okno, h, …} lalki za szybą; menu — indeks szyby z kartą dań."""
    kw.setdefault("wyciete", (1, 3))
    x0, y0 = x - w / 2, y - h
    for i in kw["wyciete"]:
        a, b, c, d = RZ.okno_domu(i, w, h)
        st.put(KL.spr(f"izba {wnetrze}", KL.wnetrze_za_oknem(150, 170, wnetrze, seed=1411)), x0 + (a + c) / 2, y0 + b - 14, p - 0.004, w=c - a + 26, anchor=(0.5, 0.0), sy=(d - b + 30) / ((c - a + 26) * 170 / 150), shadow=None)
    szk = None
    if bras:
        b_ = dict(bras)
        i = b_.pop("okno", 3)
        a, b, c, d = RZ.okno_domu(i, w, h)
        hb = b_.pop("h", 190)
        dol = b_.pop("dol", 0.52)
        szk = K.lalka(st, t, b_.pop("nazwa", "Bras"), b_.pop("key", "bras"), x0 + (a + c) / 2 + b_.pop("dx", 0), h=hb, y=y0 + d + hb * dol, rzad="za_szyba", **b_)
    W.rz(st, t, "dom Brasa", RZ.dom_z_bliska(w, h, **kw), x, y, w=w, p=p, rodzaj="dekoracja")
    if menu is not None:
        a, b, c, d = RZ.okno_domu(menu, w, h)
        W.rz(st, t, "karta dań w oknie", RZ.karta_dan(110, 150), x0 + c - 24, y0 + b + 18, h=62, p=p + 0.002, anchor=(0.5, 0.0), napisy=False)
    return szk


def okno_srodek(i, x, y, w=900, h=300):
    a, b, c, d = RZ.okno_domu(i, w, h)
    return x - w / 2 + (a + c) / 2, y - h + (b + d) / 2, c - a, d - b


def hustawka(st, t, x, y, h=430, kolor=None, buja=11.0, d=96, rodzaj="lisciaste", snieg=False, p=P.drzewa + 0.004, faza=0.0, tempo=2.1):
    """Jedyne drzewo na płaskowyżu i huśtawka z opony na jego gałęzi."""
    W.rz(st, t, "drzewo", KL.drzewo(h, rodzaj, kolor, snieg=snieg, seed=1421), x, y, h=h, p=p, rodzaj="dekoracja")
    gx, gy = x + h * 0.33, y - h * 0.6
    W.nitka(st, t, "gałąź", [(x + 4, y - h * 0.5), (x + h * 0.16, y - h * 0.58), (gx + 20, gy)], p + 0.001, width=12, color=(104, 76, 56), alpha=1.0)
    a = math.radians(buja * math.sin(tempo * t + faza))
    L = h * 0.3
    ox, oy = gx + L * math.sin(a), gy + L * math.cos(a)
    W.nitka(st, t, "huśtawka z opony", [(gx, gy), (ox, oy)], p + 0.002, width=4, color=(206, 180, 132), alpha=1.0)
    W.opona(st, t, "huśtawka z opony", ox + d * 0.46 * math.sin(a), oy + d * 0.46 * math.cos(a), d, p=p + 0.003, felga="pusta", rot=-math.degrees(a))
    return ox, oy


def s_hak_wolny(st, w, t, T):
    to = sl("hak_wolny", "out")
    A.kadr(st, t, T, "PS", na=(600, 440), ruch_="dojazd", seed=4, wejscie=(-120, 0, 1.0))
    ziemia(st, t, ((196, 206, 200), (246, 232, 196)), (176, 190, 172), (163, 178, 150), (143, 160, 124), slonce=(0.62, 0.42, 46, (252, 240, 206)))
    dom(st, t, 900, 566, w=560, h=186, wyciete=(), jasne=(2, 4))
    W.mgla(st, t, 520, P.wzgorza - 0.01, h=190, v=16, alpha=0.85, seed=131)
    W.rz(st, t, "murek", RZ.murek(900, 74), 900, 640, w=900, p=P.wzgorza + 0.004, rodzaj="dekoracja")
    # opona-kwietnik w trawie
    W.rz(st, t, "kwiaty", RZ.kwiaty(), 330, 650, w=150, p=W.P_LALKI + 0.006, rot=1.2 * math.sin(t * 1.6))
    W.rz(st, t, "opona kwietnik", RZ.opona_lezy(200, 84), 330, 704, w=172, p=W.P_LALKI + 0.008)
    # Bras wychodzi z mgły; nitka zsuwa się z ramion, czapka się prostuje
    ch = A.chod(t, (-0.8, 420), (1.6, 660), (T, 690))
    sp = A.gladko(A.okno(t, to, to + 0.35))
    cz = A.ruch(A.okno(t, to + 0.1, to + 0.55), 0.12, 0.2)
    szk = K.lalka(st, t, "Bras", W.goly("bras"), ch["x"], h=330, hop=ch["hop"], lean=ch["lean"] - 3 * (1 - sp), przod=12 + 14 * math.sin(t * 7) * (ch["hop"] > 0), tyl=12 - 14 * math.sin(t * 7) * (ch["hop"] > 0), kiwa=8 * (1 - cz) - 5 * cz, mina=[(0.0, "neutral"), (to + 0.35, "radosc")])
    W.czapka(st, t, szk, "bras", rot=-27 * (1 - cz), dx=-7 * (1 - cz), dy=9 * A.puls(t, to + 0.2, 0.12, 0.05, 0.2))
    a, b = szk["bark_tyl"], szk["bark_przod"]
    if t < to:
        W.nitka(st, t, "ostatnia nitka", [(a[0] - 70, -160), a, ((a[0] + b[0]) / 2, a[1] + 16), b], W.P_LALKI, width=3, z=0.2)
    else:
        dt = t - to
        yy = min(690, a[1] + 40 * dt + 900 * dt * dt)
        xx = a[0] - 60 * min(dt, 0.6)
        W.nitka(st, t, "ostatnia nitka", [(xx - 34, yy - 40 * max(0, 1 - dt * 2)), (xx - 8, yy), (xx + 26, yy - 6), (xx + 54, yy + 2)], W.P_LALKI, width=3, z=0.2)
        W.nitka(st, t, "nitka w górę", [(a[0] - 70, -160), (a[0] - 50 + 20 * math.sin(dt * 20), a[1] - 60 - 700 * dt)], W.P_LALKI, width=2.6, z=0.2) if dt < 0.6 else None
    W.mgla(st, t, 612, W.P_LALKI - 0.012, h=170, v=-22, alpha=0.75, seed=133, x0=-240 - 60 * t)
    W.mgla(st, t, 660, W.P_LALKI + 0.012, h=130, v=26, alpha=0.62, seed=135, x0=-460)
    if t < 1.5:  # wychodzi z mleka: gęsta mgła przed nim rzednie
        W.mgla(st, t, 540, W.P_LALKI + 0.014, h=460, v=-40, alpha=0.95 * (1 - A.gladko(A.okno(t, 0.05, 1.5))), seed=136, x0=-120)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.03, extra=(1.02, 1.01, 0.96))


def s_list_bras(st, w, t, T):
    ts, tp = sl("list_bras", "Sébastien"), sl("list_bras", "plateau")
    A.kadr(st, t, T, "PO", na=(640, 380), ruch_="dojazd", seed=8, wejscie=(-60, 0, 1.0))
    ziemia(st, t, ((222, 148, 88), (248, 224, 166)), (176, 128, 76), (160, 116, 66), (142, 102, 58), chmury=(250, 226, 178), slonce=(0.36, 0.5, 58, (252, 232, 170)))
    szk = dom(st, t, 890, 640, w=880, h=294, wyciete=(1, 3), menu=1, bras=dict(okno=3, h=196, dol=0.5, flip=-1, przod=(lambda s: (s["bark_przod"][0] - 30, s["bark_przod"][1] + 18 + 5 * math.sin(t * 5))), tyl=20, mina=[(0.0, "neutral"), (tp + 0.4, "zdziwienie")]))
    ox, oy, ow, oh = okno_srodek(3, 890, 640, 880, 294)
    W.poswiata(st, 960, 520, 760, P_DOM + 0.004, 0.24, (1.0, 0.84, 0.5))
    hustawka(st, t, 170, 700, h=470, kolor=(150, 96, 48), buja=13)
    # krowa idzie do okna i czyta kartę dań: pysk wędruje po wierszach
    xk = A.tor(t, (-0.5, 330), (tp - 0.5, 566), (tp, 578))
    idz = 1.0 if t < tp - 0.4 else 0.0
    cz = A.okno(t, tp, tp + 0.3)
    krowa_g = (-10 + 6 * math.sin(t * 3.4)) * (1 - cz) + (-22 + 5 * math.sin((t - tp) * 5.2)) * cz
    W.krowa(st, t, "krowa", xk, 690, 200, p=W.P_LALKI, glowa=krowa_g, idzie=idz)
    W.podpis(st, t, "SÉBASTIEN BRAS", 960, 250, t0=ts - 0.25, trwanie=3.0)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(1.06, 0.99, 0.88))


def s_p_ktos(st, w, t, T):
    tc, tj = sl("p_ktos", "cook"), sl("p_ktos", "journey")
    A.kadr(st, t, T, "PO", na=(640, 384), ruch_="dojazd", seed=33, wejscie=(-70, 0, 1.0))
    ziemia(st, t, ((150, 164, 172), (196, 204, 200)), (132, 148, 146), (112, 130, 118), (95, 111, 99), seed=1)
    kb = A.gladko(A.okno(t, tc - 0.3, tc + 0.1))
    szk = dom(st, t, 960, 640, w=880, h=294, wyciete=(2,), jasne=(), wnetrze=(244, 200, 94), bras=dict(okno=2, h=196, dol=0.5 + 0.62 * (1 - kb), flip=-1, przod=(lambda s: (s["bark_przod"][0] - 12, s["bark_przod"][1] + 34 + 4 * math.sin(t * 6))), tyl=16, mina=[(0.0, "neutral"), (tj, "strach")]) if kb > 0.01 else None)
    ox, oy, ow, oh = okno_srodek(2, 960, 640, 880, 294)
    W.poswiata(st, ox, oy, 420 + 14 * math.sin(t * 5), P_DOM + 0.004, 0.45, (1.0, 0.8, 0.36))
    if szk and kb > 0.5:
        hx, hy = szk["przod"]["dlon"]
        W.rz(st, t, "rondel w oknie", RZ.rondel(230, 80), hx, hy, w=74, p=P_DOM - 0.001, anchor=(0.86, 0.3), rot=4 * math.sin(t * 6), z=0.2)
    W.mgla(st, t, 560, P.wzgorza + 0.006, h=170, v=14, alpha=0.7, seed=137)
    W.rz(st, t, "murek", RZ.murek(900, 74, (122, 126, 122)), 1010, 668, w=560, p=P.wzgorza + 0.01, rodzaj="dekoracja")
    # kolejka: trzy auta stoją, ostatnie dojeżdża; nad każdym buja się pusty żołądek
    xa = A.tor(t, (-0.6, -420), (1.5, -150))
    rzad = [(790, "hatchback", (196, 156, 84)), (520, "kombi", (102, 128, 122)), (250, "van", (150, 92, 74)), (-20 + xa + 150, "hatchback", (110, 122, 150))]
    for i, (x, typ, kol) in enumerate(sorted(rzad, key=lambda a: -a[0])):
        burcz = A.puls(t, tj + 0.24 * (3 - i), 0.08, 0.12, 0.3)
        W.auto(st, t, f"auto {i}", x, 684, 94, rodzaj="dzis", typ=typ, kolor=kol, p=W.P_LALKI, droga=x, seed=93 + i)
        zx, zy = x - 10, 520 - 38 * burcz + 6 * math.sin(t * 2.4 + i * 1.3)
        r = 8 * math.sin(t * 2.0 + i) + 16 * math.sin(t * 34) * burcz
        W.rz(st, t, f"żołądek {i}", RZ.zoladek(90), zx, zy, h=74, p=W.P_LALKI + 0.004, anchor=(0.5, 0.5), rot=r)
        W.nitka(st, t, f"żołądek {i}", [(zx - 4, zy - 34), (x - 10, -160)], W.P_LALKI + 0.003)
    W.mgla(st, t, 680, W.P_LALKI + 0.012, h=110, v=22, alpha=0.5, seed=139, x0=-200)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(0.98, 1.0, 1.02))


def s_czek_zima(st, w, t, T):
    ts, tl, ta = sl("czek_zima", "snow"), sl("czek_zima", "still"), sl("czek_zima", "answer")
    A.kadr(st, t, T, "PO", na=(640, 390), ruch_="odjazd", seed=42, wejscie=(-50, 0, 0.9))
    W.niebo_barwy(st, (108, 124, 156), (214, 208, 204), t=t, seed=184)
    W.pas(st, 372, P.gory_dal, (178, 190, 206), amp=70, faza=0.6, okresy=1.6, trawa=False, seed=1431)
    W.pas(st, 420, P.gory, (198, 208, 220), amp=60, faza=2.6, okresy=1.0, trawa=False, seed=1432)
    dom(st, t, 1010, 470, w=430, h=143, p=P.miasto, wyciete=(), jasne=(2, 3), snieg=True)
    # zbocze wznosi się w prawo: chodzi się po linii y = 676 − 0,2·(x − 200)
    zy = lambda x: 668 - 0.17 * (x - 200)  # noqa: E731
    st.put(KL.spr("zbocze śnieżne", zbocze_snieg()), 640, 676, P.drzewa, w=2200, anchor=(0.5, 0.42), shadow=(0, -3, 6, 0.25))
    W.rz(st, t, "płot", RZ.plot(700, 90, snieg=True), 1060, zy(1060) + 6, w=560, p=P.drzewa + 0.002, rot=-9.6, rodzaj="dekoracja")
    # sanki z opony przed domem, na sznurku
    W.nitka(st, t, "sanki z opony", [(1000, zy(1000) - 18), (956, zy(956) - 4), (930, zy(930) + 2)], W.P_LALKI - 0.002, width=3, color=(190, 90, 70), alpha=1.0)
    W.rz(st, t, "sanki z opony", RZ.opona_lezy(200, 80, siedzisko=(182, 76, 58)), 1050, zy(1050) + 12, w=150, p=W.P_LALKI - 0.002, rot=-9.6)
    xs = 760
    zasp = A.gladko(A.okno(t, ts, tl - 0.3))
    klap = A.puls(t, tl - 0.35, 0.2, 0.7, 0.25)
    W.rz(st, t, "skrzynka", RZ.skrzynka(110, 240, otwarta=round(klap * 6) / 6), xs, zy(xs) + 14, h=196, p=W.P_LALKI - 0.004)
    W.rz(st, t, "śnieg na skrzynce", RZ.zaspa(500, 90), xs, zy(xs) - 172, w=96, h=None, p=W.P_LALKI - 0.003, sx=1.0) if zasp > 0.15 else None
    W.rz(st, t, "zaspa", RZ.zaspa(500, 190, zanik=True, seed=147), xs + 26, zy(xs) + 92, w=330, h=None, p=W.P_LALKI - 0.001, rot=-8, sy=0.15 + 0.85 * zasp, shadow=None)
    # listonosz: brnie, zagląda do pustej skrzynki, siada na torbie i zjeżdża
    if t < ta - 0.15:
        x = A.tor(t, (-0.6, 330), (tl - 0.55, 640), (tl - 0.3, 656))
        idz = t < tl - 0.5
        K.lalka(st, t, "listonosz", "listonosz", x, h=300, y=zy(x) + 8, hop=8 if idz else 0, lean=8 if idz else 5 * klap, przod=(lambda s: (xs - 34, zy(xs) - 142)) if t > tl - 0.45 else 46 + 18 * math.sin(t * 7), tyl=20 - 18 * math.sin(t * 7) * idz, kiwa=10 * klap, mina=[(0.0, "neutral"), (tl - 0.2, "zdziwienie"), (tl + 0.45, "placz")])
        W.rz(st, t, "torba listonosza", torba(), x - 30, zy(x) - 76, w=84, p=W.P_LALKI + 0.002, rot=6 * math.sin(t * 7) * idz)
    else:
        dt = max(0.0, t - ta - 0.1)
        x = 652 - 60 * A.okno(t, ta - 0.15, ta + 0.1) - 260 * dt - 520 * dt * dt
        y = zy(x) + 6 if x > 60 else zy(60) + 6
        K.lalka(st, t, "listonosz", "listonosz", x, h=300, y=W.y_siedzi("listonosz", 300, y - 34), siedzi=True, flip=-1, lean=10 + 6 * math.sin(t * 14), przod=112 + 12 * math.sin(t * 13), tyl=96 - 10 * math.sin(t * 12), mina="strach" if dt < 0.35 else "radosc")
        W.rz(st, t, "nogi listonosza", nogi_siedzace(), x - 44, y - 18, w=112, p=W.P_LALKI + 0.001, rot=-9.6, anchor=(0.5, 0.5))
        W.rz(st, t, "torba listonosza", torba(), x + 6, y + 4, w=124, p=W.P_LALKI + 0.002, rot=-9.6 + 2 * math.sin(t * 30))
        for i in range(8):
            f = (dt * 3 + i * 0.125) % 1.0
            if dt > 0.05:
                st.put(W.Z0.prop("kulka"), x + 70 + 90 * f, y - 10 - 46 * f + 14 * math.sin(i * 2), W.P_LALKI + 0.003, h=20 * (1 - 0.5 * f), anchor=(0.5, 0.5), alpha=0.9 * (1 - f), shadow=None)
    W.platki(st, t, n=int(26 + 100 * A.gladko(A.okno(t, ts - 0.2, ts + 0.9))), seed=11, v=(110, 210), wiatr=-60)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.02, extra=(0.97, 0.99, 1.05))


@KL.klocek
def zbocze_snieg(w=2200, h=560, seed=1435):
    pts = [(w * i / 30, 300 - 0.17 * (w * i / 30 - w / 2) - 0 + 7 * math.sin(i * 1.3)) for i in range(31)]
    return KL.sklej(w, h, [(KL.P(pts + [(w, h), (0, h)]), (232, 238, 244), dict(edge=3, kind="gladki", contrast=0.8)), (KL.P([(0, 470), (w * 0.3, 430), (w * 0.62, 400), (w, 330), (w, h), (0, h)]), (218, 227, 237), dict(edge=2, kind="gladki", cien=0.2))], seed)


@KL.klocek
def torba(seed=1437):
    return KL.sklej(130, 80, [(KL.P([(8, 16), (122, 12), (126, 74), (4, 76)]), (150, 104, 66), dict(edge=2, shade=0.14)), (KL.P([(6, 12), (124, 8), (116, 44), (66, 52), (14, 46)]), (172, 122, 78), dict(edge=2)), (KL.R(58, 40, 74, 58), (214, 176, 96), dict(edge=1))], seed)


@KL.klocek
def nogi_siedzace(kolor=(58, 66, 88), seed=1439):
    """Nogi wyciągnięte przed siebie (jazda na torbie), stopy w lewo."""
    return KL.sklej(130, 54, [(KL.P([(126, 8), (126, 44), (26, 46), (24, 26)]), kolor, dict(edge=2)), (KL.P([(30, 20), (30, 50), (4, 50), (2, 40), (14, 14)]), (54, 44, 40), dict(edge=1))], seed)


def s_wol_nikt(st, w, t, T):
    te, ts = sl("wol_nikt", "ever"), sl("wol_nikt", "stayed")
    A.kadr(st, t, T, "PP", na=(560, 420), do=(690, 420), ruch_="panorama", seed=44, wejscie=(-70, 0, 1.0))
    ziemia(st, t, ((206, 216, 224), (240, 240, 238)), (222, 228, 233), (232, 236, 240), (241, 243, 244), snieg=True, seed=2, y=560, amp=16)
    W.rz(st, t, "płot", RZ.plot(700, 90, (176, 132, 88), snieg=True), 980, 622, w=760, p=P.drzewa + 0.004, rodzaj="dekoracja")
    W.rz(st, t, "sanki oparte o płot", RZ.opona(240, "pusta"), 760, 640, h=112, p=P.drzewa + 0.006, rot=-8)
    W.rz(st, t, "śnieg na sankach", RZ.zaspa(500, 90), 760, 648, w=140, p=P.drzewa + 0.0065)
    kk = A.puls(t, ts, 0.14, 0.05, 0.16) + A.puls(t, ts + 0.42, 0.14, 0.05, 0.16)
    kb = A.puls(t, ts + 0.75, 0.14, 0.05, 0.16) + A.puls(t, ts + 1.1, 0.14, 0.05, 0.16)
    W.krowa(st, t, "krowa", 1010, 634, 196, p=P.drzewa, sx=-1.0, glowa=-8 + 26 * kk)
    ch = A.chod(t, (-0.6, 300), (te - 0.05, 620), (te + 1.3, 620), (ts - 0.2, 744))
    y = 662
    # jeden rząd śladów: odcisk pojawia się, gdy noga przeszła
    for i in range(24):
        fx = 40 + i * 31
        if fx < ch["x"] - 14:
            st.put(KL.spr("ślad stopy", slad()), fx, y + (5 if i % 2 else -4), P.drzewa + 0.01, w=36, anchor=(0.5, 0.5), shadow=None)
    f = A.zwrot(t, te + 0.02, 1.0, -1.0) if t < te + 1.05 else A.zwrot(t, te + 1.1, -1.0, 1.0)
    K.lalka(st, t, "Bras", "bras_zima", ch["x"], h=330, y=y, hop=ch["hop"], lean=ch["lean"], flip=f, przod=14 + 16 * math.sin(t * 7) * (ch["hop"] > 0), tyl=14 - 16 * math.sin(t * 7) * (ch["hop"] > 0), kiwa=16 * kb + 6 * A.puls(t, te + 0.3, 0.2, 0.3, 0.2), mina=[(0.0, "neutral"), (te + 0.25, "zdziwienie"), (te + 1.2, "neutral"), (ts + 0.5, "radosc")])
    W.para(st, t, ch["x"] + 34 * f, 424, p=W.P_LALKI + 0.004, n=3, wys=30, szer=8, okres=1.6, alpha=0.4, seed=3, h=16) if hasattr(W, "para") else W.SW.para(st, t, ch["x"] + 34 * f, 424, p=W.P_LALKI + 0.004, n=3, wys=30, szer=8, okres=1.6, alpha=0.4, seed=3, h=16)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.02))


@KL.klocek
def slad(seed=1441):
    return KL.sklej(40, 18, [(KL.M(KL.E(26, 9, 12, 7), KL.E(9, 9, 6, 5)), (142, 164, 190), dict(kind="gladki", cien=0.0))], seed)


def s_kasa_po_co(st, w, t, T):
    tm, ts, tt = sl("kasa_po_co", "marketing"), sl("kasa_po_co", "someone"), sl("kasa_po_co", "tab")
    A.kadr(st, t, T, "PB", na=(610, 440), do=(470, 446), ruch_="panorama", seed=63, wejscie=(40, 0, 0.8))
    W.niebo_barwy(st, (18, 24, 48), (62, 76, 112), t=t, seed=186, gwiazdy=150, ksiezyc=(0.4, 0.16, 40, (240, 232, 200)))
    W.pas(st, 470, P.gory, (70, 84, 116), amp=50, faza=1.6, trawa=False, seed=1451)
    zas = A.gladko(A.okno(t, tt - 0.15, tt + 0.45))
    dom(st, t, 900, 640, w=1180, h=394, wyciete=(1,), jasne=(), snieg=True, wnetrze=(244, 196, 94), bras=dict(okno=1, h=250, dol=0.48, flip=-1, przod=(lambda s: (s["bark_przod"][0] + 24 - 66 * (1 - zas) * 0.2, s["bark_przod"][1] + 30 - 46 * A.okno(t, tt - 0.5, tt))), tyl=12, mina=[(0.0, "zdziwienie"), (ts, "neutral"), (tt - 0.4, "zlosc")]))
    ox, oy, ow, oh = okno_srodek(1, 900, 640, 1180, 394)
    # firanka zasuwa się na kółkach
    W.rz(st, t, "firanka", firanka_okna(), ox + ow / 2 - 2, oy - oh / 2 + 3, h=oh - 4, p=P_DOM - 0.001, anchor=(1.0, 0.0), sx=0.16 + 0.84 * zas, rodzaj="dekoracja")
    W.poswiata(st, ox, oy, 480, P_DOM + 0.004, 0.5 - 0.24 * zas, (1.0, 0.8, 0.4))
    W.pas(st, 634, P.drzewa, (143, 160, 184), amp=26, faza=2.4, trawa=False, snieg=True, seed=1452)
    # wybieg: sanki z opony, na nich książka w futrze i cylindrze
    sxx, syy = 560, 690
    W.rz(st, t, "sanki z opony", RZ.opona_lezy(200, 80, siedzisko=(182, 76, 58)), sxx, syy + 8, w=230, p=W.P_LALKI)
    kob = A.gladko(A.okno(t, tm, tm + 0.4))
    sx = math.cos(math.pi * 0.5 * kob)
    poz = 4 * math.sin(t * 2.6)
    bx, by = sxx, syy - 66
    # rachunek jak tren: rozwija się po śniegu w lewo
    dl = A.gladko(A.okno(t, tm + 0.1, ts + 0.1))
    ub = A.ruch(A.okno(t, ts, ts + 0.7), 0.04, 0.05)
    if dl > 0.01:
        L = 420 * dl
        x1, y1 = bx - 26, by - 8
        n = 7
        for i in range(n):
            u0, u1 = i / n, (i + 1) / n
            f = lambda u: (x1 - L * u, y1 + (62 * min(1.0, u * 3.2)) - (118 * ub * max(0.0, (u - 0.55) / 0.45) ** 1.5) + 4 * math.sin(u * 18 + t * 3) * dl)  # noqa: E731
            a, b = f(u0), f(u1)
            W.rz(st, t, "rachunek jak tren", rachunek_kawalek(i == n - 1, i == n - 1), a[0] + 2, a[1], w=L / n + 6, p=W.P_LALKI + 0.003, anchor=(1.0, 0.5), rot=math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) - 180, z=0.01 * i)
        kon = f(1.0)
    ks = W.ksiazka_postac(st, t, "książka w futrze", bx, by + 2, 214, gr=24, flip=-1, lean=poz * 0.5, rece=(58 + 6 * math.sin(t * 3), 30), nogi=True, p=W.P_LALKI + 0.004, z=0.3) if sx > 0.35 else None
    if ks is None:  # bokiem: sam gruby grzbiet
        W.rz(st, t, "książka w futrze", RZ.ksiazka_grzbiet(54, 170, rok="GUIDE"), bx, by - 40, h=172, p=W.P_LALKI + 0.004, rot=poz * 0.5, z=0.3)
        for s in (-1, 1):
            W.nitka(st, t, "książka w futrze", [(bx + 12 * s, by - 42), (bx + 13 * s, by - 20), (bx + 12 * s, by), (bx + 12 * s - 12, by)], W.P_LALKI + 0.004, width=6, color=(58, 46, 40), alpha=1.0, z=0.29)
    W.rz(st, t, "futro", futro(), bx, by - (72 if sx > 0.35 else 78), w=182 if sx > 0.35 else 96, p=W.P_LALKI + 0.005, anchor=(0.5, 0.5), rot=poz * 0.5, z=0.4)
    W.rz(st, t, "cylinder", RZ.kapelusz("cylinder", 110, (40, 38, 46), (150, 60, 50)), bx + 2 + poz * 0.8, by - 204, w=112 if sx > 0.35 else 96, p=W.P_LALKI + 0.005, rot=poz * 0.8 - 4, z=0.5)
    # burmistrz wychyla się z ciemności i podnosi koniec rachunku
    km = A.gladko(A.okno(t, ts - 0.45, ts + 0.1))
    if km > 0:
        cel = (lambda s: (kon[0] + 6, kon[1])) if dl > 0.9 else 40
        K.lalka(st, t, "burmistrz", "burmistrz", -60 + 158 * km, h=330, y=712 + 112 * (1 - ub), przod=cel, tyl=14, lean=9 * (1 - ub) + 3, mina=[(0.0, "neutral"), (ts + 0.8, "zdziwienie")], kiwa=8 * (1 - ub), tint=None)
    # flesz: błysk w pierwszej klatce i drugi po obrocie
    for t0 in (0.05, tm + 0.55):
        b_ = max(0.0, 1 - abs(t - t0) / 0.16) if t >= t0 - 0.05 else 0
        if b_ > 0:
            W.poswiata(st, 640, 460, 1300, W.P_LALKI + 0.02, 0.75 * b_, (0.95, 0.97, 1.0))
    W.platki(st, t, n=34, seed=15, v=(40, 80), wiatr=10)
    W.rampa(st)
    st.spot = (560, 480, W.P_LALKI, 430 + 260 * km, 0.48)
    W.swiatlo(st, w, t, dim=1.08, extra=(1.0, 1.0, 1.05))


@KL.klocek
def futro(seed=1461):
    """Futro z papierowych kosmyków: kołnierz i dwie poły; w rozcięciu widać etykietę."""
    w, h = 200, 166
    parts = []
    for r_ in range(6):
        for s in (-1, 1):
            for j in range(2):
                x, y = w / 2 + s * (68 + 20 * j - 3 * (r_ == 0)), 26 + r_ * 22 + 7 * j
                parts.append((KL.P([(x - 17, y - 12), (x - 4, y - 19), (x + 14, y - 14), (x + 18, y + 6), (x + 6, y + 21), (x - 12, y + 16)]), KL.sh((150, 112, 80), 0.84 + 0.09 * ((r_ + j) % 4)), dict(edge=1, cien=0.35)))
    for i in range(13):
        a = math.pi * i / 12
        x, y = w / 2 - 78 * math.cos(a), 20 + 26 * math.sin(a)
        parts.append((KL.E(x, y, 16, 14), KL.sh((176, 136, 98), 0.9 + 0.07 * (i % 3)), dict(edge=1, cien=0.35)))
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def rachunek_kawalek(koniec=False, suma=False, seed=1463):
    """Kawałek długiego rachunku w poprzek kadru (wiersze pozycji biegną wzdłuż)."""
    w, h = 90, 62
    im = KL.sklej(w, h, [(KL.R(0, 2, w, h - 2), (248, 244, 232), dict(edge=1, kind="gladki", contrast=0.4))], seed)

    def rys(d):
        for i in range(3):
            d.rectangle([8, 12 + i * 15, 50 + (i * 13) % 20, 16 + i * 15], fill=(120, 112, 102, 190))
            d.rectangle([68, 12 + i * 15, 82, 16 + i * 15], fill=(178, 60, 44, 210))
    return KL.warstwa(im, rys)


@KL.klocek
def firanka_okna(seed=1465):
    w, h = 120, 170
    im = KL.sklej(w, h, [(KL.P([(0, 0), (w, 0), (w, h - 4), (w * 0.8, h), (w * 0.6, h - 6), (w * 0.4, h), (w * 0.2, h - 6), (0, h)]), (206, 92, 74), dict(edge=2))], seed)
    return KL.warstwa(im, lambda d: [d.line([(w * k, 4), (w * k, h - 10)], fill=(160, 60, 50, 160), width=4) for k in (0.18, 0.38, 0.58, 0.78)])


def s_kl_licznik(st, w, t, T):
    t3, t0, t2, t1 = (sl("kl_licznik", x) for x in ("three", "none", "two", "one"))
    A.kadr(st, t, T, "PS", na=(640, 420), ruch_="dojazd", seed=74, wejscie=(-60, 0, 1.0))
    ziemia(st, t, ((186, 200, 206), (236, 230, 210)), (170, 170, 146), (156, 158, 124), (138, 143, 111), chmury=(244, 242, 234), seed=3)
    dom(st, t, 1080, 640, w=900, h=300, wyciete=(), jasne=(3,))
    W.rz(st, t, "płot", RZ.plot(700, 90), 260, 672, w=560, p=P.drzewa + 0.004, rodzaj="dekoracja")
    W.rz(st, t, "sanki oparte o płot", RZ.opona(240, "pusta"), 330, 690, h=128, p=P.drzewa + 0.006, rot=9)
    for i, (x, ww) in enumerate(((120, 220), (760, 260), (1010, 200))):
        W.rz(st, t, f"łata śniegu {i}", RZ.zaspa(500, 60, seed=148 + i), x, 690, w=ww, p=P.drzewa + 0.007 + 0.001 * i, rodzaj="dekoracja")
    # Bras zamiata: miotła chodzi w prawo i w lewo, śnieg leci spod włosia
    f = math.sin(t * 4.4)
    x = A.tor(t, (0.0, 566), (T, 650))
    szk = K.lalka(st, t, "Bras", "bras_zima", x, h=334, przod=(lambda s: (s["bark_przod"][0] + 48 + 12 * f, s["bark_przod"][1] + 60)), tyl=(lambda s: (s["bark_tyl"][0] + 62 + 8 * f, s["bark_tyl"][1] + 16)), lean=5 + 2 * f, kiwa=12, mina="neutral")
    hx, hy = szk["przod"]["dlon"]
    W.w_dloni(st, t, "miotła", RZ.miotla(260), szk, (0.5, 0.5), 226, rot=-17 - 15 * f, napis=False)
    bx, by = hx + 34 + 60 * f * 0.6 + 26, 694
    for i in range(16):
        fz = (t * 0.7 + i / 16) % 1.0
        st.put(W.Z0.prop("kulka"), bx + 20 + 190 * fz, by - 74 * 4 * fz * (1 - fz) * W.SW._rnd(i + 3) - 4, W.P_LALKI + 0.006, h=9 + 10 * W.SW._rnd(i), anchor=(0.5, 0.5), alpha=0.95 * (1 - fz * 0.5), shadow=(1, 1, 2, 0.2))
    W.rz(st, t, "kupka śniegu", RZ.zaspa(500, 110, seed=149), 850 + 30 * t / T, 700, w=170 + 16 * t, p=W.P_LALKI + 0.007)
    # wielka tabliczka na nitkach: liczba wpada jak na tablicy wyników
    lic = [(-9, "3"), (t0, "0"), (t2, "2"), (t1, "1")]
    i = max(j for j, (a, _) in enumerate(lic) if t >= a)
    a, cyf = lic[i]
    k = A.okno(t, a, a + 0.16) if i else A.okno(t, 0.0, t3)
    yt = 262 + (0 if i else -330 * (1 - A.gladko(k)))
    kol = 5 * math.sin((t - a) * 13) * math.exp(-2.6 * (t - a))
    for s in (-1, 1):
        W.nitka(st, t, "tabliczka z liczbą", [(616 + s * 70, yt - 78), (616 + s * 84, -170)], P.rekwizyty + 0.018, width=3)
    W.rz(st, t, "tabliczka z liczbą", RZ.tabliczka(220, 180, cyf, tlo=(242, 243, 241), kolor=(178, 60, 44) if cyf in "01" else (54, 60, 56), ramka=(92, 74, 56), roz=150), 616, yt - 86, w=212, p=P.rekwizyty + 0.02, anchor=(0.5, 0.0), rot=kol)
    if i and k < 1:  # nowa cyfra klapie z góry
        st.put(KL.spr("klapka", RZ.tabliczka(196, 80, "", tlo=(226, 224, 214), kolor=(0, 0, 0))), 616, yt - 78, P.rekwizyty + 0.021, w=190, anchor=(0.5, 0.0), sy=max(0.05, 1 - k), shadow=(2, 5, 5, 0.4))
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.03, extra=(1.02, 1.01, 0.98))


def s_pay_plateau(st, w, t, T):
    tp, ta = sl("pay_plateau", "plateau"), sl("pay_plateau", "accident")
    A.kadr(st, t, T, "PP", na=(740, 410), do=(650, 404), ruch_="panorama", seed=78, wejscie=(50, 0, 1.0))
    ziemia(st, t, ((120, 178, 210), (214, 232, 226)), (176, 176, 112), (196, 182, 100), (201, 180, 92), chmury=(252, 250, 242), seed=4)
    # ślad opon ciągnie się od auta po horyzont (odsłania się od „accident” od dołu)
    ks = A.gladko(A.okno(t, ta - 0.5, ta + 0.35))
    W.rz(st, t, "droga żwirowa", droga_kreta(0.0), 640, 690, w=560, crop=False, p=P.drzewa + 0.001, rodzaj="dekoracja")
    if ks > 0.02:
        W.rz(st, t, "ślad opon po horyzont", droga_kreta(round(ks * 24) / 24), 640, 690, w=560, crop=False, p=P.drzewa + 0.0014)
    dom(st, t, 1190, 632, w=820, h=274, wyciete=(1,), jasne=(), menu=1, wnetrze=(216, 196, 150))
    hustawka(st, t, 66, 700, h=460, kolor=(112, 150, 82), buja=10)
    # auto: drzwi się otwierają, turysta wysiada
    W.auto(st, t, "auto", 700, 686, 132, rodzaj="dzis", typ="hatchback", kolor=(204, 98, 66), p=W.P_LALKI - 0.004, droga=0)
    kd = A.gladko(A.okno(t, -0.15, 0.4)) * (1 - A.gladko(A.okno(t, 1.7, 2.05)))
    x = A.tor(t, (0.1, 740), (1.5, 868))
    kw = A.gladko(A.okno(t, 0.1, 0.8))
    f = A.tor(t, (tp - 0.1, 1.0), (tp + 0.12, -1.0), (tp + 0.95, -1.0), (tp + 1.17, 1.0))
    gwizd = A.okno(t, tp + 1.3, tp + 1.5)
    K.lalka(st, t, "turysta", "turysta", x, h=318, y=708 + 40 * (1 - kw), hop=5 if 0.7 < t < 1.5 else 0, flip=f, lean=9 * (1 - kw), przod=(lambda s: (s["bark_przod"][0] + 26 * s["flip"], s["bark_przod"][1] + 76)) if t < tp + 1.2 else 40 + 50 * gwizd, tyl=14 + 60 * gwizd, kiwa=-6 * gwizd + 4 * math.sin(t * 3), mina=[(0.0, "neutral"), (tp, "zdziwienie"), (tp + 1.3, "radosc")])
    W.rz(st, t, "drzwi auta", drzwi_auta(), 742, 670, h=112, p=W.P_LALKI + 0.006, anchor=(1.0, 1.0), sx=0.12 + 0.9 * kd)
    kr = A.puls(t, ta + 0.2, 0.15, 0.9, 0.3)
    W.krowa(st, t, "krowa", 392, 690, 170, p=W.P_LALKI + 0.002, glowa=-12 + 17 * math.sin((t - ta) * 11) * kr)
    W.rampa(st)
    W.swiatlo(st, w, t, dim=1.05, extra=(1.02, 1.01, 0.96))


@KL.klocek
def drzwi_auta(kolor=(204, 98, 66), seed=1471):
    return KL.sklej(110, 124, [(KL.P([(6, 50), (34, 6), (104, 6), (104, 118), (6, 118)]), kolor, dict(edge=2, shade=0.18)), (KL.P([(20, 50), (42, 16), (96, 16), (96, 50)]), (188, 208, 212), dict(edge=1, kind="gladki")), (KL.R(76, 62, 96, 68), KL.sh(kolor, 0.5))], seed)


DROGA_PTS = ((716, 442, 4), (650, 450, 8), (566, 462, 12), (520, 482, 17), (544, 508, 23), (622, 532, 32), (690, 560, 46), (704, 610, 64), (690, 700, 92))


@KL.klocek
def droga_kreta(ile=0.0, seed=1473):
    """Kręta droga z horyzontu pod auto (arkusz 560 × 320, lewy górny róg w (360, 370)); ile = 0 — sama droga, ile > 0 — tylko dwa ślady
    bieżnika na tej części drogi, licząc od auta po horyzont."""
    from PIL import Image, ImageDraw
    n = 90
    pts = []
    m = len(DROGA_PTS) - 1
    for i in range(n + 1):  # Catmull-Rom przez punkty drogi
        u = i / n * m
        j = min(m - 1, int(u))
        f = u - j
        P_ = [DROGA_PTS[max(0, min(m, j + d))] for d in (-1, 0, 1, 2)]
        pts.append(tuple(0.5 * (2 * P_[1][c] + (P_[2][c] - P_[0][c]) * f + (2 * P_[0][c] - 5 * P_[1][c] + 4 * P_[2][c] - P_[3][c]) * f * f + (3 * P_[1][c] - P_[0][c] - 3 * P_[2][c] + P_[3][c]) * f ** 3) for c in range(3)))
    pts = [(x - 360, y - 370, max(3.0, s)) for x, y, s in pts]
    nor = []
    for i, (x, y, s) in enumerate(pts):
        a, b = pts[max(0, i - 1)], pts[min(n, i + 1)]
        dx, dy = b[0] - a[0], b[1] - a[1]
        L = math.hypot(dx, dy) or 1
        nor.append((-dy / L, dx / L))
    if ile <= 0:
        lewa = [(x + nx * s / 2, y + ny * s / 2 * 0.8) for (x, y, s), (nx, ny) in zip(pts, nor)]
        prawa = [(x - nx * s / 2, y - ny * s / 2 * 0.8) for (x, y, s), (nx, ny) in zip(pts, nor)]
        return KL.sklej(560, 320, [(KL.P(lewa + prawa[::-1]), (236, 224, 188), dict(edge=2, contrast=0.6))], seed)
    im = Image.new("RGBA", (560, 320), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i in range(int(n * (1 - ile)), n):
        (x, y, s), (nx, ny) = pts[i], nor[i]
        for u in (-0.27, 0.27):
            for v in (-0.05, 0.05):
                cx, cy = x + nx * s * (u + v), y + ny * s * (u + v) * 0.8
                r = max(0.9, s * 0.045)
                if i % 2 == (v > 0):
                    d.ellipse([cx - r * 1.4, cy - r, cx + r * 1.4, cy + r], fill=(104, 82, 56, 255))
                else:
                    d.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=(130, 106, 74, 235))
    return im
