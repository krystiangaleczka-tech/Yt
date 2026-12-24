"""Miejsce: biuro Jobsa w Apple, 1997.

Puste półki, tablica z planem, biurko z lampą, plątanina czerwonej nitki. Ujęcia: app_wojna, app_telefon.
"""
import math

import rekwizyty as R
import wspolne as W
from wspolne import A, K, KL, sl

MIEJSCE = "apple97"
OKNO = (980, 130, 1200, 370)
XB, BLAT = 640, 566


def scena(st, w, t, biurko=True, lampa=True):
    W.okno(st, OKNO, KL.okno(220, 240, (226, 220, 206), szpr=(2, 2), seed=2901), KL.widok(380, 340, "parking", "zmierzch", seed=2903))
    W.sciana(st, KL.sciana(W.SC_W, W.SC_H, (170, 176, 150), wzor="gladka", cokol=(574, (92, 96, 78)), gzyms=(-20, (206, 206, 186)), otwory=[("okno", OKNO)], opaska=(226, 220, 206), x0=W.SC_X0, y0=W.SC_Y0, seed=2905))
    W.deko(st, "pusty regał", pusty_regal(), 190, 228, h=360, napisy=False)
    W.deko(st, "tablica z planem", KL.tablica(300, 190, rodzaj="biala", notatki=[("70 PRODUCTS", 0.5, 0.24, 26, (90, 90, 100)), ("4", 0.5, 0.64, 74, (176, 44, 40))], seed=2909), 760, 206, h=190)
    W.podloga(st, KL.podloga(2400, 170, "wykladzina", (120, 116, 96), seed=2911))
    if biurko:
        W.mebel(st, t, "biurko", "a97_biurko", KL.biurko(420, 220, (140, 96, 64), seed=2913), XB, 148, rzad="przod")
    if lampa:
        W.rzecz(st, t, "lampa", KL.lampka(150, (176, 60, 50), seed=2915), XB + 130, BLAT + 3, 110, W.P_PRZOD + 0.004)
    W.rampa(st)


@KL.klocek
def pusty_regal(seed=2917):
    k = (134, 104, 74)
    parts = [(KL.R(0, 0, 230, 360), k, dict(edge=2, shade=0.18)), (KL.R(14, 14, 216, 350), KL.sh(k, 0.6), dict(kind="gladki"))]
    for y in (96, 182, 268):
        parts.append((KL.R(8, y, 222, y + 12), KL.sh(k, 1.15), dict(edge=1)))
    parts += [(KL.L([(150, 24), (214, 16)], 2), (200, 200, 200), dict(kind="gladki", cien=0)), (KL.L([(214, 16), (208, 78)], 2), (200, 200, 200), dict(kind="gladki", cien=0)), (KL.L([(172, 22), (211, 50)], 1.5), (200, 200, 200), dict(kind="gladki", cien=0)), (KL.R(30, 240, 74, 268), (206, 60, 50), dict(edge=1))]
    return KL.sklej(230, 360, parts, seed)


def petle(st, ile, x, gx=0.0, gy=0.0, dx=0.0, dy=0.0, drg=0.0, t=0.0):
    """`ile` obiegów nitki wokół biurka, lampy i Jobsa: przednie łuki przed nimi, tylne za nimi."""
    for i in range(int(math.ceil(ile))):
        cz = min(1.0, ile - i)
        y0 = 662 - 24 * i  # dolne obiegi: biurko; dwa górne: tułów Jobsa (nigdy twarz)
        tul = y0 < 570
        rx = 226 - 7 * i if not tul else 60 + 6 * (i % 2)
        cx = x if not tul else x + gx
        y0 = y0 if not tul else y0 + gy
        n = 24
        prz = [(cx + dx + rx * math.cos(math.pi * k / n), y0 + dy + 15 * math.sin(math.pi * k / n) + 1.6 * math.sin(k * 0.9 + i) + drg * math.sin(t * 40 + k)) for k in range(int(n * min(1, cz * 2)) + 1)]
        if len(prz) > 1:
            st.line(prz, W.P_PRZOD + 0.008 + 0.0002 * i, width=3.4, color=R.NITKA)


def s_app_wojna(st, w, t, T):
    """PŚ: adwokaci biegają wokół biurka i ciągną za sobą czerwoną nitkę; na „patents” nitka oplata biurko, lampę i Jobsa; na „weak”
    Jobs próbuje wstać i wszystko się przewraca."""
    t_p, t_w = sl("app_wojna", "patents"), sl("app_wojna", "weak")
    A.kadr(st, t, T, "PS", na=(640, 416), do=(640, 424), typ_do="PB", ruch_="dojazd", seed=125, wstrzas=[(t_w + 0.4, 8.0)])
    scena(st, w, t, lampa=False)
    prz = A.okno(t, t_w + 0.1, t_w + 0.5)
    ile = 5.9 * A.okno(t, 0.1, t_p + 0.7)
    wst = A.puls(t, t_w - 0.15, 0.25, 0.05, 0.3)
    # lampa: stoi, potem pada
    st.put(KL.spr("lampa", KL.lampka(150, (176, 60, 50), seed=2915)), XB + 130 + 60 * prz, BLAT + 3 + 130 * prz ** 2, W.P_PRZOD + 0.004, h=110, anchor=(0.5, 1.0), rot=-100 * prz, shadow=(3, 5, 5, 0.4))
    if t < t_w + 0.3:
        st.put(W.J.glow(), XB + 130, 500, W.P_PRZOD + 0.01, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.26, shadow=None, tint=(1.0, 0.86, 0.6))
    W.mebel(st, t, "fotel", "a97_fotel", KL.fotel(200, 300, (70, 66, 74), nogi=(50, 46, 52), seed=2919), XB, 240, rzad="lalki", glebia=-1.5)
    sd = W.y_siedzi("jobs97", 312, 640)
    j = K.lalka(st, t, "jobs97", "jobs97", XB + 34 * prz, y=sd - 26 * wst + 30 * prz, siedzi=True, nogi=706, flip=1, lean=6 * wst + 24 * prz, przod=26 if ile < 4.6 else (lambda s: s["punkt"](190, 330)), tyl=20 if ile < 4.6 else (lambda s: s["punkt"](130, 330)),
                twarz_zakryta=prz > 0.2, mina=[(0, "zdziwienie"), (t_p, "zlosc"), (t_w + 0.15, "strach")], kiwa=8 * math.sin(t * 3.2))
    bx, by = j["punkt"](150, 280)
    petle(st, ile, XB, gx=bx - XB, gy=by - 548 if prz > 0 else 0, dx=20 * prz, dy=12 * prz + 3 * wst, drg=2 * wst, t=t)
    # adwokaci po elipsie: dwa okrążenia, przed biurkiem i za nim
    kat = 2 * math.pi * (0.16 + 0.62 * t)
    stop = t >= t_w + 0.35
    for i, key in enumerate(("adwokat", "adwokatka")):
        if stop:
            x, przed, f = ((262, True, 1), (1010, True, -1))[i]
            kk = A.gladko(A.okno(t, t_w + 0.35, t_w + 0.55))
            K.lalka(st, t, key, key, x, flip=f, y=W.STOPY + 8 * kk, przod=60, tyl=70, lean=-12 * kk * f * f, mina="strach", rzad="lalki", glebia=2.4)
            continue
        a = kat + math.pi * i
        x = XB + 372 * math.cos(a)
        przed = math.sin(a) > 0
        f = 1 if (-math.sin(a)) > 0 else -1
        s = K.lalka(st, t, key, key, x, h=304, flip=f, y=W.STOPY + (22 if przed else -34) * abs(math.sin(a)), rzad="przod" if przed else "przy_scianie", glebia=3.6 if przed else 0.0, hop=16, lean=9, przod=70, tyl=lambda q: (q["x"] - q["flip"] * 60, q["yy"] - 190), mina="zlosc")
        hx, hy = s["tyl"]["dlon"]
        R.nitka(st, (hx, hy), (XB - f * 200 if not przed else XB + (120 if f < 0 else -120), 610), (W.P_PRZOD + 0.0085) if przed else W.P.wzgorza + 0.01, zwis=30)
    for i in range(9):
        t0 = t_w + 0.3 + 0.03 * i
        if t > t0:
            x, y, r = R.opada(t, t0, 520 + 34 * i, 470 - 14 * (i % 3), 690, v=230, seed=i)
            st.put(KL.spr(f"kartka biura {i % 2}", R.kartka(80, 100, txt="PATENT", rozmiar=18, seed=2921 + i % 2)), x, y, W.P_PRZOD + 0.016, h=48, anchor=(0.5, 0.5), rot=r, shadow=(2, 4, 4, 0.35))
    W.swiatlo(st, w, t, extra=(1.02, 1.0, 0.95))


def s_app_telefon(st, w, t, T):
    """Z: Jobs zaplątany w nitkę patrzy na kubek; na „swallowed” przełyka ślinę i kula idzie w dół golfu; na „called” ciągnie za jeden
    koniec i plątanina prostuje się w jedną napiętą nitkę; podnosi kubek do ucha."""
    t_s, t_c = sl("app_telefon", "swallowed"), sl("app_telefon", "called")
    A.kadr(st, t, T, "Z", na=(650, 440), do=(660, 430), typ_do="Z", ruch_="dojazd", seed=127, wejscie=(0, -70, 1.0))
    scena(st, w, t, lampa=False)
    W.rzecz(st, t, "lampa przewrócona", KL.lampka(150, (176, 60, 50), seed=2915), XB + 190, BLAT - 24, 110, W.P_PRZOD + 0.003, rot=-88, anchor=(0.5, 0.5))
    W.mebel(st, t, "fotel", "a97_fotel", KL.fotel(200, 300, (70, 66, 74), nogi=(50, 46, 52), seed=2919), XB, 240, rzad="lalki", glebia=-1.5)
    pro = A.gladko(A.okno(t, t_c - 0.25, t_c + 0.2))
    ucho = t > t_c + 0.12
    KX, KY = XB + 110, BLAT - 20
    j = K.lalka(st, t, "jobs97", "jobs97", XB, y=W.y_siedzi("jobs97", 312, 640), siedzi=True, nogi=706, flip=1,
                przod=A.siega((KX - 14, KY - 6), t, t_c - 0.5, t_c - 0.25, kat0=16) if not ucho else A.siega(R.cel_kubka("usta"), t, t_c + 0.1, t_c + 0.45, kat0=70), tyl=lambda s: s["punkt"](140, 330), kiwa=9 * (1 - A.okno(t, t_c, t_c + 0.4)) + 5 * A.puls(t, t_s + 0.1, 0.15, 0.3, 0.3),
                mina=[(0, "zlosc"), (t_s + 0.1, "strach"), (t_c + 0.2, "neutral")], lean=2 + 3 * pro)
    # kula idzie w dół golfu
    k = A.okno(t, t_s + 0.12, t_s + 0.85)
    if 0 < k < 1:
        x, y = j["punkt"](160, 172 + 62 * k)
        st.put(KL.spr("kula w golfie", KL.sklej(40, 40, [(KL.E(20, 20, 18, 18), (64, 62, 70), dict(edge=2, shade=0.3))], 2923)), x, y, W.P_LALKI + 0.003, w=30 * math.sin(math.pi * min(1, k * 1.2 + 0.1)) ** 0.5 if k < 0.75 else 24, anchor=(0.5, 0.5), shadow=(1, 2, 2, 0.35))
    # plątanina prostuje się
    if pro < 1:
        petle(st, 5.9 * (1 - pro), XB, drg=3 * pro, t=t)
    if ucho:
        a, _ = R.kubek_w_dloni(st, t, "kubek", j, "usta", h=42)
    else:
        a = R.kubek_stoi(st, t, "kubek", KX, KY, W.P_PRZOD + 0.005, h=42)
    if pro > 0.15:
        R.nitka(st, a, (1400, 430), W.P_PRZOD + 0.006, zwis=60 * (1 - pro), drg=5 * math.exp(-4 * max(0, t - t_c - 0.2)), t=t)
    else:
        R.nitka_pts(st, [(a[0], a[1]), (KX + 40, BLAT - 2), (KX + 20, BLAT + 30), (KX - 60, BLAT + 60)], W.P_PRZOD + 0.006)
    W.swiatlo(st, w, t, extra=(1.02, 1.0, 0.95))
