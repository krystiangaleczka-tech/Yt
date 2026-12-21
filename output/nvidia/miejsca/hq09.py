"""Miejsce: biuro NVIDII w kryzysie, Santa Clara 2009, noc (PLAN_MIEJSC: hq09).

Paleta: zgaszona szałwia kafli akustycznych, szary beton, czerwień lampki alarmu. Za boksem regał ze zwróconymi
laptopami (po wadzie chipów z 2008) z cienkim dymkiem. Kierownik stoi obok biurka. Ujęcia: hak_dym (prolog),
odmowa_powod (Akt IV). Koperta FREE GPU? przylatuje z lewej (z Toronto) i z czerwonym NO odlatuje w lewo.
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "hq09"
OKNO = (880, 90, 1160, 320)
SZALWIA = (142, 152, 132)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, SZALWIA, wzor="akustyczne", gzyms=(-6, (190, 190, 182)), cokol=(566, (84, 88, 82)),
                     otwory=[("okno", OKNO)], opaska=(176, 176, 170), x0=W.SC_X0, y0=W.SC_Y0, seed=12)


@KL.klocek
def lampka_alarmu(h=70, seed=341):
    w = int(h * 0.9)
    parts = [(KL.R(w * 0.1, h * 0.72, w * 0.9, h), (60, 60, 64), dict(edge=1)),
             (KL.M(KL.R(w * 0.18, h * 0.3, w * 0.82, h * 0.74), KL.E(w / 2, h * 0.32, w * 0.32, h * 0.3)), (196, 46, 40), dict(kind="gladki", edge=2))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def scianka_boksu(w=420, h=250, kolor=(92, 104, 120), seed=343):
    parts = [(KL.R(0, 10, w, h), kolor, dict(kind="lisc", contrast=0.4, edge=1)), (KL.R(0, 0, w, 14), (176, 178, 182), dict(edge=1)),
             (KL.R(w * 0.06, h * 0.2, w * 0.3, h * 0.46), (244, 236, 180), dict(kind="gladki", rough=0.6, cien=0.3)),
             (KL.R(w * 0.36, h * 0.16, w * 0.52, h * 0.36), (236, 200, 200), dict(kind="gladki", rough=0.6, cien=0.3))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def kasetka(w=120, h=60, kolor=(56, 92, 70), otwarta=True, seed=347):
    parts = [(KL.R(0, h * 0.3, w, h), kolor, dict(edge=2, shade=0.2))]
    if otwarta:
        parts += [(KL.P([(4, h * 0.3), (w - 4, h * 0.3), (w - 14, 0), (14, 0)]), KL.sh(kolor, 0.8), dict(edge=1)),
                  (KL.R(8, h * 0.34, w - 8, h * 0.46), (30, 40, 34), dict(kind="gladki"))]
    return KL.sklej(w, h, parts, seed)


@KL.klocek
def banknot(w=90, h=40, seed=349):
    im = KL.sklej(w, h, [(KL.R(0, 0, w, h), (150, 186, 140), dict(kind="gladki", edge=1)),
                         (KL.E(w / 2, h / 2, h * 0.32, h * 0.32), (110, 150, 110), dict(kind="gladki"))], seed)
    return KL.warstwa(im, lambda d: KL.napis(d, (w * 0.15, h * 0.28), "1", h * 0.3, (60, 90, 60)))


@KL.klocek
def ksiega_strat(w=150, h=60, seed=353):
    im = KL.sklej(w, h, [(KL.R(0, 6, w, h), (150, 40, 38), dict(edge=2)), (KL.R(4, 0, w / 2 - 2, h - 8), (244, 240, 226), dict(kind="gladki")),
                         (KL.R(w / 2 + 2, 0, w - 4, h - 8), (244, 240, 226), dict(kind="gladki"))], seed)

    def rys(d):
        for i in range(4):
            d.line([(12, 10 + i * 9), (w / 2 - 12, 10 + i * 9)], fill=(120, 120, 120, 150), width=1)
        KL.napis(d, (w * 0.75, h * 0.42), "-$", h * 0.36, (196, 40, 36), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, alarm=0.0):
    W.okno(st, OKNO, KL.okno(280, 230, (196, 196, 190), szpr=(3, 1), zaluzja=(214, 206, 180)),
           KL.widok(440, 360, "parking", "noc", seed=6, akcent=(236, 196, 120)))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (96, 100, 108), (80, 84, 92), seed=9))
    W.deko(st, "lampka alarmu", lampka_alarmu(), 300, 96, h=64)
    st.put(W.J.glow(), 300, 124, W.P_DEKO + 0.002, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.12 + 0.42 * alarm,
           shadow=None, tint=(1.0, 0.25, 0.2))
    W.deko(st, "plakat", KL.plakat(150, 200, (40, 70, 60), "GeForce\n9800", motyw="pasy", akcent=(118, 185, 0)), 560, 172, h=160)  # napis cały także w Z
    W.mebel(st, t, "regał zwrotów", "hq09_regal", KL.regal(300, 500, (120, 122, 128), polki=4, ksiazki=None, seed=59), 150, 480,
            rzad="przy_scianie")
    u = K.uk(st, t)
    for i in range(4):
        for j in range(3):
            x, y = u.powierzchnia("regał zwrotów", f"polka{i + 1}", 0.2 + 0.28 * j)
            for n_, (kol, dy) in enumerate((((196, 198, 204), 1), ((226, 224, 218), -9), ((176, 180, 188), -19))):
                if (i + j + n_) % 4 == 3:
                    continue
                W.rzecz(st, t, f"laptop {i}.{j}.{n_}", KL.laptop(160, 24, kolor=kol, otwarty=False, seed=101 + j + n_), x + 3 * n_, y + dy,
                        26, W.P.wzgorza + 0.002 + 0.001 * n_)
    W.SW.dym(st, t, 230, 300, p=W.P.wzgorza + 0.01, skala=0.5, seed=5, ile=4)
    W.deko(st, "napis zwroty", KL.plakat(150, 46, (186, 52, 44), "RETURNS", motyw="brak"), 150, 196, h=40, p=W.P.wzgorza + 0.004)
    W.mebel(st, t, "boks", "hq09_boks", (scianka_boksu(), {}), 1040, 250, rzad="przy_scianie")
    jarz = 0.22 + (0.0 if int(t * 7) % 11 else -0.14)  # jarzeniówka mrugnie od czasu do czasu
    W.lampa(st, t, 700, KL.lampa("jarzeniowka", (190, 192, 196)), h=60, y=-10, seed=762, swiatlo_=(0.86, 0.96, 1.0),
            alpha=jarz, w_swiatla=620)
    W.mebel(st, t, "biurko", "hq09_biurko", KL.biurko(460, 240, (128, 132, 138), styl="metal", blat=(150, 152, 156)), 600, 190,
            rzad="lalki", glebia=-0.006)
    W.na_meblu(st, t, "telefon", KL.telefon(styl="przyciski", kolor=(60, 60, 66)), "biurko", 0.12, 40)
    # papiery osadzone 1 px w blat: arkusz ma miękki dolny brzeg, który przy najeździe w odmowa_powod (×2,6) dawał
    # 2 px szpary pod stosem (kontrola „stoi na”)
    u = K.uk(st, t)
    x, y = u.powierzchnia("biurko", "blat", 0.32)
    a = W.ark("papiery", KL.papiery())
    pp = u.obiekty["biurko"]["p"] + 0.002
    u.rzecz("papiery", a, x, y + 1.0, pp, (a.srodek, a.dol), 34)
    u.relacje.append(("papiery", "biurko", "na blat"))
    u.na_powierzchni("papiery", (x, y, pp), "papiery stoi na: biurko")
    W.rampa(st)


def _stempel(st, t, t_bierze, t_uderza, kier_x):
    """Ruch pieczątki: leży na biurku, kierownik ją bierze, unosi i uderza w kopertę; zwraca (szkielet ręki, chwila NO)."""
    u = K.uk(st, t)
    leży = u.powierzchnia("biurko", "blat", 0.93)
    cel = u.powierzchnia("biurko", "blat", 0.74)
    gora = (cel[0] + 6 * kier_x, cel[1] - 62)
    if t < t_bierze + 0.3:
        reka = A.siega((leży[0], leży[1] - 54), t, t_bierze, t_bierze + 0.3, kat0=8)
    else:
        def reka(szk):
            k1 = A.ruch(A.okno(t, t_bierze + 0.3, t_uderza - 0.5), 0.08, 0.05)
            k2 = A.gladko(A.okno(t, t_uderza - 0.15, t_uderza))
            x = leży[0] + (gora[0] - leży[0]) * k1
            y = leży[1] - 54 + (gora[1] - leży[1] + 54) * k1 + (cel[1] - 54 - gora[1]) * k2
            if t > t_uderza + 0.35:
                y -= 40 * A.gladko(A.okno(t, t_uderza + 0.35, t_uderza + 0.7))
            return (x, y)
    return reka, leży, cel


def _kierownik(st, t, reka, mina):
    return K.lalka(st, t, "kierownik", "inzynier1", 788, flip=-1, przod=reka, tyl=8, mina=mina)


def _pieczatka_rysuj(st, t, szk, t_bierze, leży):
    img = W.pieczatka()
    if t < t_bierze + 0.3 or szk is None:
        W.rzecz(st, t, "pieczątka", img, leży[0], leży[1], 54, W.P_LALKI - 0.003)
    else:
        W.w_dloni(st, t, "pieczątka", img, szk, (0.5, 0.25), 54, rot=0)


def s_hak_dym(st, w, t, T):
    """PP: koperta od pierwszej klatki leci z lewej na biurko, kamera prowadzi ją do biurka; alarm pulsuje na „crisis”;
    na „no” pieczątka NO, kamera drga."""
    t_cr, t_bierze, t_no = sl("hak_dym", "crisis"), sl("hak_dym", "stamped") - 0.2, sl("hak_dym", "no")
    alarm = 0.5 + 0.5 * math.sin((t - t_cr) * 9) if t > t_cr else 0.0
    A.kadr(st, t, T, "PP", na=(620, 420), do=(700, 470), typ_do="Z", ruch_="przejazd", od=1.6, przez=1.8, seed=10,
           wstrzas=[(t_no, 7)], wejscie=(-190, -70, 1.0))
    scena(st, w, t, alarm)
    reka, leży, cel = _stempel(st, t, t_bierze, t_no, -1)
    szk = _kierownik(st, t, reka, [(0.0, "neutral"), (t_bierze, "zlosc")])
    _pieczatka_rysuj(st, t, szk, t_bierze, leży)
    # koperta wlatuje z lewej (z Toronto) i ląduje na biurku
    k = A.okno(t, -0.15, 0.85)
    x = A.tor(k, (0.0, cel[0] - 520), (0.6, cel[0] - 140), (1.0, cel[0]))
    y = A.tor(k, (0.0, 230), (0.6, cel[1] - 120), (1.0, cel[1]))
    img = W.koperta(stempel=t >= t_no)
    W.rzecz(st, t, "koperta", img, x, y, 58, W.P_LALKI - 0.004, anchor=(0.5, 1.0),
            rot=(1 - A.gladko(k)) * -25, sy=0.78 if k >= 1 else 0.78 + 0.22 * (1 - k))
    W.swiatlo(st, w, t, extra=(0.96 + 0.06 * alarm, 0.98 - 0.05 * alarm, 1.0 - 0.06 * alarm))


def s_odmowa_powod(st, w, t, T):
    """PŚ (kamera od pierwszej klatki schodzi na biurko): kierownik przy rachunkach; od pierwszej klatki z kasetki wypada ostatni banknot; na „no” pieczątka odbija kopertę w lewo."""
    t_cash, t_no = sl("odmowa_powod", "cash"), sl("odmowa_powod", "no")
    t_bierze = 1.4
    A.kadr(st, t, T, "PS", na=(600, 470), do=(690, 480), typ_do="Z", ruch_="przejazd", od=1.3, przez=1.4, seed=11,
           wstrzas=[(t_no, 6)], wejscie=(-60, -50, 0.9))
    scena(st, w, t, alarm=0.25 + 0.25 * math.sin(t * 6))
    W.na_meblu(st, t, "księga strat", ksiega_strat(), "biurko", 0.5, 40)  # 28 → 40: „-$” czytelne (reżyser 18.12.2026)
    W.na_meblu(st, t, "kasetka", kasetka(), "biurko", 0.24, 34)
    u = K.uk(st, t)
    kx, ky = u.powierzchnia("biurko", "blat", 0.24)
    kb = A.okno(t, min(t_cash, 0.15) - 0.15, min(t_cash, 0.15) + 1.05)
    if kb > 0:
        bx = kx + 70 * kb + 10 * math.sin(kb * 9)
        by = ky - 30 - 40 * math.sin(math.pi * min(1, kb * 1.4)) + 150 * max(0, kb - 0.5) ** 2 * 4
        st.put(KL.spr("banknot", banknot()), bx, by, W.P_PRZOD + 0.02, h=22, anchor=(0.5, 0.5), rot=40 * math.sin(kb * 7),
               shadow=(3, 5, 4, 0.35), z=0.2)
    reka, leży, cel = _stempel(st, t, t_bierze, t_no, -1)
    szk = _kierownik(st, t, reka, [(0.0, "neutral"), (t_no - 0.6, "zlosc")])
    _pieczatka_rysuj(st, t, szk, t_bierze, leży)
    # koperta leży na biurku; po uderzeniu NO odlatuje w lewo (do Toronto)
    k = A.okno(t, t_no + 0.08, t_no + 0.9)
    x = A.tor(k, (0.0, cel[0]), (1.0, -260))
    y = cel[1] - 200 * math.sin(math.pi * k * 0.6)
    W.rzecz(st, t, "koperta", W.koperta(stempel=t >= t_no), x, y, 70, W.P_LALKI - 0.004 + 0.05 * k, anchor=(0.5, 1.0),
            rot=-30 * k, sy=0.78 + 0.22 * A.gladko(min(1, k * 3)))
    # reżyser 18.12.2026 „napisy mało czytelne”: koperta 58 → 70 i szybki najazd na nią tuż przed „no” — FREE GPU? i czerwone
    # NO czytelne na telefonie (Wytyczne 1.39: puenta ma najazd)
    # najazd na planie biurka (nie lalek): rzeczy na blacie nie rozjeżdżają się z blatem przy powiększeniu
    W.najazd(st, t, t_no - 0.45, (cel[0], cel[1] - 40), u.obiekty["biurko"]["p"], m=2.6, dl=0.3)
    W.swiatlo(st, w, t, extra=(1.0, 0.97, 0.96))
