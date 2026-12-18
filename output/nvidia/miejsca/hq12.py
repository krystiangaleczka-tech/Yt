"""Miejsce: gabinet Jensena Huanga, Santa Clara 2012–2013, wieczór (PLAN_MIEJSC: hq12).

Paleta: czerń paneli, szmaragd diod i kart, chłodne szkło. Szklana ściana na nocne miasto, biała tablica z napisem
GAMING COMPANY, regał z kartami graficznymi, czarne biurko. Ujęcia: hak_pytanie (prolog), email_ai i dally_cytat
(Akt IV). Na biurku leży pieczątka NO (pamiątka odmowy z 2009) obok karty.
"""
import math

import wspolne as W
from wspolne import A, K, KL, P, sl

MIEJSCE = "hq12"
SZKLO = (60, 70, 380, 560)
TABLICA = (430, 300, 790, 520)  # wyżej niż blat biurka: COMPANY nad biurkiem, nie za nim
G_FX, G_FY, G_SZ = 0.37, 0.52, 40  # słowo GAMING na tablicy (środek jako ułamek, rozmiar)
X_DALLY_JENSEN = 905  # Jensen po dopisaniu AI odchodzi na bok tablicy i tak stoi w dally_cytat (ciąg) — z boku, nie przed AI
X_PISZE = 780  # Jensen dopisuje AI z prawej strony tablicy, zwrócony w lewo: nie zasłania napisów
X_CZEKA = 330  # przed skreśleniem stoi z lewej, przy oknie, z wydrukiem — tablica cała w kadrze
AI_X = 680  # lewy brzeg dopisanego AI — tuż za skreślonym GAMING, na wysokości dłoni
CZERN = (38, 40, 46)
SZMARAGD = (0.45, 1.0, 0.55)


def _sciana():
    return KL.sciana(W.SC_W, W.SC_H, CZERN, wzor="panele", wzor_kolor=(50, 54, 62), cokol=(566, (24, 26, 30)),
                     otwory=[("okno", SZKLO)], opaska=(70, 74, 80), x0=W.SC_X0, y0=W.SC_Y0, seed=18)


@KL.klocek
def tablica_gaming(seed=401):
    w, h = TABLICA[2] - TABLICA[0], TABLICA[3] - TABLICA[1]
    return KL.tablica(w, h, "biala", rama_kol=(170, 172, 178), notatki=[("GAMING", G_FX, G_FY, G_SZ, (40, 60, 140)), ("COMPANY", 0.5, 0.78, G_SZ, (40, 60, 140))],
                      seed=seed)


@KL.klocek
def napis_markerem(txt, sz=70, kolor=(30, 150, 70), seed=403):
    from PIL import Image, ImageDraw
    f = KL.font(sz, 900)
    w = int(f.getlength(txt)) + 12
    im = Image.new("RGBA", (w, int(sz * 1.3)), (0, 0, 0, 0))
    KL.napis(ImageDraw.Draw(im), (6, sz * 0.65), txt, sz, kolor, anchor="lm", waga=900)
    return im


@KL.klocek
def klodka(otwarta=False, h=60, seed=407):
    w = int(h * 0.8)
    parts = [(KL.R(0, h * 0.42, w, h), (200, 160, 60), dict(edge=2, shade=0.2)), (KL.E(w / 2, h * 0.66, w * 0.08, w * 0.1), (60, 50, 30), dict())]
    if otwarta:
        parts.insert(0, (KL.L([(w * 0.22, h * 0.44), (w * 0.22, h * 0.1), (w * 0.62, -h * 0.02), (w * 0.82, h * 0.12)], w * 0.1), (176, 178, 184)))
    else:
        parts.insert(0, (KL.L([(w * 0.22, h * 0.44), (w * 0.22, h * 0.14), (w * 0.5, h * 0.04), (w * 0.78, h * 0.14), (w * 0.78, h * 0.44)], w * 0.1), (176, 178, 184)))
    from PIL import Image
    im = Image.new("RGBA", (w, h + 4), (0, 0, 0, 0))
    im.alpha_composite(KL.sklej(w, h + 4, [(KL._przesun(q[0], 0, 4), q[1], q[2] if len(q) > 2 else {}) for q in parts], seed))
    return im


@KL.klocek
def lancuch(w=280, h=40, seed=409):
    parts = []
    for i, x in enumerate(range(6, w - 20, 22)):
        parts.append((KL.E(x + 14, h / 2, 14, 8 if i % 2 else 11), (150, 152, 160), dict(edge=1, cien=0.3)))
    im = KL.sklej(w, h, parts, seed)
    return im


@KL.klocek
def klucz(seed=411):
    parts = [(KL.E(22, 22, 20, 20), (210, 176, 70), dict(edge=2)), (KL.E(22, 22, 8, 8), (0, 0, 0), dict(cien=0)),
             (KL.R(38, 18, 120, 26), (210, 176, 70), dict(edge=1)), (KL.R(100, 26, 108, 38), (210, 176, 70), dict()), (KL.R(112, 26, 120, 34), (210, 176, 70), dict())]
    im = KL.sklej(124, 70, parts[:1] + parts[2:] + [(KL.R(4, 44, 74, 68), (40, 120, 66), dict(edge=1))], seed)

    def rys(d):
        d.ellipse([16, 16, 28, 28], fill=(70, 56, 30, 255))
        d.line([(22, 40), (22, 46)], fill=(60, 50, 40, 255), width=2)
        KL.napis(d, (39, 56), "CUDA", 15, (236, 248, 228), waga=900)
    return KL.warstwa(im, rys)


def scena(st, w, t, regal_swieci=0.0, biurko_przed=False):
    """biurko_przed — biurko w rzędzie przed aktorami: Jensen stoi ZA nim (hak_pytanie)."""
    W.okno(st, SZKLO, KL.okno(320, 490, (70, 74, 80), szpr=(2, 1)), KL.widok(480, 720, "miasto", "noc", seed=21))
    W.sciana(st, _sciana())
    W.podloga(st, KL.podloga(2400, 170, "beton", (70, 72, 78), seed=17))
    W.deko(st, "tablica", tablica_gaming(), (TABLICA[0] + TABLICA[2]) / 2, TABLICA[1], h=TABLICA[3] - TABLICA[1],
           oprocz=("skreślenie GAMING",))  # kreska przez GAMING jest celowa
    W.lampa(st, t, 980, KL.lampa("stozek", (40, 42, 46)), h=150, y=-30, seed=764, alpha=0.3, swiatlo_=(1.0, 0.92, 0.8))
    W.mebel(st, t, "regał kart", "hq12_regal", KL.regal(300, 520, (30, 32, 36), polki=4, ksiazki=None, seed=61), 1200, 500,
            rzad="przy_scianie")
    u = K.uk(st, t)
    for i in range(4):
        for j in range(3):
            x, y = u.powierzchnia("regał kart", f"polka{i + 1}", 0.18 + 0.32 * j)
            W.rzecz(st, t, f"karta na półce {i}.{j}", W.karta_gpu(napis="GEFORCE", seed=313 + j), x, y, 26, W.P.wzgorza + 0.002)
            if regal_swieci > 0:
                k = A.gladko(A.okno(regal_swieci, (3 - i) * 0.18, (3 - i) * 0.18 + 0.4))
                st.put(W.J.glow(), x, y - 14, W.P.wzgorza + 0.004, w=90, anchor=(0.5, 0.5), mode="add", alpha=0.45 * k,
                       shadow=None, tint=SZMARAGD)
    W.mebel(st, t, "biurko", "hq12_biurko", KL.biurko(460, 230, (30, 30, 34), styl="szuflady", blat=(44, 44, 50), uchwyt=(150, 150, 156)),
            980, 190, rzad="przod" if biurko_przed else "lalki", glebia=0.0 if biurko_przed else -0.006)
    W.na_meblu(st, t, "laptop", KL.laptop(200, 140, kolor=(60, 62, 70), ekran=(40, 120, 70)), "biurko", 0.55, 70)
    W.rampa(st)


def _gaming():
    """Linia słowa GAMING na tablicy: (x0, x1, y)."""
    x0, y0, x1, y1 = TABLICA
    cx, y = x0 + (x1 - x0) * G_FX, y0 + (y1 - y0) * G_FY
    pol = KL.font(G_SZ, 700).getlength("GAMING") / 2 + 4
    return cx - pol, cx + pol, y


def _tablica_ai(st, t, skr=1.0, pisze=1.0):
    """GAMING skreślone na czerwono, za nim AI zielonym markerem (od email_ai tablica tak zostaje)."""
    g_x0, g_x1, g_y = _gaming()
    if skr > 0:
        with K.uk(st, t).obiekt("skreślenie GAMING", "dekoracja", p=W.P_DEKO + 0.003):
            st.line([(g_x0, g_y + 3), (g_x0 + (g_x1 - g_x0) * skr, g_y - 3)], W.P_DEKO + 0.003, width=5, color=(200, 40, 36), alpha=0.95)
    if pisze > 0:
        W.deko(st, "napis AI", napis_markerem("A" if pisze < 0.5 else "AI", sz=52), AI_X, g_y, h=66, anchor=(0.0, 0.5), rim=0,
               cien=None)
        if pisze >= 1:
            K.uk(st, t).tekst("napis AI", W.P_DEKO)


def _stol_pamiatek(st, t, z_pieczatka=True):
    """Na lewym końcu biurka: pieczątka NO z 2009 i karta graficzna."""
    if z_pieczatka:
        W.na_meblu(st, t, "kartka NO", W.koperta(napis="", stempel=True), "biurko", 0.08, 40)
        W.na_meblu(st, t, "pieczątka NO", W.pieczatka(), "biurko", 0.17, 46)
    W.na_meblu(st, t, "karta", W.karta_gpu(napis="GTX 680"), "biurko", 0.27, 34)


def s_hak_pytanie(st, w, t, T):
    """Z: Jensen od pierwszej klatki unosi wydruk wyników (kamera idzie za kartką w górę); na „said no” zerka na pieczątkę
    NO; na „ready for AI” regał kart rozbłyska."""
    t_no, t_ready = sl("hak_pytanie", "said"), sl("hak_pytanie", "ready")
    A.kadr(st, t, T, "PB", na=(930, 450), ruch_="przejazd", typ_do="Z", seed=17, wejscie=(-40, 110, 1.0))
    # reżyser 18.12.2026 („postacie za jakimiś rzeczami a nie przed”): Jensen stał PRZED biurkiem, a rzeczy z blatu (karta,
    # kartka NO) leżały na wysokości jego piersi przed nim — wyglądał, jakby stał w biurku. Teraz biurko stoi przed nim.
    scena(st, w, t, regal_swieci=max(0.0, t - t_ready), biurko_przed=True)
    _stol_pamiatek(st, t)
    zerka = A.puls(t, t_no, 0.25, 0.7, 0.3)
    unosi = A.ruch(A.okno(t, -0.15, 0.6), 0.0, 0.08)
    # za prawą, wolną częścią blatu (karta, kartka NO i laptop stoją na lewo od niego), przodem do pieczątki, regał kart tuż za nim
    # wydruk na wysokość oczu, ponad laptopem (laptop do y ≈ 448; bark ≈ (1080, 479)); na „said no” opuszcza go trochę i zerka
    wyd = (1050 - 13 * unosi, 478 - 58 * unosi + 18 * zerka)
    szk = K.lalka(st, t, "jensen", "jensen", 1095, flip=-1, przod=lambda szk, c=wyd: c, tyl=8, kiwa=9 * zerka - 6 * (1 - unosi),
                  mina=[(0.0, "neutral"), (t_ready + 0.1, "zdziwienie")])
    W.w_dloni(st, t, "wydruk", W.wydruk_wynikow(), szk, (0.3, 0.8), 92, rot=-4)
    W.swiatlo(st, w, t, extra=(0.94, 1.0, 1.0))


def s_email_ai(st, w, t, T):
    """PP: od pierwszej klatki Jensen unosi wydruk (kamera wchodzi w ruchu w prawo, ku niemu), stoi z lewej przy oknie
    i patrzy na niego na „saw that result”; na „bet” podchodzi i skreśla GAMING jednym pociągnięciem, przechodzi na prawy
    bok tablicy; na „on AI” zwrócony w lewo dopisuje za GAMING zielone AI, odstępuje w prawo i uśmiecha się — napisy
    zasłania tylko w chwili skreślania."""
    t_saw, t_bet, t_ai = sl("email_ai", "saw"), sl("email_ai", "bet"), sl("email_ai", "on")
    A.kadr(st, t, T, "PP", na=(640, 440), ruch_="dojazd", seed=18, wejscie=(-90, -25, 0.9))
    scena(st, w, t)
    _stol_pamiatek(st, t)
    g_x0, g_x1, g_y = _gaming()
    t_s0, t_s1 = t_bet - 0.05, t_bet + 0.55  # skreślenie: lalka idzie razem z kreską (zasłania napisy krócej niż 1 s)
    skr = A.gladko(A.okno(t, t_s0, t_s1))
    pisze = A.okno(t, t_ai, t_ai + 0.6)
    _tablica_ai(st, t, skr, pisze)
    x_s0, x_s1 = g_x0 - 72, g_x1 - 72
    t_bok = min(t_s1 + 0.6, t_ai - 0.08)  # zaraz po skreśleniu przechodzi na prawy bok tablicy i czeka (napisy odsłonięte)
    ch = A.chod(t, (t_s0 - 0.55, X_CZEKA), (t_s0, x_s0), (t_s1, x_s1), (t_bok, X_PISZE), (t_ai + 1.0, X_PISZE),
                (t_ai + 1.8, X_DALLY_JENSEN))
    flip = A.zwrot(t, t_ai - 0.3, 1, -1, 0.22) if t < t_ai + 0.95 else A.zwrot(t, t_ai + 0.95, -1, 1, 0.22)
    unosi = A.ruch(A.okno(t, min(t_saw - 0.3, 0.0) - 0.1, min(t_saw - 0.3, 0.0) + 0.4)) * (1 - A.gladko(A.okno(t, t_bet - 0.6, t_bet - 0.3)))
    if t < t_ai - 0.1:
        pisak = (g_x0 + (g_x1 - g_x0) * skr, g_y + 3 - 6 * skr)
        przod = A.siega(pisak, t, t_s0 - 0.35, t_s0, t_s1 + 0.05, t_s1 + 0.4, kat0=8)
    else:
        pisak = (AI_X + 6 + 40 * pisze, g_y + 6 * math.sin(t * 20))
        przod = A.siega(pisak, t, t_ai - 0.3, t_ai, t_ai + 0.7, t_ai + 1.0, kat0=8)
    szk = K.lalka(st, t, "jensen", "jensen", flip=flip, przod=przod, tyl=20 + 60 * unosi,
                  mina=[(0.0, "neutral"), (t_ai + 0.7, "radosc")], **ch)
    W.w_dloni(st, t, "wydruk", W.wydruk_wynikow(), szk, (0.3, 0.8), 80, rot=-6, reka="tyl")
    if t >= t_ai:
        dx, dy = K.uk(st, t).powierzchnia("biurko", "blat", 0.27)
        st.put(W.J.glow(), dx, dy - 12, W.P_LALKI, w=90, anchor=(0.5, 0.5), mode="add", alpha=0.5 * A.gladko(A.okno(t, t_ai, t_ai + 0.4)),
               shadow=None, tint=SZMARAGD)
    W.swiatlo(st, w, t, extra=(0.94, 1.0, 1.0))


def s_dally_cytat(st, w, t, T):
    """PŚ, panorama: Jensen przy biurku; kamera od pierwszej klatki jedzie w prawo do Billa Dally'ego (BILL DALLY); karta pod łańcuchem jarzy się
    na „power”; na „CUDA unlocked it” Dally przekręca klucz CUDA, kłódka odskakuje, łańcuch spada."""
    t_bill, t_pow, t_cuda = sl("dally_cytat", "Bill"), sl("dally_cytat", "power"), sl("dally_cytat", "cuda")
    A.kadr(st, t, T, "PS", na=(860, 450), do=(1060, 450), ruch_="panorama", od=0.0, przez=min(2.2, t_bill + 1.0), seed=19,
           wejscie=(-60, 0, 0.8))
    scena(st, w, t)
    _tablica_ai(st, t)
    u = K.uk(st, t)
    kx, ky = u.powierzchnia("biurko", "blat", 0.8)
    karta = W.karta_gpu(napis="GPU")
    W.na_meblu(st, t, "karta w łańcuchu", karta, "biurko", 0.8, 44)
    p_k = u.obiekty["biurko"]["p"] + 0.004
    otw = A.okno(t, t_cuda + 0.4, t_cuda + 0.6)
    spad = A.okno(t, t_cuda + 0.6, t_cuda + 1.3)
    if spad < 1:
        st.put(KL.spr("łańcuch", lancuch()), kx, ky - 22 + 120 * spad ** 2, p_k, h=22, anchor=(0.5, 0.5), rot=-6 + 30 * spad,
               alpha=1 - spad, shadow=(2, 3, 3, 0.4))
        st.put(KL.spr("kłódka", klodka(otwarta=otw >= 0.5)), kx + 10, ky - 4 + 120 * spad ** 2, p_k + 0.001, h=40, anchor=(0.5, 0.5),
               rot=8 * math.sin(otw * 9) + 20 * spad, alpha=1 - spad, shadow=(2, 3, 3, 0.4))
    jar = 0.25 * A.gladko(A.okno(t, t_pow, t_pow + 0.4)) * (0.7 + 0.3 * math.sin(t * 7)) + 0.6 * A.gladko(A.okno(t, t_cuda + 0.5, t_cuda + 0.9))
    if jar > 0:
        st.put(W.J.glow(), kx, ky - 22, p_k + 0.002, w=200, anchor=(0.5, 0.5), mode="add", alpha=jar, shadow=None, tint=SZMARAGD)
    K.lalka(st, t, "jensen", "jensen", X_DALLY_JENSEN, flip=1, przod=8, tyl=8, mina=[(0.0, "neutral"), (t_cuda + 0.6, "radosc")])
    cel = (kx + 18, ky - 8)
    reka = A.siega(cel, t, t_cuda - 0.6, t_cuda, t_cuda + 1.0, t_cuda + 1.5, kat0=8)
    obrot = A.okno(t, t_cuda, t_cuda + 0.4)
    szk = K.lalka(st, t, "dally", "dally", 1150, flip=-1, przod=reka, tyl=8, mina=[(0.0, "neutral"), (t_cuda + 0.6, "radosc")])
    if szk is not None and t >= t_cuda - 0.6 and t < t_cuda + 1.0:
        W.w_dloni(st, t, "klucz", klucz(), szk, (0.12, 0.3), 40, rot=-90 * obrot)
    elif szk is not None and t < t_cuda - 0.6:
        W.w_dloni(st, t, "klucz", klucz(), szk, (0.12, 0.3), 40, rot=60)
    W.okrzyk(st, t, "CUDA", kx + 40, 250, t_cuda + 0.3, trwanie=2.4, styl="zielony")
    W.podpis(st, t, "BILL DALLY", 1150, 250, t0=t_bill + 0.2, trwanie=2.0)
    W.swiatlo(st, w, t, extra=(0.94, 1.0, 1.0))
