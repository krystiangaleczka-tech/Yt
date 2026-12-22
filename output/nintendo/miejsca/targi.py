"""Miejsce: hala targowa (PLAN_MIEJSC: targi, dwa ujęcia: 1989 i 1995).

Znak rozpoznawczy: czarne zasłony i dwa jasne stojaki w snopach światła. 1989: chłodna szarość z lewej, tęcza z prawej.
1995: ta sama hala, na tych samych stojakach czerwone gogle, wszystko w czerwieni i czerni.
Ujęcia: gb_szary (PŚ, tłum odwraca się do tęczy), vb_klapa (PP, tłum wychodzi, czerwień zostaje na Yokoiu).
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "targi"
ZASLONA = (46, 48, 62)
X_S, X_T, H_ST = 432, 868, 176  # stojak szary, stojak tęczowy (1995: oba z goglami)
Y_ST = W.STOPY + 6
Y_BLAT = Y_ST - H_ST + 8
P_ST = W.P_PRZOD


@KL.klocek
def zaslony(k=ZASLONA, seed=8101):
    """Ściana z ciężkich zasłon (1500 × 640): pionowe fałdy, u góry szyna kratownicy."""
    parts = [(KL.R(0, 0, 1500, 640), k, dict(kind="gladki", cien=0))]
    for i in range(25):
        x = 60 * i
        parts.append((KL.P([(x, 40), (x + 34, 40), (x + 40, 640), (x - 4, 640)]), KL.sh(k, 1.22 if i % 2 else 1.1), dict(edge=0, shade=0.12)))
    parts += [(KL.R(0, 0, 1500, 16), (150, 154, 166), dict(edge=1)), (KL.R(0, 44, 1500, 60), (150, 154, 166), dict(edge=1))]
    parts += [(KL.L([(50 * i, 16), (50 * i + 25, 44), (50 * i + 50, 16)], 6), (134, 138, 150)) for i in range(30)]
    return KL.sklej(1500, 640, parts, seed)


@KL.klocek
def reflektor(seed=8103):
    return KL.sklej(90, 100, [(KL.R(40, 0, 50, 34), (120, 122, 132), dict(edge=1)), (KL.P([(24, 30), (66, 30), (80, 90), (10, 90)]), (70, 72, 84), dict(edge=2)), (KL.E(45, 90, 34, 8), (255, 246, 214), dict(edge=1))], seed)


@KL.klocek
def stojak(k=(214, 216, 222), seed=8105):
    """Stojak wystawowy (190 × 230): słupek z płytą, front bez napisu, cokół."""
    return KL.sklej(190, 230, [(KL.R(30, 20, 160, 224), k, dict(edge=2, shade=0.14)), (KL.R(44, 42, 146, 204), KL.sh(k, 0.88), dict(edge=1)), (KL.R(10, 4, 180, 24), KL.sh(k, 1.1), dict(edge=2)), (KL.R(18, 212, 172, 230), KL.sh(k, 0.75), dict(edge=2))], seed)


@KL.klocek
def rywal_tyl(seed=8107):
    """Rywal od tyłu (209 × 110): czarna obudowa, kratka wentylacyjna, dwie klapki; bez napisów."""
    return KL.sklej(209, 110, [(KL.M(KL.R(12, 2, 197, 108), KL.E(20, 55, 18, 50), KL.E(189, 55, 18, 50)), (54, 54, 66), dict(edge=2, shade=0.15)), *[(KL.R(76, 20 + 11 * i, 134, 25 + 11 * i), (26, 26, 34), dict(cien=0)) for i in range(5)], (KL.R(26, 28, 62, 84), (68, 68, 82), dict(edge=1)), (KL.R(148, 28, 184, 84), (68, 68, 82), dict(edge=1))], seed)


@KL.klocek
def gogle(seed=8109):
    """Czerwone gogle na dwójnogu, z boku-tyłu (200 × 190): wizjer z czarną gumą, dwie nóżki; bez napisów."""
    c, cz = (206, 40, 44), (34, 28, 34)
    return KL.sklej(200, 190, [(KL.L([(96, 96), (52, 184)], 9), cz, dict(edge=1)), (KL.L([(104, 96), (150, 184)], 9), cz, dict(edge=1)), (KL.R(36, 178, 166, 188), cz, dict(edge=1)), (KL.P([(26, 20), (174, 20), (190, 46), (186, 94), (150, 108), (50, 108), (14, 94), (10, 46)]), c, dict(edge=3, shade=0.18)),
                               (KL.P([(40, 8), (160, 8), (174, 30), (26, 30)]), cz, dict(edge=2)), (KL.R(60, 52, 140, 84), KL.sh(c, 0.7), dict(edge=1)), *[(KL.R(70, 58 + 9 * i, 130, 62 + 9 * i), KL.sh(c, 0.45), dict(cien=0)) for i in range(3)]], seed)


def scena(st, w, t, rok=1989, moc=(1.0, 1.0)):
    """Hala: zasłony, kratownica z dwoma reflektorami, wykładzina, sznur na słupkach w głębi, dwa stojaki. moc — jasność obu snopów."""
    cz = rok == 1995
    st.put(KL.spr("zasłony", zaslony(ZASLONA if not cz else (44, 28, 36)), rim=0, crop=False, pad=0), 640, -30, W.P_SC, w=1900, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("wykładzina", KL.podloga(2200, 260, "wykladzina", (86, 90, 108) if not cz else (76, 40, 46), seed=8111), rim=0, crop=False, pad=0), 640, W.POD_Y, P.droga, w=2400, anchor=(0.5, 0.0), shadow=None)
    for i, x in enumerate((140, 390, 640, 890, 1140)):
        W.deko(st, f"słupek {i}", W.arkusz(40, 150, [(KL.E(20, 142, 18, 7), (190, 194, 204), dict(edge=1)), (KL.R(16, 20, 24, 142), (190, 194, 204), dict(edge=1)), (KL.E(20, 14, 10, 10), (214, 218, 226), dict(edge=1))], 8113), x, W.POD_Y + 22, h=120, p=0.67, anchor=(0.5, 1.0), napisy=False)
    for i in range(4):
        W.kabel(st, [(140 + 250 * i, W.POD_Y - 84), (390 + 250 * i, W.POD_Y - 84)], 0.671, width=8, color=(120, 40, 54), zwis=22)
    for i, x in enumerate((X_S, X_T)):
        W.deko(st, f"reflektor {i}", reflektor(), x, 28, h=86, p=0.62, napisy=False)
        k = (226, 236, 255) if not cz else (255, 120, 110)
        st.put(KL.spr(f"snop {i} {rok}", KL.snop(340, 560, k)), x, 104, 0.625, h=590, anchor=(0.5, 0.0), mode="add", alpha=0.34 * moc[i], shadow=None)
        st.put(KL.spr(f"plama {rok}", KL.plama(460, 90, k)), x, 690, 0.80, w=430, anchor=(0.5, 0.5), mode="add", alpha=0.4 * moc[i], shadow=None)
        W.rzecz(st, t, f"stojak {i}", stojak() if not cz else stojak((90, 74, 84), 8106), x, Y_ST, H_ST, P_ST)
    W.rampa(st)


def tecza_swiatlo(st, t, x, y, k):
    """Sześć pasów tęczy, wachlarzem w górę i na boki z ekranu rywala (ekran patrzy na gapiów, my widzimy blask)."""
    if k <= 0:
        return
    for i, c in enumerate(W.TECZA):
        kat = -62 + 25 * i + 5 * math.sin(t * 2.2 + i)
        st.put(KL.spr(f"promień {i}", KL.snop(150, 460, c, gora=0.06, seed=8121 + i)), x, y, W.P_LALKI - 0.03, h=430 * k, anchor=(0.5, 0.0), rot=180 + kat, mode="add", alpha=0.85 * k * (0.9 + 0.1 * math.sin(t * 9 + i)), shadow=None)
        st.put(W.J.glow(), x - 150 + 60 * i, y - 110, W.P_LALKI + 0.012, w=210, anchor=(0.5, 0.5), mode="add", alpha=0.26 * k, shadow=None, tint=tuple(v / 255 for v in c))


def s_gb_szary(st, w, t, T):
    """PŚ, najazd: na dwa stojaki zjeżdżają na nitkach dwa urządzenia tyłem do nas, gapie patrzą; na „Game Boy” zawieszka GAME BOY, 1989;
    na „grey” szara poświata kładzie się na twarze; na „rival” z drugiego bije tęcza; na „colour” gapie przebiegają do tęczy, przy szarym
    zostaje sam Yokoi."""
    t_g, t_s, t_r, t_c = sl("gb_szary", "Game"), sl("gb_szary", "grey"), sl("gb_szary", "rival"), sl("gb_szary", "colour")
    A.kadr(st, t, T, "PS", na=A.tor(t, (0.0, (610, 440)), (t_g, (600, 446)), (t_s - 0.1, (520, 458)), (t_s + 0.3, (490, 462)), (t_r - 0.05, (500, 462)), (t_r + 0.35, (640, 450)), (T, (650, 446))), ruch_="stoi", seed=571, wejscie=(-60, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 0.92), (t_g, 0.96), (t_s - 0.1, 1.0), (t_s + 0.3, 1.24), (t_r - 0.05, 1.26), (t_r + 0.35, 0.96), (T, 1.0)))
    sz = A.gladko(A.okno(t, t_s - 0.08, t_s + 0.14)) * (1 - 0.35 * A.okno(t, t_r, t_r + 0.4))
    te = A.ruch(A.okno(t, t_r - 0.02, t_r + 0.3), 0.0, 0.08)
    scena(st, w, t, 1989, (0.7 + 0.5 * sz, 0.7 + 0.5 * te))
    # urządzenia zjeżdżają na nitkach, szare pierwsze
    for i, (x, img, h, t0) in enumerate(((X_S, W.szary_klocek(150, tyl=True), 96, -0.3), (X_T, rywal_tyl(), 74, 0.1))):
        k = A.ruch(A.okno(t, t0, t0 + 0.75), 0.0, 0.03)
        y = Y_BLAT - 470 * (1 - k)
        for s_ in (-1, 1):
            nit = A.okno(t, t0 + 1.0, t0 + 1.35)  # nitki odjeżdżają w górę
            if nit < 1:
                st.line([(x + 18 * s_, -300), (x + 18 * s_, y - h + 6 - 520 * nit)], P_ST + 0.003, width=2, color=(226, 224, 214), alpha=0.85)
        W.rzecz(st, t, ("szary klocek", "rywal")[i], img, x, y, h, P_ST + 0.004, rot=5 * math.sin(t * 9) * (1 - k))
    if sz > 0:  # szara poświata: wyprane twarze
        st.put(W.J.glow(), X_S, 470, W.P_LALKI + 0.012, w=560, anchor=(0.5, 0.5), mode="add", alpha=0.34 * sz * (0.94 + 0.06 * math.sin(t * 17)), shadow=None, tint=(0.82, 0.92, 0.86))
    tecza_swiatlo(st, t, X_T, Y_BLAT - 60, te)
    # gapie: dwoje dzieci i dwoje dorosłych; do tęczy ruszają po kolei
    szary = tuple(1 - 0.16 * sz * q for q in (1.0, 0.4, 0.8))
    G = (("tata", 560, 990, 316, -1.0, -1.0, 0.02, "w"), ("dziecko_4", 640, 694, 262, -1.0, 1.0, -0.16, "s"), ("dziewczyna", 726, 752, 300, -1.0, 1.0, -0.30, "s"), ("chlopak", 214, 1082, 308, 1.0, -1.0, 0.10, "w"))
    for i, (key, x0, x1, h, f0, f1, op, _) in enumerate(G):
        ta = t_c + op
        c = A.chod(t, (ta, x0), (ta + (0.72 if abs(x1 - x0) > 200 else 0.4), x1))
        x, hop, lean = c["x"], c["hop"], c["lean"]
        idzie = ta < t < ta + 0.72 and abs(x1 - x0) > 200
        fl = f0 if t < ta - 0.12 else 1.0 if idzie else (A.zwrot(t, ta - 0.12, f0, 1.0, dl=0.16) if f0 < 0 and t < ta + 0.05 else f1 if t > ta + 0.72 or f1 > 0 else 1.0)
        ku_t = t > ta
        K.lalka(st, t, key, key, x, h=h, flip=fl, wejscie=False, hop=hop, lean=lean + (3 * (not ku_t)), glebia=-0.004 - 0.001 * i, przod=A.tor(t, (0, 12), (ta, 12), (ta + 0.5, 60 if i % 2 else 24), (T, 40)) + 5 * math.sin(t * 4 + i), tyl=12 + 4 * math.sin(t * 3 + i),
                kiwa=A.tor(t, (0, -10), (0.7, 6), (t_s, 9), (ta, 5), (ta + 0.4, 0)) + 2 * math.sin(t * 2.4 + i), mina=[(0.0, "zdziwienie"), (t_g + 0.3, "neutral"), (ta + 0.05, "radosc")], tint=szary if not ku_t else (1.04, 0.98, 0.98), twarz_zakryta=idzie)
    K.lalka(st, t, "yokoi", "yokoi_garnitur", 326, h=318, flip=1.0, wejscie=False, przod=A.tor(t, (0, 20), (t_g, 58), (t_s, 52), (t_c + 0.2, 40), (t_c + 0.7, 12), (T, 10)), tyl=12, kiwa=A.tor(t, (0, -12), (0.7, 4), (t_s, 8), (t_r + 0.2, -3), (t_c + 0.5, -4), (t_c + 0.85, 12), (T, 12)), lean=A.tor(t, (0, 0), (t_s, 3), (t_c + 0.5, -2), (T, 0)),
            mina=[(0.0, "radosc"), (t_r + 0.15, "zdziwienie"), (t_c + 0.45, "neutral")], tint=szary)
    W.zawieszka_czas(st, t, "GAME BOY, 1989", t0=t_g - 0.12, trwanie=2.0, x=430, y=150)
    W.swiatlo(st, w, t, dim=0.98, extra=(0.98, 1.0, 1.06))


def s_vb_klapa(st, w, t, T):
    """PP, najazd: ta sama hala, zawieszka 1995; goście pochylają się do czerwonych gogli na stojakach; na „red headset” prostują się i jeden po
    drugim wychodzą w prawo; na „Virtual Boy” podpis VIRTUAL BOY nad stoiskiem; na „flopped” czerwone światło zostaje samo na Yokoiu z siwizną."""
    t_r, t_v, t_f = sl("vb_klapa", "red"), sl("vb_klapa", "Virtual"), sl("vb_klapa", "flopped")
    A.kadr(st, t, T, "PP", na=A.tor(t, (0.0, (640, 440)), (t_r, (650, 440)), (t_v, (640, 430)), (t_f - 0.05, (560, 440)), (t_f + 0.28, (330, 452)), (T, (326, 452))), ruch_="stoi", seed=573, wejscie=(60, 0, 0.6))
    W.zbliz(st, A.tor(t, (0.0, 1.08), (t_r, 1.12), (t_v, 1.06), (t_f - 0.05, 1.10), (t_f + 0.28, 1.56), (T, 1.62)))
    ga = A.gladko(A.okno(t, t_f - 0.08, t_f + 0.2))  # reszta hali gaśnie
    scena(st, w, t, 1995, (1.0 + 0.4 * ga, 1.0 - 0.9 * ga))
    mig = 0.92 + 0.08 * math.sin(t * 21)
    for i, x in enumerate((X_S, X_T)):
        W.rzecz(st, t, f"gogle {i}", gogle(), x, Y_BLAT, 112, P_ST + 0.004, rot=2.0 * math.exp(-3 * max(0, t - t_r - 0.1)) * math.sin(t * 14) * (t > t_r))
        st.put(W.J.glow(), x, Y_BLAT - 80, P_ST + 0.005, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.6 * mig * (1 - 0.85 * ga * i), shadow=None, tint=(1.0, 0.16, 0.14))
    # goście: dwoje przy goglach, dwoje czeka; wychodzą w prawo jeden po drugim
    G = (("gracz_1", 972, 306, -1.0, 0.06, True), ("ekipa_2", 1070, 318, -1.0, -0.12, False), ("gracz_3", 560, 312, -1.0, 0.46, True), ("dziewczyna", 690, 298, -1.0, 0.24, False))
    for i, (key, x0, h, f0, op, przy) in enumerate(G):
        ta = t_r + op
        c = A.chod(t, (ta + 0.22, x0), (ta + 0.22 + (1500 - x0) / 620, 1500))
        x, hop, lean = c["x"], c["hop"], c["lean"]
        if x > 1440:
            continue
        nach = (1 - A.gladko(A.okno(t, ta - 0.1, ta + 0.12))) if przy else 0.0
        K.lalka(st, t, key, key, x, h=h, flip=f0 if t < ta + 0.12 else A.zwrot(t, ta + 0.12, f0, 1.0, dl=0.16), wejscie=False, hop=hop, lean=lean + 17 * nach + (1.5 * math.sin(t * 3 + i) if t < ta else 0), glebia=-0.004 - 0.001 * i, przod=A.tor(t, (0, 62 if przy else 24), (ta, 62 if przy else 30), (ta + 0.25, 12)) + 4 * math.sin(t * 6 + i), tyl=(40 if przy and t < ta else 12) + 6 * math.sin(t * 5 + i),
                kiwa=15 * nach + A.tor(t, (0, 0), (ta - 0.1, 0), (ta + 0.1, -9), (ta + 0.5, 4)) + 2 * math.sin(t * 4 + i), mina=[(0.0, "neutral"), (ta, "zlosc" if i % 2 == 0 else "neutral")], tint=(1.0, 0.72, 0.72), twarz_zakryta=t > ta and abs(x - X_T) < 110)  # wychodząc, mija stojak z goglami
    K.lalka(st, t, "yokoi", "yokoi_siwy_czerwien", 306, h=318, flip=1.0, wejscie=False, przod=A.tor(t, (0, 46), (t_r, 50), (t_r + 0.7, 70), (t_f - 0.1, 40), (t_f + 0.3, 10), (T, 9)), tyl=12, lean=A.tor(t, (0, 4), (t_r, 4), (t_r + 0.7, 6), (t_f, 0), (T, -1)), kiwa=A.tor(t, (0, 4), (t_r + 0.2, -4), (t_v, -6), (t_f, 0), (t_f + 0.35, 11), (T, 12)),
            mina=[(0.0, "radosc"), (t_r + 0.35, "zdziwienie"), (t_f - 0.1, "neutral")], tint=(1.06, 0.84 - 0.10 * ga, 0.83 - 0.11 * ga))
    st.put(W.J.glow(), 352, 540, W.P_LALKI + 0.012, w=520, anchor=(0.5, 0.5), mode="add", alpha=(0.14 + 0.36 * ga) * mig, shadow=None, tint=(1.0, 0.16, 0.12))
    W.zawieszka_czas(st, t, "1995", t0=-0.3, trwanie=1.6, x=330, y=150)
    W.podpis(st, t, "VIRTUAL BOY", 640, 170, t0=t_v - 0.12, trwanie=t_f - t_v + 0.05)
    W.swiatlo(st, w, t, dim=1.0 - 0.14 * ga, extra=(1.08, 0.88, 0.9))
