"""Miejsce: kąt narzędziowy w fabryce kart po godzinach (PLAN_MIEJSC: warsztat; 1965–66, 1997).

Znak rozpoznawczy: składane ramię z listewek na stole pod jedną bursztynową lampą. Paleta: bursztyn lampy, brąz desek;
w 1997 (yo_stol) ten sam stół w zimnej szarości, puste haki.
Ujęcia: reka_nazwa (PP: ramię łapie piłkę, goni drugą przez cały warsztat; zjeżdża pudełko ULTRA HAND); zapowiedź zap_2.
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


def scena(st, w, t, lampa_=1.0, narzedzia=True, lista=True, tabliczka=True, kolysz=0.0, ton=(1.0, 1.0, 1.0)):
    """Warsztat po godzinach: okienko w noc, deska z narzędziami, lista płac, stół pod bursztynową lampą, skrzynie w głębi."""
    W.okno(st, (78, 196, 218, 356), KL.okno(140, 160, KL.sh(SCIANA, 1.25), szpr=(2, 2)), KL.widok(230, 250, "dachy", "noc", seed=5815))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "deski", DESKI, KL.sh(DESKI, 0.84), seed=5817))
    W.deko(st, "narzędzia", tablica_narzedzi(narzedzia), 560, 176, h=206, napisy=False)
    if tabliczka:
        W.deko(st, "MACHINE SHOP", KL.szyld(380, 56, "MACHINE SHOP", (58, 70, 74), (244, 226, 180), ramka=(176, 150, 96), seed=5819), 424, 112, h=44, napisy=False)
    if lista:
        W.deko(st, "lista PAYROLL", lista_plac(), 856, 196, h=164, rot=-1.5, napisy=False)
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
    W.swiatlo(st, w, t, dim=0.99, extra=(1.05, 0.98, 0.9))
