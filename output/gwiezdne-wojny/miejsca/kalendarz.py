"""Kalendarz większy od człowieka (`kalendarz`): A — róg ściany, nitka od FATHER do FIVE (`d_wniosek`); B — cała ściana i trzy puste okładki
(`trzy_puste`); C — kartki lecą wstecz (`d_dwanascie`, akt 6); D — tablica odlotów (`d_bilans`, akt 7)."""
from okladka import _okladka_nr, _szpilka_e
from wspolne import *  # noqa: F401,F403
from wspolne import A, CX, GL, GL2, KL, P_BLAT, P_LALKI, P_SC, POD_Y, RECE, STOPY, TLO, Image, ImageDraw, math, np

MORSKI, KART, CYFRY, GRAF = (45, 106, 115), (245, 240, 226), (201, 48, 44), (59, 64, 70)


@KL.klocek
def _sciana_k(w=2300, h=1000, seed=2001, jasna=False):
    """Morska ściana z desek boazerii."""
    k = MORSKI if not jasna else (86, 150, 156)
    return KL.sklej(w, h, [(KL.R(0, 0, w, h), k, TLO)] + [(KL.R(x, 0, x + 5, h), KL.sh(k, 0.86), GL) for x in range(40, w, 128)] + [(KL.R(0, 852, w, 880), KL.sh(k, 1.2), GL2), (KL.R(0, 880, w, h), KL.sh(k, 0.8), dict(TLO, edge=1))], seed)


@KL.klocek
def _karta_m(mies="APRIL", rok="1978", pierwszy=6, dni=30, w=760, h=620, seed=2003, skreslone=()):
    """Karta miesiąca wielka jak drzwi: czerwony nagłówek, siatka dni (pierwszy — kolumna pierwszego dnia, 0 = niedziela)."""
    im = KL.sklej(w, h, [(KL.R(4, 4, w - 4, h - 4), KART, dict(kind="gladki", edge=3, contrast=0.5)), (KL.R(4, 4, w - 4, 118), CYFRY, dict(kind="gladki", edge=2, contrast=0.7))], seed)
    d = ImageDraw.Draw(im)
    KL.napis(d, (w * 0.36, 62), mies, 70, KART, waga=900)
    KL.napis(d, (w * 0.80, 62), rok, 56, KART, waga=700)
    kw, kh = (w - 60) / 7, (h - 160) / 6
    for n in range(dni):
        p = n + pierwszy
        x, y = 30 + kw * (p % 7 + 0.5), 140 + kh * (p // 7 + 0.5)
        KL.napis(d, (x, y), str(n + 1), 38, CYFRY if p % 7 == 0 else GRAF, waga=600)
        if n + 1 in skreslone:
            d.line([(x - 26, y + 20), (x + 26, y - 20)], fill=CYFRY + (230,), width=6)
    for i in range(1, 7):
        d.line([(30 + kw * i, 134), (30 + kw * i, h - 22)], fill=(150, 146, 136, 120), width=2)
        d.line([(30, 140 + kh * i), (w - 30, 140 + kh * i)], fill=(150, 146, 136, 120), width=2)
    return im


@KL.klocek
def _fiszka(txt="FATHER", w=250, h=120, seed=2005, reka=True):
    """Fiszka przypięta do ściany: słowo z kartki Lucasa (ręcznie) albo numer z maszyny."""
    im = KL.sklej(w, h, [(KL.P([(4, 6), (w - 6, 3), (w - 3, h - 6), (6, h - 3)]), (250, 245, 226), dict(edge=2, kind="gladki", contrast=0.6))], seed)
    d = ImageDraw.Draw(im)
    if reka:
        KL.napis(d, (w / 2, h * 0.58), txt, h * 0.44, (44, 44, 54), waga=700)
    else:
        pisz(d, (w / 2, h * 0.58), txt, int(h * 0.56))
    return im


@KL.klocek
def _pytajnik(w=84, h=96, seed=2007):
    im = KL.sklej(w, h, [(KL.P([(4, 6), (w - 6, 3), (w - 3, h - 6), (6, h - 3)]), (250, 216, 110), dict(edge=2, kind="gladki", contrast=0.6))], seed)
    KL.napis(ImageDraw.Draw(im), (w / 2, h * 0.56), "?", h * 0.72, CYFRY, waga=900)
    return im


@KL.klocek
def teczka_q(czesc="tyl", w=330, h=230, seed=2009, napis_="QUOTES"):
    """Teczka: tył z zakładką i napisem, przednia klapa osobno."""
    k = (214, 172, 110)
    if czesc == "tyl":
        im = KL.sklej(w, h, [(KL.P([(8, 52), (30, 6), (214, 6), (236, 48), (w - 6, 48), (w - 4, h - 4), (6, h - 4)]), KL.sh(k, 0.82), dict(edge=2)), (KL.R(20, 62, w - 18, h - 14), KL.sh(k, 0.62), GL)], seed)
        KL.napis(ImageDraw.Draw(im), (122, 31), napis_, 34, (66, 38, 26), waga=900)
        return im
    return KL.sklej(w, h - 48, [(KL.R(4, 3, w - 4, h - 51), k, dict(edge=2, shade=0.12)), (KL.R(24, 20, w - 24, 26), KL.sh(k, 0.86), GL)], seed + 1)


def cz_d_wniosek():
    fa, qu = sl("d_wniosek", "father"), sl("d_wniosek", "quote")
    return dict(napiety=0.48, szpilka=fa + 0.02, zjezdza=qu - 1.05, stoi=qu - 0.22, otwiera=qu, skrzydla=qu + 0.95)


def s_d_wniosek(st, w, t, T):
    """Nitka napina się od FATHER do FIVE, w połowie wbija się szpilka ze znakiem zapytania; w teczce QUOTES siedzi tylko mól."""
    cz = cz_d_wniosek()
    na_, sz, zj, stoi, ot, sk = cz["napiety"], cz["szpilka"], cz["zjezdza"], cz["stoi"], cz["otwiera"], cz["skrzydla"]
    P5 = P_LALKI - 0.02
    kadr(st, t, T, "PO", na=(640, 356 + 10 * A.gladko(A.okno(t, sz, zj))), ruch_="stoi", pf=P5, seed=47, drift=0.5, mnoznik=1.36 + 0.08 * A.gladko(A.okno(t, 0.2, sz + 0.6)) - 0.12 * A.gladko(A.okno(t, zj - 0.1, stoi)), wejscie=(-50, 0, 0.35), wstrzas=[(sz, 6)])
    najazd(st, t, ot + 0.20, (640, 446), P5, m=2.05, dl=0.32)
    u = uk(st, t)
    tlo(st, _sciana_k())
    klad(st, "kalendarz", _karta_m(), 640, 700, P_SC + 0.03, w=780, h=None, rodzaj="dekoracja", rzad="przy_scianie", blur=0, cien=(14, 16, 18, 0.4))
    swieci(st, 330, 180, 900, P_SC + 0.05, alpha=0.22, barwa=(1.0, 0.86, 0.56))
    # nitka: luźna → napięta, brzęczy; szpilka w połowie jeszcze raz ją szarpie
    A0, A1 = (366, 262), (914, 292)
    nap = A.okno(t, -0.2, na_) ** 1.2
    zwis = 128 * (1 - nap)
    brz = 9 * math.exp(-4.5 * (t - na_)) * math.sin((t - na_) * 66) if t > na_ else 0
    brz += 11 * math.exp(-5 * (t - sz)) * math.sin((t - sz) * 58) if t > sz else 0
    pts = [(A0[0] + (A1[0] - A0[0]) * q, A0[1] + (A1[1] - A0[1]) * q + zwis * math.sin(math.pi * q) + brz * math.sin(math.pi * q)) for q in np.linspace(0, 1, 27)]
    klad(st, "fiszka FATHER", _fiszka("FATHER"), A0[0] - 26, A0[1] - 14, P5, w=226, anchor=(0.5, 0.10), rot=-4 + 3 * (1 - nap) + 0.2 * brz, cien=(6, 8, 8, 0.4))
    klad(st, "fiszka FIVE", _fiszka("FIVE", w=220, reka=False), A1[0] + 26, A1[1] - 14, P5, w=200, anchor=(0.5, 0.10), rot=4 - 3 * (1 - nap) - 0.2 * brz, cien=(6, 8, 8, 0.4))
    if t < ot:
        u.napis("fiszka FATHER", (0.08, 0.3, 0.92, 0.9), "FATHER")
        u.napis("fiszka FIVE", (0.08, 0.3, 0.92, 0.9), "FIVE")
    st.line([(x + 4, y + 7) for x, y in pts], P5 + 0.0010, width=3.6, color=(20, 40, 44), alpha=0.35)
    st.line(pts, P5 + 0.0014, width=4.2, color=(206, 60, 52), alpha=1.0)
    for i, (x, y) in enumerate((A0, A1)):
        klad(st, f"szpilka {i}", _szpilka_e(), x, y, P5 + 0.0016, w=24, anchor=(0.5, 0.5), cien=(3, 4, 3, 0.4))
    sx, sy = 640, (A0[1] + A1[1]) / 2 + brz
    if t > sz - 0.18:
        q = A.okno(t, sz - 0.18, sz) ** 1.6
        klad(st, "szpilka środek", _szpilka_e(kol=(240, 190, 70)), sx, sy - 200 * (1 - q), P5 + 0.0030, w=30, anchor=(0.5, 0.5), cien=(3, 4, 3, 0.4))
        wis = 9 * math.exp(-3.2 * max(0, t - sz)) * math.sin((t - sz) * 11)
        klad(st, "znak zapytania", _pytajnik(), sx, sy - 6 - 200 * (1 - q), P5 + 0.0020, w=86, anchor=(0.5, 0.07), rot=wis, cien=(5, 7, 7, 0.4))
        if t > sz + 0.1:
            u.napis("znak zapytania", (0.2, 0.15, 0.8, 0.95), "?", oprocz=("szpilka środek",))
        kreski(st, t, sz, sx, sy, P_LALKI, r=74, ile=9, trwa=0.18)
    # teczka QUOTES zjeżdża na dwóch sznurkach i sama się otwiera
    if t > zj:
        q = A.ruch(A.okno(t, zj, stoi), 0.0, 0.05)
        ty = -190 + (590 + 190) * q
        kol = 2.4 * math.sin((t - zj) * 5) * math.exp(-1.6 * max(0, t - stoi))
        TW_ = 330
        for dx in (-128, 128):
            st.line([(640 + dx, -300), (640 + dx + kol * 0.5, ty - 172)], P5 + 0.0028, width=2.6, color=(226, 210, 176), alpha=0.95)
        klad(st, "teczka QUOTES", teczka_q("tyl"), 640, ty, P5 + 0.0032, w=TW_, rot=kol, cien=(9, 12, 12, 0.45))
        if t > stoi - 0.1:
            u.napis("teczka QUOTES", (0.10, 0.03, 0.66, 0.24), "QUOTES")
        o = A.ruch(A.okno(t, ot, ot + 0.26), 0.0, 0.06)
        if o > 0.25:
            # mól: siedzi, poprawia skrzydła, dwa razy trzepocze i siada z powrotem
            tr = A.okno(t, sk, sk + 0.7)
            wz = math.sin(math.pi * tr)
            skrz = 0.75 + 0.12 * math.sin(t * 3) if tr in (0.0, 1.0) else (0.35, 0.8, 1.0, 0.7)[int(t * 16) % 4]
            klad(st, "mól", mol(round(skrz, 1)), 640 + 26 * math.sin(tr * 2 * math.pi), ty - 78 - 34 * wz, P5 + 0.0036, w=120, anchor=(0.5, 0.5), rot=6 * math.sin(t * 2.4) + 10 * wz, cien=(4, 6 + 14 * wz, 6, 0.4))
            if t > ot + 0.4:
                u.w_kadrze("mól")
            for i in range(5):
                a = t * 0.9 + i * 1.3
                klad(st, f"pyłek {i}", _pylek_k(), 640 + 110 * math.sin(a * 1.1 + i), ty - 60 - 26 * ((a * 0.5) % 1), P5 + 0.0037, w=5, anchor=(0.5, 0.5), rodzaj="dekoracja", cien=None, alpha=0.6)
        klad(st, "klapa teczki", teczka_q("przod"), 640, ty, P5 + 0.0040, w=TW_, anchor=(0.5, 1.0), sy=max(0.04, 1 - 0.95 * o) if o < 0.999 else 0.05, rot=kol, tint=(1 - 0.25 * o,) * 3, cien=(4, 6 + 10 * o, 8, 0.4))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.03, 1.0, 0.94), dim=1.02)


@KL.klocek
def _pylek_k(d_=14):
    im = Image.new("RGBA", (d_, d_), (0, 0, 0, 0))
    ImageDraw.Draw(im).ellipse([1, 1, d_ - 2, d_ - 2], fill=(255, 244, 214, 255))
    return im


# ------------------------------------------------------------------------------------------------ B: trzy puste okładki
@KL.klocek
def _pusta_ok(w=230, h=520, seed=2021):
    """Pusta czerwona okładka jak roleta: gładki karton ze złotą ramką, bez napisu."""
    im = KL.sklej(w, h, [(KL.R(4, 2, w - 4, h - 4), (168, 42, 46), dict(kind="gladki", edge=3, contrast=0.9))], seed)
    return KL.warstwa(im, lambda d: d.rounded_rectangle([20, 22, w - 20, h - 24], 10, outline=(226, 180, 92, 230), width=4))


@KL.klocek
def _walek_r(w=252, h=30, seed=2023):
    return KL.sklej(w, h, [(KL.R(12, 3, w - 12, h - 3), (150, 34, 40), dict(edge=2, shade=0.3)), (KL.R(2, 8, 16, h - 8), (208, 162, 76), GL2), (KL.R(w - 16, 8, w - 2, h - 8), (208, 162, 76), GL2)], seed)


@KL.klocek
def _cien_lucasa(krok=0, w=230, h=520):
    """Cień Lucasa obcięty do okładki; krok 0–12: od zwykłego wzrostu do dwa razy większego."""
    s = 0.95 + 1.15 * krok / 12
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = (26, 10, 18, 178)
    x, y = w * 0.47, h - 120 - 122 * s  # środek głowy
    r = 47 * s
    d.ellipse([x - r, y - r, x + r * 0.9, y + r * 1.05], fill=c)
    for i in range(11):  # loki
        a = math.radians(120 + 19 * i)
        d.ellipse([x + r * 0.92 * math.cos(a) - 0.30 * r, y + r * 0.92 * math.sin(a) - 0.30 * r, x + r * 0.92 * math.cos(a) + 0.30 * r, y + r * 0.92 * math.sin(a) + 0.30 * r], fill=c)
    d.polygon([(x + 0.72 * r, y - 0.18 * r), (x + 1.22 * r, y + 0.22 * r), (x + 0.80 * r, y + 0.36 * r)], fill=c)  # nos
    d.polygon([(x - 0.3 * r, y + 0.4 * r), (x + 0.95 * r, y + 0.42 * r), (x + 0.98 * r, y + 1.05 * r), (x + 0.3 * r, y + 1.42 * r), (x - 0.35 * r, y + 1.1 * r)], fill=c)  # broda
    d.polygon([(x - 0.40 * r, y + 0.9 * r), (x + 0.45 * r, y + 0.9 * r), (x + 1.35 * r, y + 1.75 * r), (x + 1.5 * r, h), (x - 1.6 * r, h), (x - 1.4 * r, y + 1.75 * r)], fill=c)
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).rectangle([6, 4, w - 7, h - 7], fill=255)
    from PIL import ImageFilter
    im = im.filter(ImageFilter.GaussianBlur(2.2))
    im.putalpha(Image.fromarray((np.asarray(im.getchannel("A")).astype(np.float32) * (np.asarray(m) / 255.0)).astype(np.uint8)))
    return im


@KL.klocek
def _drabina_k(h=560, w=130, seed=2025):
    k = (196, 152, 92)
    return KL.sklej(w, h, [(KL.L([(22, h - 3), (34, 4)], 11), k, GL2), (KL.L([(w - 22, h - 3), (w - 34, 4)], 11), k, GL2)] + [(KL.R(24, y, w - 24, y + 11), KL.sh(k, 0.9), GL2) for y in range(40, h - 20, 62)], seed)


def cz_trzy_puste():
    fr, pa = sl("trzy_puste", "front"), sl("trzy_puste", "past")
    return dict(rolety=[0.0, 0.42, fr - 0.05], schyla=fr + 0.06, prostuje=pa - 0.06)


def s_trzy_puste(st, w, t, T):
    """Trzy puste okładki rozwijają się jak rolety po lewej od FOUR; Lucas kuli się pod trzecią, a gdy się prostuje, jego cień jest dwa razy większy."""
    cz = cz_trzy_puste()
    ro, sc, pr = cz["rolety"], cz["schyla"], cz["prostuje"]
    P5 = P_LALKI - 0.03
    kadr(st, t, T, "PO", na=(A.tor(t, (0, 640), (sc + 0.3, 664), (pr, 664)), 398), ruch_="stoi", pf=P5, seed=49, drift=0.4, mnoznik=A.tor(t, (0, 1.26), (sc + 0.3, 1.10), (pr, 1.08), (T, 1.14)), wejscie=(40, 0, 0.35))
    u = uk(st, t)
    tlo(st, _sciana_k(jasna=True))
    podloga(st, KL.podloga(2300, 200, "deski", (178, 134, 88)), y=POD_Y)
    klad(st, "drabina", _drabina_k(), 88, 640, P_SC + 0.06, h=560, rodzaj="mebel", rzad="podloga", rot=5, blur=0, cien=(10, 8, 12, 0.3))
    X = (290, 548, 806)
    klad(st, "okładka FOUR", _okladka_nr("FOUR", w=640, h=820), 1066, 636, P5, w=232, rodzaj="mebel", rzad="przy_scianie", blur=0, cien=(9, 10, 12, 0.4))
    if t > 0.2:
        u.napis("okładka FOUR", (0.2, 0.4, 0.9, 0.7), "FOUR")
    GORA, H_R = 74, 520
    for i, (x, t0) in enumerate(zip(X, ro)):
        q = A.okno(t, t0 - (0.35 if i == 0 else 0.0), t0 + 0.42) ** 1.25
        if i == 0:
            q = max(q, 0.12)
        drg = 9 * math.exp(-6 * (t - t0 - 0.42)) * abs(math.sin((t - t0 - 0.42) * 17)) if t > t0 + 0.42 else 0
        dl = max(0.02, q - drg / H_R)
        klad(st, f"wałek górny {i}", _walek_r(seed=2023 + i), x, GORA + 4, P5 + 0.0008, w=250, rodzaj="dekoracja", blur=0)
        with u.obiekt(f"pusta okładka {i + 1}", "mebel", rzad="przy_scianie", p=P5):
            st.put(KL.spr(f"pusta okładka {i}", _pusta_ok(seed=2021 + i), rim=0, crop=False, pad=0), x, GORA - 6, P5, w=230, anchor=(0.5, 0.0), sy=dl, shadow=(9, 10, 12, 0.4), blur=0)
        klad(st, f"wałek dolny {i}", _walek_r(seed=2026 + i), x, GORA - 6 + H_R * dl + 12, P5 + 0.0010, w=246, rodzaj="dekoracja", blur=0)
        kreski(st, t, t0 + 0.42, x, GORA + H_R, P5 + 0.004, r=80, ile=7, trwa=0.16)
    # Lucas idzie od lewej pod okładkami, trzecia rozwija mu się nad głową
    LX = 780
    ch = A.chod(t, (-0.4, 0), (sc + 0.02, 716), (sc + 0.75, LX), (T, LX))
    kul = A.gladko(A.okno(t, sc - 0.06, sc + 0.16)) * (1 - A.gladko(A.okno(t, pr, pr + 0.4)))
    podn = A.gladko(A.okno(t, pr, pr + 0.4))
    # cień: światło z rampy rzuca go na trzecią okładkę
    kc = int(round(12 * A.gladko(A.okno(t, pr + 0.02, pr + 0.55))))
    al = A.okno(t, sc + 0.75, sc + 1.3)
    if al > 0:
        klad(st, "cień na okładce", _cien_lucasa(kc), X[2], GORA - 6, P5 + 0.0006, w=230, anchor=(0.5, 0.0), rodzaj="dekoracja", cien=None, alpha=al)
    u.lalka("Lucas", "lucas78", ch["x"], 392, y=STOPY + 26 * kul, flip=1.0, hop=ch["hop"] * (1 - kul), lean=ch["lean"] + 25 * kul - 5 * podn, przod=blisko(lambda s: (s["punkt"](236, 330)[0], s["punkt"](236, 330)[1])) if kul < 0.3 else blisko(lambda s: s["punkt"](214, 44)), tyl=blisko(lambda s: s["punkt"](150, 40), "tyl") if kul > 0.3 else -14 * math.sin(t * 9) * (t < sc), mina=[(0, "neutral"), (sc - 0.05, "strach"), (sc + 1.1, "zdziwienie"), (pr + 0.2, "zdziwienie")], wejscie=False, kiwa=-12 * podn + 8 * kul * math.sin(t * 1.8))
    if t > pr:
        swieci(st, 720, 690, 700, P_LALKI + 0.01, alpha=0.20 * podn, barwa=(1.0, 0.86, 0.56))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.03, 1.02, 0.97), dim=1.08)


# ------------------------------------------------------------------------------------------------ C: kartki lecą wstecz
@KL.klocek
def _kartka_c(rok="1999", srodek="", w=620, h=560, seed=2041):
    """Kartka roczna: czerwony nagłówek z rokiem; środek — siatka miesięcy albo miejsce na liczby Lucasa („liczby”)."""
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), KART, dict(kind="gladki", edge=3, contrast=0.5)), (KL.R(3, 3, w - 3, 128), CYFRY, dict(kind="gladki", edge=2, contrast=0.7))], seed)
    d = ImageDraw.Draw(im)
    KL.napis(d, (w / 2, 66), rok, 88, KART, waga=900)
    for x in (120, w - 120):
        d.ellipse([x - 11, 14, x + 11, 36], fill=(60, 40, 40, 255))
    if not srodek:
        r = np.random.default_rng(int(rok))
        for i in range(12):
            x0, y0 = 34 + 142 * (i % 4), 152 + 132 * (i // 4)
            d.rectangle([x0, y0, x0 + 124, y0 + 18], fill=(214, 176, 164, 255))
            for j in range(28):
                x, y = x0 + 8 + 17 * (j % 7), y0 + 30 + 20 * (j // 7)
                d.rectangle([x, y, x + 9, y + 8], fill=(170, 166, 154, 255) if r.random() < 0.9 else CYFRY + (255,))
    else:
        for i in range(5):
            d.line([(40, 210 + 76 * i), (w - 40, 210 + 76 * i)], fill=(198, 192, 176, 150), width=2)
    return im


@KL.klocek
def _liczba_c(txt="12", w=300, h=260):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((w / 2, h / 2), txt, font=KL.font(230, 800), fill=(48, 46, 54, 255), anchor="mm")
    return im


@KL.klocek
def _olowek_c(w=300, seed=2045):
    """Ołówek z całkiem zdartą gumką: zostały wgnieciona skuwka i okruch różu."""
    h = 44
    return KL.sklej(w, h, [(KL.P([(0, 22), (46, 6), (46, 38)]), (232, 200, 150), GL2), (KL.P([(0, 22), (16, 16), (16, 28)]), (44, 42, 48), GL), (KL.R(44, 5, w - 40, 39), (240, 190, 70), dict(edge=2, shade=0.25)), (KL.R(44, 16, w - 40, 27), (252, 214, 110), GL), (KL.P([(w - 42, 4), (w - 12, 8), (w - 14, 36), (w - 42, 40)]), (170, 172, 178), GL2), (KL.P([(w - 14, 12), (w - 4, 18), (w - 6, 28), (w - 14, 32)]), (226, 132, 130), GL2)], seed)


LATA_C = ("2005", "2002", "1999", "1994", "1989", "1985", "1983", "1981", "1978")


def cz_d_dwanascie():
    tw, os_, cu = sl("d_dwanascie", "twelve"), sl("d_dwanascie", "1980"), sl("d_dwanascie", "cut")
    ni = sl("d_dwanascie", "nine", 2)
    return dict(staje=tw - 0.02, kartka=os_ - 0.14, kreska=[cu - 0.02, cu + 0.24], dziewiec=ni - 0.04)


def s_d_dwanascie(st, w, t, T):
    """Kartki kalendarza lecą wstecz i zatrzymują się na dwunastce z 1978 roku; na kartce 1980 ołówek na nitce skreśla 12 i pisze 9."""
    cz = cz_d_dwanascie()
    sta, ka, kr, dz = cz["staje"], cz["kartka"], cz["kreska"], cz["dziewiec"]
    P5 = P_LALKI - 0.02
    KX, KY, KW, KH = 640, 74, 620, 560
    kadr(st, t, T, "PO", na=(640, 368), ruch_="stoi", pf=P5, seed=62, drift=0.4, mnoznik=A.tor(t, (0, 1.10), (sta, 1.16), (T, 1.19)), wejscie=(40, 0, 0.35), wstrzas=[(sta, 4), (kr[0], 3), (kr[1], 3)])
    u = uk(st, t)
    tlo(st, _sciana_k())
    klad(st, "deska kalendarza", _deska_c(), KX, KY + KH + 34, P5 - 0.004, w=KW + 66, rodzaj="dekoracja", cien=(10, 14, 16, 0.45), blur=0)
    n = len(LATA_C)
    # kartki wracają: każda opada z góry na stos, coraz wolniej
    czasy = [-0.12 + (sta + 0.12) * ((i / (n - 1)) ** 1.35) for i in range(n)]
    lezy = max([i for i, q in enumerate(czasy) if t >= q] or [0])

    def kartka(nazwa, rok, sy, p, srodek="", rot=0.0):
        with u.obiekt(nazwa, "dekoracja", rzad="przy_scianie", p=p):
            st.put(KL.spr(f"kartka {rok}", _kartka_c(rok, srodek), rim=0, crop=False, pad=0), KX, KY, p, w=KW, anchor=(0.5, 0.0), sy=sy, rot=rot, shadow=(6, 10 * abs(sy), 12, 0.4), blur=0, tint=None if sy > 0.98 else (0.90 + 0.1 * sy,) * 3)
    po = t >= ka
    if not po:
        kartka("kartka na wierzchu", LATA_C[lezy], 1.0, P5, "liczby" if lezy == n - 1 else "", 0.6 * math.exp(-7 * (t - czasy[lezy])) * math.sin(30 * (t - czasy[lezy])))
    if lezy < n - 1:
        dl = min(0.26, 0.9 * (czasy[lezy + 1] - czasy[lezy]) + 0.06)
        f = A.okno(t, czasy[lezy + 1] - dl, czasy[lezy + 1])
        if f > 0:
            kartka("kartka w locie", LATA_C[lezy + 1], max(0.03, f ** 1.4), P5 + 0.002, "liczby" if lezy + 1 == n - 1 else "", -3 * (1 - f))
    P_L = P5 + 0.0012
    if lezy == n - 1 and not po:
        klad(st, "liczba 12", _liczba_c("12"), KX, KY + 344, P_L, w=330, anchor=(0.5, 0.5), rodzaj="znak", cien=None)
        if t > sta + 0.1:
            u.napis("liczba 12", (0.08, 0.12, 0.92, 0.88), "12")
    if po:  # następna kartka: 1978 odrywa się w górę, pod nią 1980
        kartka("kartka 1980", "1980", 1.0, P5 - 0.001, "liczby")
        klad(st, "liczba 12", _liczba_c("12"), KX - 126, KY + 344, P5 - 0.0004, w=290, anchor=(0.5, 0.5), rodzaj="znak", cien=None)
        g = A.okno(t, ka, ka + 0.30)
        if g < 1:
            with u.obiekt("kartka 1978 odlatuje", "dekoracja", rzad="przy_scianie", p=P5 + 0.002):
                st.put(KL.spr("kartka 1978", _kartka_c("1978", "liczby"), rim=0, crop=False, pad=0), KX - 40 * g, KY - 20 * g, P5 + 0.002, w=KW, anchor=(0.5, 0.0), sy=max(0.03, 1 - g ** 1.3), rot=-5 * g, shadow=(6, 12, 14, 0.4), blur=0)
        if t > ka + 0.35:
            u.napis("kartka 1980", (0.30, 0.03, 0.70, 0.21), "1980")
    # dwa skreślenia i dziewiątka
    linie = (((KX - 262, KY + 446), (KX + 6, KY + 236)), ((KX - 258, KY + 244), (KX + 8, KY + 440)))
    kon = (KX + 300, KY + 300)
    for i, (a, b) in enumerate(linie):
        f = A.okno(t, kr[i], kr[i] + 0.15)
        if f > 0:
            e_ = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
            with u.obiekt(f"skreślenie {i + 1}", "znak", p=P5 + 0.0006):
                st.line([a, e_], P5 + 0.0006, 15, CYFRY, alpha=1.0)
    f9 = A.okno(t, dz, dz + 0.42)
    tor9 = [(KX + 176 + 56 * math.cos(a), KY + 296 + 56 * math.sin(a)) for a in np.linspace(-0.25, -0.25 - 2 * math.pi, 22)] + [(KX + 232, KY + 330), (KX + 226, KY + 392), (KX + 200, KY + 442)]
    if f9 > 0:
        m = max(2, int(round(f9 * len(tor9))))
        with u.obiekt("liczba 9", "znak", p=P5 + 0.0006):
            st.line(tor9[:m], P5 + 0.0006, 24, (48, 46, 54), alpha=1.0)
        if f9 >= 1:
            u.widac("liczba 9", 0.9, "dziewiątka cała w kadrze", oprocz=("ołówek na nitce",))
    # ołówek wisi na nitce: huśta się, potem pracuje
    baza = (KX + 392, KY + 470)
    if t < kr[0] - 0.30:
        cel, rot = (baza[0] + 14 * math.sin(t * 2.6), baza[1] + 3 * math.sin(t * 5.2)), -82 + 5 * math.sin(t * 2.6)
    else:
        if t < kr[0]:
            f = A.gladko(A.okno(t, kr[0] - 0.30, kr[0]))
            cel = (baza[0] + (linie[0][0][0] - baza[0]) * f, baza[1] + (linie[0][0][1] - baza[1]) * f - 70 * math.sin(math.pi * f))
        elif t < kr[1] + 0.15:
            i = 0 if t < kr[1] - 0.09 else 1
            if i == 0:
                f = A.okno(t, kr[0], kr[0] + 0.15)
            else:
                f = A.okno(t, kr[1], kr[1] + 0.15)
            a, b = linie[i]
            cel = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)
        elif t < dz:
            f = A.gladko(A.okno(t, kr[1] + 0.15, dz))
            a, b = linie[1][1], tor9[0]
            cel = (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f - 40 * math.sin(math.pi * f))
        elif f9 < 1:
            cel = tor9[min(len(tor9) - 1, max(0, int(round(f9 * len(tor9))) - 1))]
        else:
            f = A.gladko(A.okno(t, dz + 0.46, dz + 0.86))
            a = tor9[-1]
            cel = (a[0] + (baza[0] + 10 - a[0]) * f, a[1] + (baza[1] - 20 - a[1]) * f - 30 * math.sin(math.pi * f))
        rot = -46 + 6 * math.sin(t * 22) * (f9 < 1 and t > dz) - 34 * A.gladko(A.okno(t, dz + 0.46, dz + 0.9))
    if t >= kr[0] - 0.30 and t < kr[0]:
        rot = -82 + 36 * A.gladko(A.okno(t, kr[0] - 0.30, kr[0]))
    klad(st, "ołówek na nitce", _olowek_c(), cel[0], cel[1], P5 + 0.0070, w=190, anchor=(0.0, 0.5), rot=rot, cien=(6, 9, 8, 0.4))
    a_ = math.radians(rot)
    ek = (cel[0] + 168 * math.cos(a_), cel[1] + 168 * math.sin(a_))
    with u.obiekt("nitka ołówka", "dekoracja", p=P5 + 0.0068):
        st.line([ek, (KX + 330, KY - 220)], P5 + 0.0068, 3, (236, 224, 190), alpha=1.0)
    r = np.random.default_rng(9)
    for i in range(12):  # wiatr z prawej: kartki odlatują w lewo tylko na początku
        a0 = -0.3 + 0.13 * i
        f = (t - a0) / 0.9
        yy, ob = r.uniform(120, 620), r.uniform(200, 700)
        if 0 < f < 1 and a0 < sta - 0.2:
            klad(st, f"kartka na wietrze {i}", _dzien_c(i % 3), 1230 - 1300 * f, yy + 60 * math.sin(f * 6 + i), P5 + 0.012, w=70, anchor=(0.5, 0.5), rot=ob * f, sy=0.4 + 0.6 * abs(math.cos(f * 9 + i)), cien=(6, 9, 9, 0.35))
    rampa(st)
    swiatlo(st, w, t, barwa=(1.02, 1.01, 0.98), dim=1.08)


@KL.klocek
def _deska_c(w=686, h=640, seed=2047):
    return KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), (134, 92, 60), dict(edge=3)), (KL.R(20, h - 34, w - 20, h - 16), (112, 74, 48), GL2)], seed)


@KL.klocek
def _dzien_c(i=0, w=90, h=70, seed=2049):
    im = KL.sklej(w, h, [(KL.R(3, 3, w - 3, h - 3), KART, dict(kind="gladki", edge=2)), (KL.R(3, 3, w - 3, 18), CYFRY, GL)], seed + i)
    return im
