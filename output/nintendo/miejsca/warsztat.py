"""Miejsce: kąt narzędziowy w fabryce kart po godzinach (PLAN_MIEJSC: warsztat; 1965–66, 1997).

Znak rozpoznawczy: składane ramię z listewek na stole pod jedną bursztynową lampą. Paleta: bursztyn lampy, brąz desek;
w 1997 (yo_stol) ten sam stół w zimnej szarości, puste haki.
Ujęcia: plan_zasiew (D: przez strop do Yokoia, dwie listewki na krzyż), reka_warsztat (PŚ: składa harmonijkę), reka_nazwa (PP: ramię łapie piłkę, goni drugą przez cały warsztat; zjeżdża pudełko ULTRA HAND); zapowiedź zap_2; yo_stol (D, poważne: pusty stół, 1997).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "warsztat"
SCIANA, DESKI, STOL = (134, 94, 62), (146, 104, 68), (170, 118, 72)
X_STOL, W_STOL, H_STOL = 560, 460, 150  # stół warsztatowy; blat y = STOPY - H_STOL
Y_BLAT = W.STOPY - H_STOL
BURSZTYN = (1.0, 0.76, 0.42)
X_LAMPA = 600


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, SCIANA, wzor="panele", wzor_kolor=KL.sh(SCIANA, 0.8), gzyms=(-10, KL.sh(SCIANA, 0.6)), cokol=(566, KL.sh(SCIANA, 0.66)),
                     otwory=[("okno", (78, 196, 218, 356))], opaska=KL.sh(SCIANA, 1.25), x0=W.SC_X0, y0=W.SC_Y0, seed=5801)


@KL.klocek
def tablica_narzedzi(narzedzia=True, w=430, h=220, seed=5803):
    """Deska z hakami na narzędzia (430 × 220): młotek, piła, klucze, obcęgi, śrubokręty; w 1997 same haki i jaśniejsze ślady."""
    parts = [(KL.R(0, 0, w, h), (112, 78, 54), dict(edge=2, shade=0.1))]
    st_, dr = (176, 180, 186), (196, 116, 56)
    if narzedzia:
        parts += [(KL.R(38, 50, 50, 176), dr, dict(edge=1)), (KL.R(18, 30, 74, 58), st_, dict(edge=1)),  # młotek
                  (KL.P([(98, 40), (206, 74), (206, 92), (98, 66)]), st_, dict(edge=1)), (KL.P([(196, 62), (234, 72), (232, 108), (198, 100)]), dr, dict(edge=1)),  # piła
                  (KL.L([(264, 60), (264, 160)], 12), st_, dict(edge=1)), (KL.E(264, 48, 17, 17), st_, dict(edge=1)), (KL.E(264, 44, 8, 9), (112, 78, 54), dict(cien=0)),  # klucz
                  (KL.L([(300, 66), (300, 146)], 10), KL.sh(st_, 0.86), dict(edge=1)), (KL.E(300, 56, 13, 13), KL.sh(st_, 0.86), dict(edge=1)), (KL.E(300, 52, 6, 7), (112, 78, 54), dict(cien=0)),
                  (KL.L([(338, 36), (346, 96)], 9), st_, dict(edge=1)), (KL.L([(358, 36), (350, 96)], 9), st_, dict(edge=1)), (KL.L([(346, 92), (332, 172)], 10), (176, 58, 46), dict(edge=1)), (KL.L([(350, 92), (364, 172)], 10), (176, 58, 46), dict(edge=1))]
        for i, k in enumerate(((206, 60, 46), (226, 176, 60), (60, 110, 150))):  # śrubokręty
            x = 110 + 34 * i
            parts += [(KL.R(x - 3, 130, x + 3, 176), st_), (KL.R(x - 8, 106, x + 8, 142), k, dict(edge=1))]
        parts += [(KL.R(392, 46, 400, 150), st_, dict(edge=1)), (KL.R(384, 140, 408, 186), dr, dict(edge=1))]  # pilnik
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        for x, y in ((46, 24), (150, 36), (264, 26), (300, 38), (348, 28), (396, 36), (110, 98), (144, 98), (178, 98)):
            d.arc([x - 5, y - 4, x + 5, y + 8], 0, 200, fill=(222, 214, 196, 255), width=3)
    return KL.warstwa(im, rys)


@KL.klocek
def lista_plac(seed=5805):
    """Lista PAYROLL (arkusz 150 × 200): nagłówek, kreski nazwisk, na samym dole YOKOI."""
    im = KL.sklej(150, 200, [(KL.R(3, 3, 147, 197), (240, 230, 204), dict(edge=2)), (KL.R(3, 3, 147, 40), (92, 64, 48), dict(edge=1)), (KL.E(75, 10, 6, 6), (206, 60, 46))], seed)

    def rys(d):
        KL.napis(d, (75, 24), "PAYROLL", 24, (246, 236, 212), waga=900)
        for i in range(6):
            y = 58 + 18 * i
            d.line([(18, y), (92 - 9 * (i % 3), y)], fill=(120, 110, 100, 230), width=4)
            d.line([(108, y), (132, y)], fill=(120, 110, 100, 230), width=4)
        KL.napis(d, (56, 178), "YOKOI", 22, (176, 48, 38), waga=900)
    return KL.warstwa(im, rys)


@KL.klocek
def _stol_img(w=W_STOL, h=H_STOL, seed=5807):
    """Stół warsztatowy: gruby blat z nacięciami, nogi z belek, dolna półka z klockami."""
    parts = [(KL.R(22, 26, 50, h), KL.sh(STOL, 0.72), dict(edge=1)), (KL.R(w - 50, 26, w - 22, h), KL.sh(STOL, 0.72), dict(edge=1)), (KL.R(40, h - 44, w - 40, h - 32), KL.sh(STOL, 0.8), dict(edge=1)),
             (KL.R(80, h - 78, 150, h - 44), (196, 150, 96), dict(edge=1)), (KL.R(160, h - 66, 212, h - 44), (160, 84, 60), dict(edge=1)), (KL.R(300, h - 72, 384, h - 44), (110, 118, 126), dict(edge=1)),
             (KL.R(0, 0, w, 28), STOL, dict(edge=2, shade=0.1))]
    im = KL.sklej(w, h, parts, seed)
    return KL.warstwa(im, lambda d: [d.line([(x, 6), (x + 18, 9)], fill=(110, 74, 46, 200), width=2) for x in (40, 96, 210, 268, 350, 402)])


def stol_warsztatowy():
    return _stol_img(), {"blat": (0, W_STOL, 2)}


@KL.klocek
def stojak(seed=5809):
    """Stojak na trzy piłki (arkusz 200 × 46): listwa z trzema gniazdami na nóżkach."""
    k = (196, 148, 92)
    return KL.sklej(200, 46, [(KL.R(20, 18, 32, 46), KL.sh(k, 0.75), dict(edge=1)), (KL.R(168, 18, 180, 46), KL.sh(k, 0.75), dict(edge=1)),
                              (KL.P([(0, 8), (14, 8), (24, 18), (46, 18), (56, 8), (78, 8), (88, 18), (112, 18), (122, 8), (144, 8), (154, 18), (176, 18), (186, 8), (200, 8), (200, 30), (0, 30)]), k, dict(edge=2))], seed)


@KL.klocek
def puszka(przod=False, seed=5811):
    """Blaszana puszka (arkusz 70 × 66): cała albo sama przednia ścianka (piłka wpada między ścianki)."""
    b = (150, 160, 166)
    if przod:
        return KL.sklej(70, 66, [(KL.P([(3, 14), (67, 14), (62, 65), (8, 65)]), b, dict(edge=2, shade=0.2)), (KL.R(6, 30, 64, 44), (226, 176, 60), dict(edge=1))], seed)
    return KL.sklej(70, 66, [(KL.P([(3, 6), (67, 6), (62, 65), (8, 65)]), KL.sh(b, 0.55), dict(edge=2)), (KL.R(1, 2, 69, 10), KL.sh(b, 1.1), dict(edge=1))], seed)


@KL.klocek
def pudelko(seed=5813):
    """Pudełko zabawki ULTRA HAND (arkusz 420 × 230): własny krój, narysowane ramię z listewek i trzy piłki, bez logo."""
    w, h = 420, 230
    parts = [(KL.P([(0, 18), (26, 0), (w, 0), (w - 26, 18)]), (196, 120, 36), dict(edge=2)), (KL.R(0, 16, w - 24, h), (244, 184, 56), dict(edge=3)), (KL.P([(w - 24, 16), (w, 0), (w, h - 18), (w - 24, h)]), (178, 104, 30), dict(edge=2)),
             (KL.R(12, 30, w - 36, 122), (196, 52, 42), dict(edge=2))]
    for i in range(7):  # ramię na obrazku
        x = 24 + 34 * i
        parts += [(KL.L([(x, 154), (x + 34, 196)], 8), (140, 92, 50), dict(edge=1, cien=0.2)), (KL.L([(x, 196), (x + 34, 154)], 8), (250, 236, 206), dict(edge=1, cien=0.2))]
    parts += [(KL.L([(262, 160), (296, 150), (312, 162)], 9), (140, 92, 50), dict(edge=1)), (KL.L([(262, 190), (296, 200), (312, 188)], 9), (140, 92, 50), dict(edge=1)), (KL.E(322, 175, 17, 17), (206, 52, 44), dict(edge=1)),
              (KL.E(364, 200, 14, 14), (54, 108, 160), dict(edge=1)), (KL.E(364, 160, 14, 14), (84, 140, 82), dict(edge=1))]
    im = KL.sklej(w, h, parts, seed)

    def rys(d):
        cx = (w - 24) / 2
        KL.napis(d, (cx + 3, 80), "ULTRA HAND", 56, (110, 24, 22), waga=900)
        KL.napis(d, (cx, 76), "ULTRA HAND", 56, (255, 244, 214), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, lampa_=1.0, narzedzia=True, lista=True, tabliczka=True, kolysz=0.0, ton=(1.0, 1.0, 1.0), lista_xy=(856, 196), zimno=0.0):
    """Warsztat po godzinach: okienko w noc, deska z narzędziami, lista płac, stół pod bursztynową lampą, skrzynie w głębi."""
    W.okno(st, (78, 196, 218, 356), KL.okno(140, 160, KL.sh(SCIANA, 1.25), szpr=(2, 2)), KL.widok(230, 250, "dachy", "noc", seed=5815))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", DESKI, KL.sh(DESKI, 0.84), seed=5817))
    W.deko(st, "narzędzia", tablica_narzedzi(narzedzia), 560, 176, h=206, napisy=False)
    if tabliczka:
        W.deko(st, "MACHINE SHOP", KL.szyld(380, 56, "MACHINE SHOP", (58, 70, 74), (244, 226, 180), ramka=(176, 150, 96), seed=5819), 424, 112, h=44, napisy=False)
    if lista:
        W.deko(st, "lista PAYROLL", lista_plac(), lista_xy[0], lista_xy[1], h=164, rot=-1.5, napisy=False)
    W.deko(st, "regał z drewnem", KL.regal(250, 380, KL.sh(SCIANA, 0.9), polki=3, ksiazki=None, seed=5821)[0], 1160, 226, h=380, p=W.P_SC + 0.03, napisy=False)
    for x, y, a, b, k in ((1110, 334, 70, 40, (196, 150, 96)), (1190, 338, 56, 36, (150, 84, 58)), (1126, 452, 96, 44, (176, 132, 84)), (1206, 456, 44, 40, (92, 110, 120))):
        W.deko(st, f"skrzynka {x}", W.skrzynia(a * 2, b * 2, k, seed=5823 + x % 7), x, y - b + 8, h=b, p=W.P_SC + 0.034, napisy=False)
    W.deko(st, "beczka z listwami", W.skrzynia(150, 150, (150, 108, 70), seed=5829), 1330, 520, h=110, p=W.P_SC + 0.05, napisy=False)
    W.Z0.hang(st, KL.spr("lampa warsztatu", KL.lampa("klosz", (196, 116, 44), seed=5831)), X_LAMPA, -40, W.P_SC + 0.045, 1.0, t, 581, h=150, drop=200, sway=0.7, string=False, rot0=kolysz)
    if lampa_ > 0.01:
        st.put(KL.spr("snop lampy", KL.snop(620, 640, (255, 206, 120), gora=0.14)), X_LAMPA, 92, W.P_LALKI - 0.03, w=960, anchor=(0.5, 0.0), rot=kolysz * 0.7, mode="add", alpha=0.34 * lampa_, shadow=None)
        st.put(W.J.glow(), X_LAMPA, 116, W.P_SC + 0.046, w=300, anchor=(0.5, 0.5), mode="add", alpha=0.75 * lampa_, shadow=None, tint=BURSZTYN)
        st.put(KL.spr("plama lampy", KL.plama(700, 90, (255, 206, 120))), X_LAMPA, 676, P.droga + 0.004, w=1050, anchor=(0.5, 0.5), mode="add", alpha=0.4 * lampa_, shadow=None)
    W.mebel(st, t, "stół", "stol_warsztat", stol_warsztatowy(), X_STOL, H_STOL)
    W.rampa(st)


NIEB, ZOLTA, CZERW = (54, 112, 170), (232, 178, 52), (214, 52, 44)
R_P = 20  # promień piłki
G = 1700.0  # przyspieszenie w kadrze, px/s²
T_SPAD, V_PILKI = 3.34, 268.0


def czerwona(t, t_g):
    """Tor czerwonej piłki: gniazdo stojaka → blat → krawędź → podłoga → odbicie (łapana tuż przed drugim odbiciem)."""
    yb, yp = Y_BLAT - R_P + 2, W.STOPY - 14 - R_P
    x_brzeg = X_STOL + W_STOL / 2 + 4
    if t < t_g + 0.16:
        return 706.0, Y_BLAT - 43.0
    if t < T_SPAD:  # szarpnięty stojak wyrzuca ją na blat, toczy się coraz szybciej
        q = A.okno(t, t_g + 0.16, T_SPAD)
        x = 706 + (x_brzeg - 706) * (0.30 * q + 0.70 * q ** 2.4)
        spad = A.okno(t, t_g + 0.16, t_g + 0.42)
        return x, Y_BLAT - 43 + (yb - Y_BLAT + 43) * spad * spad - 16 * math.sin(math.pi * spad)
    dt = t - T_SPAD
    x = x_brzeg + V_PILKI * dt
    t1 = math.sqrt(2 * (yp - yb) / G)
    if dt < t1:
        return x, yb + G * dt * dt / 2
    v = 1.0 * G * t1
    d2 = dt - t1
    return x, yp - (v * d2 - G * d2 * d2 / 2)


def s_reka_nazwa(st, w, t, T):
    """PP, panorama: na stole stojak z trzema piłkami, Yokoi od pierwszej klatki wyciąga ku nim ramię; na „balls to grab”
    łapie pierwszą, a szarpnięty stojak gubi czerwoną, która ucieka ze stołu; na „heroic name” ramię goni ją przez cały
    warsztat; na „Ultra Hand” łapie ją tuż nad podłogą, a z sufitu zjeżdża pudełko z napisem ULTRA HAND."""
    t_g, t_h, t_u = sl("reka_nazwa", "balls"), sl("reka_nazwa", "heroic"), 4.5  # chwyt tuż przed „Ultra” (4,6 s)
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (600, 372)), (2.4, (610, 372)), (t_h, (650, 372)), (t_u, (760, 380)), (t_u + 0.9, (700, 372))), ruch_="dojazd", seed=580,
           wstrzas=[(t_g + 0.02, 5), (t_u + 0.01, 11)], wejscie=(-60, 0, 0.7))
    scena(st, w, t, kolysz=7 * A.puls(t, t_u, 0.05, 0.05, 1.0) * math.sin((t - t_u) * 9))
    u = K.uk(st, t)
    trz = A.puls(t, t_g, 0.03, 0.02, 0.35)
    W.rzecz(st, t, "stojak", stojak(), 640, Y_BLAT + 3, 46, W.P_PRZOD + 0.004, rot=2.4 * trz * math.sin((t - t_g) * 46), anchor=(0.5, 1.0))
    # czubek ramienia: sięga po niebieską, odkłada ją do puszki, goni czerwoną
    nieb0 = (574.0, Y_BLAT - 43.0)
    xb, yb = A.tor(t, (t_g + 0.1, 296.0), (t_g + 0.4, 288.0), (t_h - 0.1, 288.0), (t_h + 0.4, 298.0), (t_u + 0.1, 300.0), (t_u + 0.6, 288.0)), A.tor(t, (t_h, 498.0), (t_h + 0.4, 514.0), (t_u + 0.1, 514.0), (t_u + 0.6, 498.0))  # uchwyty przed Yokoiem
    pusz = (432.0, Y_BLAT)
    cz = czerwona(min(t, t_u), t_g)
    if t < t_h:
        cx, cy = A.tor(t, (-0.35, (384, 470)), (0.55, (486, 506)), (0.8, (468, 494)), (t_g - 0.06, (538, 514)), (t_g + 0.06, (538, 514)), (t_g + 0.36, (512, 452)), (2.5, (396, 446)), (2.72, (396, 446)), (t_h - 0.12, (372, 460)))
    else:
        q = A.okno(t, t_h - 0.12, t_u)
        e = q ** 1.15
        gon = czerwona(min(t + 0.02, t_u), t_g)
        ax, ay = 372, 460
        cx, cy = ax + (gon[0] - 34 - ax) * e, ay + (gon[1] - 8 - ay) * e
        if t >= t_u:  # podnosi zdobycz
            un = A.ruch(A.okno(t, t_u + 0.12, t_u + 0.75), 0.05, 0.08)
            cx, cy = cx - 60 * un, cy - 150 * un
            cy += 4 * math.sin(t * 13) * math.exp(-1.5 * (t - t_u))
    klik = 0.5 + 0.5 * math.cos((t - 0.1) * 11)
    otw = klik if t < t_g - 0.35 else A.tor(t, (t_g - 0.3, 1.0), (t_g - 0.03, 1.0), (t_g + 0.03, 0.32), (2.66, 0.32), (2.74, 1.0), (t_u - 0.05, 1.0), (t_u + 0.01, 0.32))
    pr = W.P_PRZOD + 0.02
    r = W.ramie(st, t, "ramię", xb, yb, (cx, cy), pr, n=12, dl=76, chwyt=otw)
    kx, ky = r["czubek"]
    # Yokoi trzyma oba uchwyty
    K.lalka(st, t, "yokoi", "yokoi_kombinezon", A.tor(t, (0, 214), (t_h, 214), (t_u, 222), (t_u + 0.6, 212)), h=312, flip=1.0, wejscie=False,
            lean=A.tor(t, (0.0, 3), (t_g, 5), (t_g + 0.3, -1), (2.5, 1), (t_h - 0.2, -1), (t_h + 0.3, 2), (t_u, 4), (t_u + 0.5, -1)), przod=r["dol"], tyl=r["gora"],
            mina=[(0.0, "neutral"), (t_g + 0.05, "radosc"), (2.55, "zdziwienie"), (t_u + 0.05, "radosc")], kiwa=A.tor(t, (0, 4), (2.4, 4), (T_SPAD, 10), (t_u, 14), (t_u + 0.6, -7)))
    # piłki
    zp = pr + 0.0008
    W.rzecz(st, t, "żółta piłka", W.pilka(22, ZOLTA), 640 + 1.5 * trz * math.sin(t * 50), Y_BLAT - 23 - 3 * trz, 2 * R_P, W.P_PRZOD + 0.0045, anchor=(0.5, 1.0))
    if t < t_g + 0.03:
        W.rzecz(st, t, "niebieska piłka", W.pilka(22, NIEB), nieb0[0], nieb0[1] + R_P, 2 * R_P, W.P_PRZOD + 0.0045, anchor=(0.5, 1.0))
    elif t < 2.72:
        W.rzecz(st, t, "niebieska piłka", W.pilka(22, NIEB), kx - 2, ky, 2 * R_P, zp, anchor=(0.5, 0.5), rot=r["kat"])
    else:
        dt = t - 2.72
        y1 = min(ky, 450) + G * dt * dt / 2 if dt < 0.33 else 1e9
        yk = Y_BLAT - 24
        W.rzecz(st, t, "niebieska piłka", W.pilka(22, NIEB), pusz[0], min(yk - (6 * math.exp(-7 * max(0, dt - 0.3)) * abs(math.sin(dt * 20))), y1), 2 * R_P, W.P_PRZOD + 0.0052, anchor=(0.5, 0.5))
    W.rzecz(st, t, "puszka", puszka(), pusz[0], Y_BLAT + 2, 60, W.P_PRZOD + 0.005)
    W.rzecz(st, t, "puszka przód", puszka(True), pusz[0], Y_BLAT + 2, 52, W.P_PRZOD + 0.0056)
    if t < t_u:
        obr = (cz[0] - 706) / R_P * 57.3
        W.rzecz(st, t, "czerwona piłka", W.pilka(22, CZERW), cz[0], cz[1] + (0 if t > t_g + 0.16 else -2 * trz), 2 * R_P, W.P_PRZOD + (0.0046 if t < T_SPAD else 0.018), anchor=(0.5, 0.5), rot=obr)
    else:
        W.rzecz(st, t, "czerwona piłka", W.pilka(22, CZERW), kx - 2, ky, 2 * R_P, zp, anchor=(0.5, 0.5), rot=20 + r["kat"])
        W.SW.iskry(st, t, t_u, cz[0], cz[1], p=pr + 0.01, seed=582, col=(1.0, 0.86, 0.4))
    if t > t_u + 0.18 and not getattr(st, "skrot", False):  # w zapowiedzi pudełka jeszcze nie ma
        spr = KL.spr("pudełko ULTRA HAND", pudelko(), rim=2)
        ph, hp = P.rekwizyty + 0.02, 196
        q = A.okno(t, t_u + 0.18, t_u + 0.68)
        x_, y_ = W.SW._w_kadrze(st, 640, 84, ph, spr.w * hp / spr.h, wys=hp, m=8)
        W.SW.zawies(st, spr, x_, y_, ph, q, t, 98, "ULTRA HAND", drop=430, sway=1.0, h=hp, shadow=(6, 9, 10, 0.45), blur=0)
    u.widac("ramię", 0.35)
    W.swiatlo(st, w, t, dim=1.03, extra=(1.0, 1.01, 0.99))  # jaśniej i chłodniej niż gabinet tuż przed cięciem


# ---------- akt 1: przez strop do warsztatu ----------

_GAB = {}


def gabinet_nad_nami():
    """Ostatnia klatka plan_upadek (gabinet po zgaszeniu lampy) jako obraz piętra wyżej: kamera zjeżdża z niej przez strop."""
    if "im" not in _GAB:
        import gabinet
        from papier import Stage
        i = next(n for n, u in enumerate(W.ujecia()) if u[2] == "plan_upadek")
        T = _dlugosc("plan_upadek")
        st = Stage(T - 0.05, seed=i)
        K.uk(st, T - 0.05)
        st.void = None
        gabinet.s_plan_upadek(st, _stan(i), T - 0.05, T)
        im = st.render(post=False)
        from PIL import Image
        import numpy as np
        if not isinstance(im, Image.Image):
            im = Image.fromarray(np.asarray(im).astype("uint8"))
        _GAB["im"] = im.convert("RGBA")
    return _GAB["im"]


def _dlugosc(klucz):
    import render
    i = render.KOL.index(klucz)
    return render.SCENES[i][1] - render.SCENES[i][0]


def _stan(i):
    import render
    return render.swiat.stan(i)


@KL.klocek
def strop(seed=5841):
    """Przekrój stropu (2400 × 110): deski podłogi u góry, belki, tynk sufitu na dole."""
    parts = [(KL.R(0, 0, 2400, 22), (118, 74, 48), dict(edge=2)), (KL.R(0, 22, 2400, 96), (52, 36, 32), dict(cien=0))]
    for x in range(60, 2400, 190):
        parts.append((KL.R(x, 20, x + 56, 98), (146, 100, 64), dict(edge=2, shade=0.1)))
    parts.append((KL.R(0, 94, 2400, 110), KL.sh(SCIANA, 1.1), dict(edge=2)))
    return KL.sklej(2400, 110, parts, seed)


@KL.klocek
def listewka(k=(206, 160, 100), dl=170, seed=5843):
    """Zwykła listewka z dziurkami na końcach i w środku (dl × 20)."""
    im = KL.sklej(dl, 20, [(KL.R(1, 2, dl - 1, 18), k, dict(edge=1, shade=0.1))], seed)
    return KL.warstwa(im, lambda d: [d.ellipse([x - 4, 6, x + 4, 14], fill=(82, 60, 44, 255)) for x in (10, dl / 2, dl - 10)])


@KL.klocek
def sruba(seed=5845):
    im = KL.sklej(24, 24, [(KL.E(12, 12, 10, 10), (196, 200, 206), dict(edge=1, shade=0.2))], seed)
    return KL.warstwa(im, lambda d: d.line([(5, 12), (19, 12)], fill=(70, 70, 76, 255), width=4))


def s_plan_zasiew(st, w, t, T):
    """D, najazd: z ciemnego gabinetu kamera zjeżdża przez strop piętro niżej, gdzie tli się bursztynowa lampa; na „carry those sketches” światło
    wydobywa Yokoia w kombinezonie nad stołem: szlifuje listewkę; na „payroll” na ścianie lista PAYROLL z nazwiskiem YOKOI na samym dole;
    na „time to kill” skręca śrubką dwie listewki na krzyż i rozchyla je jak nożyce."""
    t_c, t_p, t_k = sl("plan_zasiew", "carry"), sl("plan_zasiew", "payroll"), sl("plan_zasiew", "time")
    Y0, X_YO = -484, 560
    zj = 1 - (1 - A.okno(t, 0.0, 1.15)) ** 2.2
    A.kadr(st, t, T, "PO", na=(640, 360), ruch_="stoi", seed=584)
    cel = A.tor(t, (1.15, (590, 474)), (t_p - 0.45, (584, 474)), (t_p + 0.05, (690, 408)), (t_k + 0.05, (690, 408)), (t_k + 0.6, (574, 486)), (T, (568, 490)))
    cx, cy = (640 + (cel[0] - 640) * zj, Y0 + (cel[1] - Y0) * zj)
    c = st.cam
    pf = W.P_LALKI
    m = 1.0 + (A.tor(t, (0.3, 0.0), (1.3, 0.86), (t_p - 0.45, 0.94), (t_p + 0.05, 0.66), (t_k + 0.05, 0.66), (t_k + 0.6, 1.24), (T, 1.44)))
    st.cam = W.Cam(x=cx + 1.2 * math.sin(t * 1.1), y=cy, m=m, pf=pf, truck=c.truck)
    lam = 0.34 + 0.66 * A.gladko(A.okno(t, t_c - 0.15, t_c + 0.25))
    lam *= 1 + 0.04 * math.sin(t * 9)
    scena(st, w, t, lampa_=lam, kolysz=1.5 * math.sin(t * 2.1), lista_xy=(770, 262), tabliczka=False)
    if t < 1.3:  # piętro wyżej: gabinet i strop
        img = gabinet_nad_nami()
        st.put(KL.spr("ściana piętra", W.arkusz(300, 90, [(KL.R(0, 0, 300, 90), (34, 30, 44), dict(cien=0, kind="gladki"))], 5847), rim=0, crop=False, pad=0), 640, -130, pf - 0.004, w=2800, anchor=(0.5, 1.0), shadow=None)
        st.put(KL.spr("gabinet nad nami", img, rim=0, crop=False, pad=0), 640, Y0, pf - 0.003, w=1284, anchor=(0.5, 0.5), shadow=None, blur=0, tint=(0.66, 0.66, 0.84))
        st.put(KL.spr("strop", strop(), rim=0), 640, -136, pf - 0.002, w=2400, anchor=(0.5, 0.0), shadow=(0, 6, 10, 0.5))
    u = K.uk(st, t)
    if t_p < t < t_k:
        u.napis("lista PAYROLL", (0.14, 0.82, 0.62, 0.96), "YOKOI", oprocz=("yokoi",))
    C = (X_YO + 14, 520)  # środek listewek nad blatem
    LA = 128
    f = 0.5 - 0.5 * math.cos(math.pi * 2 * (t - t_k - 0.95) / 0.95) if t > t_k + 0.95 else 0.0
    szl = t < t_p - 0.15  # szlifuje
    ka = 6 if szl else A.tor(t, (t_p - 0.15, 6), (t_k, 24), (t_k + 0.95, 24), (t_k + 1.0, 24)) + 27 * f
    ps = W.P_PRZOD + 0.012
    ra = math.radians(ka)
    kon = lambda s, k: (C[0] + s * LA / 2 * math.cos(k * ra), C[1] + s * LA / 2 * math.sin(k * ra))  # noqa: E731
    wj = A.gladko(A.okno(t, t_k - 0.55, t_k - 0.15))  # druga listewka
    suw = 34 * math.sin(t * 7.2)
    if szl:
        przod = (C[0] + 14 + suw, C[1] + 0.105 * (14 + suw) - 10)
        tyl = (C[0] - 52, C[1] - 4)
    else:
        dr2 = W.mix((C[0] + 96, Y_BLAT - 6), kon(1, -1), wj)  # po drugą listewkę leżącą na blacie i na krzyż
        krec = (C[0] + 2 + 5 * math.cos(t * 13), C[1] - 6 + 4 * math.sin(t * 13))
        kr = A.gladko(A.okno(t, t_k - 0.1, t_k + 0.1)) * (1 - A.gladko(A.okno(t, t_k + 0.75, t_k + 0.95)))
        baza = W.mix((C[0] + 48, C[1] - 6), dr2, A.gladko(A.okno(t, t_p - 0.15, t_k - 0.6)))
        przod = W.mix(baza, krec, kr)
        tyl = kon(-1, 1) if t > t_k + 0.9 else W.mix((C[0] - 52, C[1] - 4), kon(-1, 1), A.gladko(A.okno(t, t_p - 0.1, t_k)))
        if t > t_k + 0.95:
            przod = kon(1, 1)
            tyl = kon(-1, 1)
            # trzyma dolne końce obu listewek i rozchyla je jak nożyce
            przod, tyl = kon(1, 1), kon(-1, -1)
    K.lalka(st, t, "yokoi", "yokoi_kombinezon", X_YO, h=312, flip=1.0, wejscie=False, przod=W.dosieg(przod), tyl=W.dosieg(tyl, "tyl"), lean=A.tor(t, (0, 4), (t_p, 4), (t_p + 0.3, 1), (t_k, 5), (T, 3)) + (0.02 * suw if szl else 0),
            mina=[(0.0, "neutral"), (t_k + 1.0, "radosc")], kiwa=A.tor(t, (0, 12), (t_p - 0.2, 12), (t_p + 0.15, -5), (t_k - 0.3, -3), (t_k, 13), (t_k + 1.2, 6), (T, 8)))
    if szl:
        W.rzecz(st, t, "papier ścierny", W.arkusz(40, 26, [(KL.R(1, 1, 39, 25), (150, 90, 58), dict(edge=1)), (KL.R(3, 17, 37, 25), (96, 66, 52))], 5849), C[0] + 14 + suw, C[1] + 0.105 * (14 + suw) - 2, 16, ps + 0.001, anchor=(0.5, 0.8), rot=6)
        for i in range(5):  # pył z listewki
            q = (t * 1.6 + i / 5) % 1
            st.put(KL.spr("trocina", W.arkusz(8, 8, [(KL.E(4, 4, 3, 3), (240, 206, 150), dict(cien=0))], 5851)), C[0] - 30 + 24 * i + 10 * math.sin(i * 5 + t), C[1] + 10 + 36 * q, ps + 0.002, h=5, anchor=(0.5, 0.5), alpha=0.9 * (1 - q), shadow=None)
    W.rzecz(st, t, "listewka", listewka(), C[0], C[1], 15, ps, anchor=(0.5, 0.5), rot=ka)
    # druga listewka: leży na blacie, potem na krzyż
    x2, y2 = W.mix((C[0] + 130, Y_BLAT - 5), C, wj)
    W.rzecz(st, t, "druga listewka", listewka((232, 196, 136), seed=5844), x2, y2, 15, ps + 0.0006, anchor=(0.5, 0.5), rot=2 * (1 - wj) - ka * wj)
    if t > t_k - 0.12:
        W.rzecz(st, t, "śrubka", sruba(), C[0], C[1] - 26 * (1 - A.okno(t, t_k - 0.12, t_k + 0.02)), 15, ps + 0.0012, anchor=(0.5, 0.5), rot=700 * A.okno(t, t_k, t_k + 0.75) + ka * 0.3)
        if t > t_k + 0.8:
            W.SW.iskry(st, t, t_k + 0.8, C[0], C[1], p=ps + 0.002, seed=586, col=(1.0, 0.86, 0.5))
    W.swiatlo(st, w, t, dim=0.62 + 0.4 * lam, extra=(1.05, 0.98, 0.9))


@KL.klocek
def tabliczka_ms(seed=5819):
    return KL.szyld(380, 56, "MACHINE SHOP", (58, 70, 74), (244, 226, 180), ramka=(176, 150, 96), seed=seed)


@KL.klocek
def taboret(seed=5853):
    k = (150, 104, 66)
    return KL.sklej(90, 118, [(KL.P([(18, 14), (30, 14), (18, 118), (6, 118)]), KL.sh(k, 0.75), dict(edge=1)), (KL.P([(60, 14), (72, 14), (84, 118), (72, 118)]), KL.sh(k, 0.75), dict(edge=1)), (KL.R(14, 66, 76, 76), KL.sh(k, 0.85), dict(edge=1)), (KL.R(2, 0, 88, 18), k, dict(edge=2))], seed)


def s_reka_warsztat(st, w, t, T):
    """PŚ, najazd: po godzinach Yokoi wchodzi z lewej w smugę bursztynowej lampy i ogląda się przez ramię; na „machine shop” mija tabliczkę MACHINE
    SHOP i siada przy stole; na „built himself” dokłada do konstrukcji kolejną listewkę; na „toy” konstrukcja rozciąga się harmonijką
    przez cały stół i wraca."""
    t_m, t_b, t_y = sl("reka_warsztat", "machine"), sl("reka_warsztat", "built"), sl("reka_warsztat", "toy")
    X_S = 296
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (300, 392)), (t_m - 0.2, (430, 386)), (t_b, (500, 440)), (t_y, (530, 456)), (T, (530, 456))), ruch_="stoi", seed=588, wejscie=(-70, 0, 0.8), wstrzas=[(t_y + 0.16, 4)])
    W.zbliz(st, A.tor(t, (0.0, 0.96), (t_m, 0.96), (t_b, 1.24), (T, 1.34)))
    scena(st, w, t, lampa_=1 + 0.03 * math.sin(t * 9), kolysz=1.2 * math.sin(t * 2.0) + 2 * math.sin(t * 5) * A.puls(t, t_m + 0.3, 0.1, 0.2, 0.7), lista=True)
    u = K.uk(st, t)
    if t_m - 1.0 < t < t_b:
        u.napis("MACHINE SHOP", (0.08, 0.2, 0.92, 0.8), "MACHINE SHOP", oprocz=("yokoi",))
    W.rzecz(st, t, "taboret", taboret(), X_S, W.STOPY + 2, 112, W.P_LALKI - 0.006)
    # wejście: szybko, stop, oglądanie się, na palcach do stołu
    x = A.tor(t, (-0.5, -70), (0.75, 128), (1.75, 128), (t_m + 0.12, X_S))
    vx = (A.tor(t + 0.04, (-0.5, -70), (0.75, 128), (1.75, 128), (t_m + 0.12, X_S)) - x) / 0.04
    fl = 1.0
    if t > 0.75:
        fl = A.zwrot(t, 0.78, 1.0, -1.0) if t < 1.4 else A.zwrot(t, 1.42, -1.0, 1.0)
    siada = A.gladko(A.okno(t, t_m + 0.12, t_m + 0.42))
    ys = W.y_siedzi("yokoi_kombinezon", 312, W.STOPY - 106)
    kw = dict(y=W.STOPY + (ys - W.STOPY) * siada, siedzi=siada > 0.5, nogi=W.STOPY if siada > 0.5 else None)
    # konstrukcja: 5 krzyżaków, na „built” szósty; na „toy” rozciąga się przez stół i wraca
    n = 5
    x0, yk = 400, Y_BLAT - 24
    zlo = 84
    tn = A.tor(t, (t_y - 0.12, 0.0), (t_y + 0.16, 1.0), (t_y + 0.3, 0.94), (T - 0.12, 0.12))
    szer = zlo + (330 - zlo) * tn
    dolk = A.gladko(A.okno(t, t_b - 0.35, t_b + 0.02))
    n = 6 if t > t_b + 0.02 else 5
    if t > t_y - 0.12:
        n = 6
    pr_ = W.P_PRZOD + 0.012
    r_ = harmonijka(st, t, "konstrukcja", x0, yk, szer * n / 6, pr_, n=n, dl=62)
    if t_b - 0.45 < t < t_b + 0.02:  # szósty krzyżak w dłoni
        kx, ky = W.mix((x0 + 10, Y_BLAT - 60), (x0 + szer * 5 / 6 + 7, yk), dolk)
        for s in (-1, 1):
            W.rzecz(st, t, f"nowa listewka {s}", W._listewka(62, ((232, 196, 136), (176, 122, 70))[s > 0]), kx, ky, 14, pr_ + 0.002 + 0.0003 * s, anchor=(0.5, 0.5), rot=s * 78)
    if t < t_m + 0.4:
        przod, tyl = (18 * math.sin(t * 7.5) if abs(vx) > 8 else 10), (-18 * math.sin(t * 7.5) if abs(vx) > 8 else 6)
        if 0.75 < t < 1.75:
            przod = 34
    else:
        if t < t_b - 0.45:
            przod = A.siega((x0 + 8 + 4 * math.sin(t * 11), yk - 20), t, t_m + 0.4, t_m + 0.7)
        elif t < t_b + 0.1:
            przod = W.dosieg(W.mix((x0 + 10, Y_BLAT - 62), (x0 + szer * 5 / 6 - 4, yk - 14), dolk))
        else:
            przod = W.dosieg(W.mix((x0 + 60, yk - 16), r_["gora"], A.gladko(A.okno(t, t_b + 0.1, t_b + 0.5))))
        tyl = W.dosieg(A.siega(r_["dol"], t, t_m + 0.4, t_m + 0.75, reka="tyl"), "tyl")
    K.lalka(st, t, "yokoi", "yokoi_kombinezon", x, h=312, flip=fl, wejscie=False, hop=6 if abs(vx) > 8 else 0, przod=przod, tyl=tyl, lean=A.tor(t, (0, -5), (0.7, 0), (t_m + 0.5, 0), (t_b - 0.3, 6), (t_y, 8), (t_y + 0.2, 1), (T, 5)),
            mina=[(0.0, "neutral"), (0.85, "strach"), (1.7, "neutral"), (t_y + 0.05, "radosc")], kiwa=A.tor(t, (0, 5), (0.8, -4), (1.4, -4), (t_m + 0.6, 10), (t_y, 10), (t_y + 0.2, -6), (T, 2)), **kw)
    if tn > 0.9:
        W.SW.iskry(st, t, t_y + 0.14, x0 + 330, yk, p=pr_ + 0.004, seed=589, col=(1.0, 0.86, 0.5))
    W.swiatlo(st, w, t, dim=0.96, extra=(1.05, 0.97, 0.88))


def harmonijka(st, t, nazwa, x, y, szer, p, n=6, dl=62):
    """Sama konstrukcja z listewek, jeszcze bez chwytaka: n krzyżaków od (x, y) w prawo na szerokość szer."""
    c = min(szer / n, dl * 0.985)
    h = math.sqrt(max(dl * dl - c * c, 36.0))
    al = math.degrees(math.atan2(h, c))
    u = K.uk(st, t)
    for i in range(n):
        for s, kol, dz in ((1, (176, 122, 70), 0.0), (-1, (232, 196, 136), 0.0006)):
            u.put(nazwa, KL.spr(f"listewka konstrukcji {s}", W._listewka(dl, kol)), x + (i + 0.5) * c, y, p + dz, "rzecz", w=dl + 14, anchor=(0.5, 0.5), rot=s * al, shadow=(2, 4, 4, 0.3) if s < 0 else None)
    return {"gora": (x, y - h / 2), "dol": (x, y + h / 2), "koniec": (x + n * c, y)}


# ---------- 1997: ten sam stół, pusty ----------

def s_yo_stol(st, w, t, T):
    """D, scena poważna: pusty stół warsztatu, w świetle jednej lampy opada kurz; na „fix machines” światło mija starą oliwiarkę; na „leave behind”
    zatrzymuje się na złożonym ramieniu z listewek, jego własnym egzemplarzu; na końcu lampa powoli przygasa."""
    t_f, t_l = sl("yo_stol", "fix"), sl("yo_stol", "leave")
    zg = A.gladko(A.okno(t, t_l + 0.75, T - 0.1))
    X_OL, X_RA = 452, 664
    xs = A.tor(t, (0.0, 372), (t_f + 0.1, X_OL), (t_f + 0.7, X_OL + 16), (t_l, X_RA), (T, X_RA))  # dokąd świeci
    A.kadr(st, t, T, "Z", na=A.tor(t, (0.0, (470, 500)), (t_f, (490, 508)), (t_l + 0.1, (612, 512)), (T, (636, 514))), ruch_="stoi", seed=592, wejscie=(-150, -50, 1.0))
    W.zbliz(st, A.tor(t, (0.0, 0.94), (t_f, 1.02), (t_l, 1.2), (T, 1.36)))
    zimno = (0.80, 0.86, 1.0)
    jas = 1 - 0.72 * zg
    scena(st, w, t, lampa_=0.0, narzedzia=False, lista=False, tabliczka=False)
    kat = math.degrees(math.atan2(X_LAMPA - xs, 470))
    st.put(KL.spr("snop zimny", KL.snop(420, 640, (226, 228, 232), gora=0.12)), X_LAMPA, 96, W.P_PRZOD + 0.02, w=430, anchor=(0.5, 0.0), rot=kat, mode="add", alpha=0.42 * jas, shadow=None)
    st.put(W.J.glow(), X_LAMPA, 116, W.P_SC + 0.046, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.6 * jas, shadow=None, tint=(1.0, 0.92, 0.76))
    st.put(KL.spr("plama zimna", KL.plama(420, 90, (240, 232, 214))), xs, Y_BLAT + 8, W.P_PRZOD + 0.0035, w=330, anchor=(0.5, 0.5), mode="add", alpha=0.6 * jas, shadow=None)
    # kurz w świetle: gęsty, opada wolno
    for i in range(46):
        r = W.SW._rnd
        q = (t * (0.05 + 0.05 * r(i)) + r(i * 7 + 3)) % 1.0
        x = xs - 130 + 260 * r(i * 3 + 1) + 14 * math.sin(t * 0.8 + i)
        y = 300 + 262 * q
        st.put(KL.spr("pyłek", W.arkusz(10, 10, [(KL.E(5, 5, 4, 4), (255, 248, 230), dict(cien=0))], 5861)), x, y, W.P_PRZOD + 0.021, h=2.4 + 3.4 * r(i * 5), anchor=(0.5, 0.5), alpha=0.75 * jas * math.sin(math.pi * q), shadow=None)
    W.rzecz(st, t, "oliwiarka", W.oliwiarka(), X_OL, Y_BLAT + 5, 58, W.P_PRZOD + 0.005)
    W.ramie(st, t, "ramię", X_RA - 40, Y_BLAT - 26, (X_RA + 24, Y_BLAT - 26), W.P_PRZOD + 0.006, n=8, dl=52, chwyt=0.5)
    st.put(KL.spr("dal", KL.plama(700, 500, (10, 12, 20))), 640, 300, W.P_SC + 0.05, w=100, anchor=(0.5, 0.5), alpha=0.0, shadow=None)
    W.swiatlo(st, w, t, dim=0.76 * (1 - 0.5 * zg), extra=(0.72, 0.9, 1.2))
