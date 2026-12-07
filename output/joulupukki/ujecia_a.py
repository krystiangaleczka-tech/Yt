"""Ujęcia prologu (kurtyna startu) i aktu I filmu o Joulupukki „Before Santa, a Goat Knocked on Your Door” (szkic B, 2.12.2026):
funkcja `s_<klucz>(st, w, t, T)` na ujęcie.

st — scena (papier.Stage), w — stan świata z początku ujęcia (scena.stan), t — czas akcji od początku ujęcia, T — długość.
Każde ujęcie z kwestią ma 2–4 wydarzenia na słowach lektora (`sl("klucz", "słowo")`), gag w pauzie po kwestii (`po_kw`).
Gemini (2.12, wiążące): cięcie co 3–5 s — ujęcie dłuższe niż 5 s zmienia plan kamery na słowie z „CIĘCIE” w opisie rozpiski
(`plany()`), a żaden kadr nie stoi bez zmiany dłużej niż ok. 4,5 s. Zapowiedź (zap_*) render składa ze skrótów (render.WYCINEK).
Lista elementów każdego ujęcia (opis sceny + kwestia → kto, co, gdzie, na którym słowie, gag) jest w docstringu funkcji
(CLAUDE.md, Wytyczne 0).
"""
import math
import random
import re

import uklad_jp as K  # silnik uklad.py: rzędy, ręka z łokciem, kontrola każdej klatki (Wytyczne 1.32)
from dane import HAK, kwestia, okno_kwestii, okno_tempa, slownie, slowa_nagrania, ujecia  # noqa: F401
from scena import (CX, I, J, P, STOPY, Z0, blysk, bk, chata_sc, clamp, dom_dzis_sc, ease, ease_out, foto_sc, izba_jp, jezioro_sc, kam,  # noqa: F401
                   lerp, noise, obora_sc, podpis, podworze_sc, pokoj_sc, pr, rs, snieg, stol_izby, stol_pokoju, swiatlo, wies_sc,
                   zawieszki)

_UJ = {u[2]: u for u in ujecia()}


def _slowa(klucz):
    return [re.sub(r"[^a-z0-9']", "", s.lower()) for s in slownie(kwestia(_UJ[klucz][7])).split()]


def sl(klucz, slowo, n=1):
    """Chwila (s od początku ujęcia na osi Studio), w której lektor zaczyna mówić `slowo` (n-te wystąpienie): z czasów słów
    prawdziwego nagrania (dane.slowa_nagrania, Whisper), a zanim nagranie powstanie — z tempa rozpiski (reżyser 4.12.2026:
    zdarzenia ściśnięte pod koniec ujęcia, bo tempo rozpiski przekładano na krótsze nagranie)."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    ws = _slowa(klucz)
    cel = re.sub(r"[^a-z0-9']", "", slowo.lower().split()[0])
    trafy = [i for i, s in enumerate(ws) if s.startswith(cel)]
    i = trafy[min(n, len(trafy)) - 1]
    real = slowa_nagrania(_UJ[klucz][7])
    if real and len(real) == len(ws):
        return start + real[i]
    return start + dl * i / len(ws)


def po_kw(klucz, d=0.2):
    """Chwila `d` s po ostatnim słowie kwestii (koniec nagrania) — gag i puenta po kwestii."""
    start, dl = okno_kwestii(_UJ[klucz][7], klucz in HAK)
    return start + dl + d


def koniec(st, w, t, dim=1.0, extra=(1.0, 1.0, 1.0)):
    swiatlo(st, w, t, extra=extra, dim=dim)
    zawieszki(st, t, w)


def plany(st, t, klucz, *ustawienia, pf=0.8):
    """Kamera z cięciami na słowach: ustawienia = [(od_słowa albo None, x, y, m), …] — od chwili słowa kamera stoi w nowym
    planie (twarde cięcie, Gemini: „cięcie co 3–5 s”); w obrębie planu lekko dojeżdża."""
    akt = ustawienia[0]
    t0 = 0.0
    for u in ustawienia:
        ts = 0.0 if u[0] is None else (u[0] if isinstance(u[0], (int, float)) else sl(klucz, u[0]))
        if t >= ts:
            akt, t0 = u, ts
    _, x, y, m = akt
    kam(st, t, I[klucz] + int(t0 * 10), x, y, m * (1 + 0.025 * min(1.0, (t - t0) / 4.0)), pf)


def rzecz(st, t, nazwa, spr, szk, h, chwyt=(0.5, 0.2), rot=0.0, reka="przod", z=0.08, sx=None, napis=False, tint=None, alpha=1.0):
    """Rzecz w dłoni (punkt chwytu w ułamkach wycinka leży w dłoni; Wytyczne 1.28) z właścicielem w układzie.
    napis=True — rzecz z napisem (etykieta ALCOHOL-FREE, tabliczka): nie odbija się z lalką zwróconą w lewo (Wytyczne 1.13),
    tylko chwyt przechodzi na drugą stronę wycinka (3.12: lustrzane „FREE” na garnku pod pachą kozła)."""
    if szk is None:
        return None
    u = K.uk(st, t)
    hx, hy = szk[reka]["dlon"]
    p = szk["p"]
    if napis and szk["flip"] < 0:
        chwyt, sx = (1 - chwyt[0], chwyt[1]), 1
    kw = {} if tint is None else dict(tint=tint)
    u.put(nazwa, spr, hx, hy, p, "rzecz", h=h, anchor=chwyt, rot=rot * szk["flip"], sx=szk["flip"] if sx is None else sx, z=z,
          alpha=alpha, **kw)
    u.dotyka(nazwa, (hx, hy, p), f"{nazwa}: w dłoni", 3.0)
    return hx, hy


def worek_na_plecach(st, t, szk, h=170, sznur="dlon", nazwa="worek"):
    """Worek Mikołaja na plecach (reżyser 3.12: „już od początku Mikołaj ma mieć worek na plecach”, futro 0,40 s: „tak ma
    trzymać ten worek”; puk, grzeczne: „popraw trzymanie worka”): szyja worka przy tylnym barku, sznur przez przednie ramię;
    sznur="dlon" — koniec sznura w dłoni przedniej ręki na piersi, "piers" — sznur zwisa na piersi (ręka wolna), None — bez
    sznura. Wchodzi z lalką (render.SAME_WCHODZA). Zwraca punkt szyi worka (x, y)."""
    if szk is None:
        return None
    u = K.uk(st, t)
    f = math.copysign(1.0, szk["flip"])
    tb, pb = szk["bark_tyl"], szk["bark_przod"]
    szyja = (tb[0] - 18 * f, tb[1] - 26)
    u.put(nazwa, J.worek(True), szyja[0], szyja[1], szk["p"] - 0.002, "rzecz", h=h, anchor=(0.5, 0.25), rot=25 * f + szk["rot"])
    if sznur:
        ramie = (pb[0] + 26 * f, pb[1] + 6)
        kon = szk["przod"]["dlon"] if sznur == "dlon" else (ramie[0] - 6 * f, ramie[1] + 34)
        st.line([szyja, ramie, kon], szk["p"] + 0.0005, width=3.0, color=(120, 64, 40), alpha=0.95)
    return szyja


def gwiazdki_nad(st, szk, t, k=1.0, n=4, r=70):
    """Gwiazdki oszołomienia krążą nad głową lalki z układu (Wytyczne 1.20: ogłuszony = gwiazdki): przednia połowa orbity
    przed głową, tylna za nią; k 0..1 — wielkość (pojawiają się i gasną)."""
    if szk is None or k <= 0:
        return
    sc = szk["sc"]
    gx, gy = szk["punkt"](152, 40)
    for j in range(n):
        a = t * 6.0 + j * 2 * math.pi / n
        st.put(Z0.prop("gwiazdka"), gx + math.cos(a) * r * sc / 0.62, gy - 10 + math.sin(a) * 16, szk["p"], h=30 * k, anchor=(0.5, 0.5),
               rot=t * 200 + j * 40, shadow=(2, 3, 3, 0.35), z=0.09 if math.sin(a) > 0 else -0.09, tint=(1.0, 0.86, 0.3))


def w_zasiegu(s, cel, reka="przod", k=0.97):
    """Cel dłoni bez dotyku (ręka opuszczona, wyciągnięta z paczką) przybliżony do barku tak, żeby ręka go sięgała: stałe
    przesunięcia w pikselach leżały poza zasięgiem mniejszych lalek (kontrola układu 4.12, „dłoń sięga celu”)."""
    S, L = s["bark_" + reka], k * sum(s["L"])
    dx, dy = cel[0] - S[0], cel[1] - S[1]
    d = math.hypot(dx, dy)
    return cel if d <= L else (S[0] + dx * L / d, S[1] + dy * L / d)


def do_twarzy(s, f, u=178, v=150):
    """Cel dłoni przedniej ręki: od ręki opuszczonej (f = 0) do twarzy lalki (f = 1) — zasłania twarz (punkt arkusza u, v)."""
    S = s["bark_przod"]
    R0, F = w_zasiegu(s, (S[0] + 25, S[1] + 118)), s["punkt"](u, v)
    luk = 0.45 * sum(s["L"]) * math.sin(math.pi * clamp(f, 0.0, 1.0))  # łukiem przed ciałem: prosto z dołu do twarzy dłoń
    return (lerp(R0[0], F[0], f) + math.copysign(luk, s["flip"]), lerp(R0[1], F[1], f))  # szła przez bark małej lalki


def _bump(t, t0, d=0.15):
    return max(0.0, 1.0 - abs(t - t0) / d)


def puk_puls(t, t0, ile=3, odstep=0.24):
    """Drzwi „puchną” na każdym uderzeniu pukania (jak efekty.puk3: `ile` uderzeń co `odstep` s) — reżyser 3.12."""
    return max(_bump(t, t0 + 0.03 + k * odstep, 0.11) for k in range(ile))


def kurz_z_pieca(st, t, t0, x=1200, y=531, n=14, p=None):
    """Kłąb sadzy i kurzu wylatuje z drzwiczek paleniska pieca i opada na pusty dywan (reżyser 3.12, marker b_wigilia:
    „stąd ma wylatywać kurz” — z paleniska, nie wzdłuż ściany)."""
    p = P.miasto + 0.021 if p is None else p  # plan pieca: kłąb wychodzi dokładnie z drzwiczek
    for n_ in range(n):
        f = pr(t, t0 + 0.04 * n_, 1.3)
        if 0 < f < 1:
            kier = -0.4 - 0.9 * ((n_ * 37) % 11) / 11  # w lewo, w głąb pokoju
            dx = 260 * kier * ease_out(f) + 14 * math.sin(n_ * 2.1)
            dy = -60 * math.sin(math.pi * min(1.0, f * 1.6)) + 170 * f * f + 8 * math.cos(n_)
            st.put(Z0.prop("kulka"), x + dx, y + dy, p, h=18 + 46 * f, anchor=(0.5, 0.5), alpha=0.75 * (1 - f) ** 0.7,
                   tint=(0.32, 0.3, 0.3) if n_ % 3 else (0.55, 0.53, 0.5), shadow=None)


# ---------------------------------------------------------------- prolog

# Rodzina w pokoju z haka — te same miejsca w „tytul”, „b_wigilia”, „b_prog” i „b_nazwa” (reżyser 4.12.2026: ujęcie n jest
# ciągiem ujęcia n-1, nikt nie pojawia się ani nie znika na cięciu; kontrola_ciaglosci.py)
MIOTLA_X = 1075  # miotła oparta o ścianę za tatą od kurtyny startu — tata sięga po nią, kiedy w progu stają rogi (zasiew rekwizytu)


def miotla_pod_sciana(st, t):
    K.uk(st, t).put("miotła", J.miotla(), MIOTLA_X, 712, P.lalki + 0.004, "rzecz", h=220, anchor=(0.5, 0.97), rot=9,
                    shadow=(3, 4, 6, 0.3))


def mama_z_recznikiem(st, t, x, flip=-1, przod=None, **kw):
    """Mama z kuchennym ręcznikiem w dłoni od pierwszej klatki filmu (zasiew: w „b_nazwa” okłada nim kozła)."""
    mama = K.lalka(st, t, "mama", "mama", x, 360, flip=flip, przod=przod if przod is not None else 30, **kw)
    rzecz(st, t, "ręcznik", J.recznik(), mama, 70, chwyt=(0.5, 0.05), rot=90)
    return mama


def s_tytul(st, w, t, T):
    """Kurtyna startu rozsuwa się na dzisiejszy pokój w Wigilię: choinka, piec kaflowy, okno ze świecznikiem, garnek grzanego
    wina na stole (para) · od pierwszej klatki cała rodzina (reżyser 4.12: w „b_wigilia” nikt nie może pojawić się znikąd):
    mama wyciera stół ręcznikiem, tata przy oknie, chłopiec podskakuje, dziewczynka (bohaterka haka) przy drzwiach, kot śpi
    na dywaniku, miotła oparta o ścianę · 2,0 s dziewczynka odwraca się w stronę drzwi (pukanie pada dopiero w „b_wigilia”,
    na »knocks» — nie dwa razy). Kurtynę rysuje render (KURTYNA_START)."""
    kam(st, t, I["tytul"], 600, 390, 1.0, 0.8)
    pokoj_sc(st, t, w)
    stol_pokoju(st, t, w)
    miotla_pod_sciana(st, t)
    K.lalka(st, t, "tata", "tata", 1000, 390, flip=-1, przod=lambda s: 25 + 10 * math.sin(t * 1.3))
    mama_z_recznikiem(st, t, 880, flip=1, przod=lambda s: 75 + 18 * math.sin(t * 5.0))  # wyciera stół
    # Gemini 4.12 (próbka, akt I 00:06–00:12: „mało ruchu prócz podnoszenia rąk — wytnij 2–3 s statycznego stania”): ujęcie
    # krótsze o 1,3 s (PAUZA_UJ tytul), dzieci skaczą wokół choinki, dziewczynka odwraca się do drzwi już po 2 s
    K.lalka(st, t, "chłopiec", "chlopiec", 560 + 30 * math.sin(t * 2.4), 248, flip=-1 if math.cos(t * 2.4) > 0 else 1,
            hop=14 * abs(math.sin(t * 4.0)), przod=lambda s: 60 + 90 * abs(math.sin(t * 2.0)))
    K.lalka(st, t, "dziewczynka", "dziewczynka", 470, 262, flip=1 if t < 2.0 else -1, hop=10 * _bump(t, 1.2, 0.35) + 8 * _bump(t, 2.0, 0.3),
            przod=lambda s: 40 + 100 * _bump(t, 1.2, 0.5))
    koniec(st, w, t)


# ---------------------------------------------------------------- akt I · hak w dzisiejszym domu

def s_b_wigilia(st, w, t, T):
    """Ciąg „tytul”: ten sam pokój i ta sama rodzina na tych samych miejscach · od pierwszej klatki: mama wyciera stół
    ręcznikiem, tata sięga do świecznika w oknie · »Christmas Eve« świeczki od jego ręki zapalają się mocniej · »Santa« dzieci
    odwracają się do pieca, dziewczynka pokazuje rurę · »chimney« CIĘCIE na piec: z paleniska sypie się sadza na pusty dywan
    (nikt nie przychodzi kominem) · »knocks« CIĘCIE na drzwi: PUK, PUK, PUK, drzwi puchną w rytm, dzieci biegną do drzwi,
    rodzice odwracają głowy, dziewczynka kładzie dłoń na klamce (tak zaczyna się „b_prog”)."""
    t_ce, t_sa, t_kom, t_puk = (sl("b_wigilia", s_) for s_ in ("christmas", "santa", "chimney", "knocks"))
    plany(st, t, "b_wigilia", (None, 640, 380, 1.0), ("chimney", 1060, 380, 1.4), ("knocks", 330, 390, 1.3))  # Gemini: mama i garnek nie ucięte krawędzią
    pokoj_sc(st, t, w, puls=puk_puls(t, t_puk))  # reżyser 3.12: drzwi bez szpar, powiększają się w rytm „knock knock knock”
    st.put(J.glow(), 930, 270, P.miasto + 0.011, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.3 * ease(pr(t, t_ce, 0.6)), shadow=None,
           tint=(1.0, 0.85, 0.5))
    kurz_z_pieca(st, t, t_kom)  # sadza i kurz z paleniska na pusty dywan (nikt nie przychodzi kominem)
    stol_pokoju(st, t, w)
    miotla_pod_sciana(st, t)
    biegna = ease(pr(t, t_puk + 0.3, 0.9))
    swieca = ease(pr(t, 0.0, 0.5)) * (1 - ease(pr(t, t_ce + 0.5, 0.5)))  # ręka do świecznika i z powrotem
    K.lalka(st, t, "tata", "tata", 1000, 390, flip=-1,
            przod=lambda s: w_zasiegu(s, (lerp(s["bark_przod"][0] - 20, 950, swieca), lerp(s["bark_przod"][1] + 110, 300, swieca))))
    mama_z_recznikiem(st, t, 880, flip=1 if t < t_puk + 0.2 else -1,
                      przod=lambda s: 75 + 18 * math.sin(t * 5.0) * (t < t_puk))
    do_pieca = t_sa <= t < t_puk + 0.25  # dzieci patrzą na piec (Mikołaj kominem?)
    K.lalka(st, t, "chłopiec", "chlopiec", lerp(560, 400, biegna), 248, flip=1 if do_pieca else -1, hop=6 * (0 < biegna < 1))
    K.lalka(st, t, "dziewczynka", "dziewczynka", lerp(470, 300, biegna), 262, flip=1 if do_pieca else -1, hop=6 * (0 < biegna < 1),
            przod=lambda s: (130 * ease(pr(t, t_sa + 0.1, 0.3)) if do_pieca else 70 * ease(pr(t, t_puk + 1.1, 0.4))), glebia=0.5)
    if t > t_puk:
        podpis(w, t, "KNOCK KNOCK KNOCK!", 250, 150, t_puk, max(1.2, T - t_puk - 0.9))  # odjeżdża przed cięciem, nie w jego trakcie
    koniec(st, w, t)


def s_b_prog(st, w, t, T):
    """Ciąg „b_wigilia”: dziewczynka trzyma dłoń na klamce, chłopiec za nią, rodzice przy stole · »open« dziewczynka otwiera
    drzwi, wpada zamieć, odskakuje · »hundred and fifty years« CIĘCIE: światło z ciepłego robi się sine, za progiem sina noc
    i zamieć · »horns« w progu kozioł w kożuchu i masce z kory, z pustym kubkiem; tata odwraca się i chwyta miotłę opartą
    o ścianę · »take« CIĘCIE: kozioł idzie prosto do parującego garnka grzanego wina; dzieci chowają się pod stół, mama
    cofa się z ręcznikiem, tata zastawia drogę miotłą · gag: kozioł grzecznie odbiera tacie miotłę i wiesza ją na wieszaku,
    wraca do garnka i bierze chochlę (tak zaczyna się „b_nazwa”)."""
    t_op, t_150, t_rog, t_take = (sl("b_prog", s_) for s_ in ("open", "hundred", "horns", "take"))
    t_gag = po_kw("b_prog", 0.1)
    plany(st, t, "b_prog", (None, 360, 390, 1.3), ("hundred", 540, 380, 1.05), ("take", 700, 380, 1.2))
    drzwi = ease(pr(t, t_op, 0.8))
    sine = 0.65 * ease(pr(t, t_150, 1.0))
    pokoj_sc(st, t, w, drzwi_k=drzwi, sine=sine, kot=False)
    snieg(st, t, drzwi, n=26, seed=7, wiatr=6.0, p=P.lalki + 0.03)
    blat = stol_pokoju(st, t, w)
    idzie = ease(pr(t, t_rog, t_take - t_rog + 0.6))
    # gag (reżyser 3.12: „coś jest nie tak z tą miotłą … on ją daje, potem druga znikąd wylatuje w kierunku drzwi”): jedna miotła
    # przez cały czas — kozioł sięga, bierze ją tacie z ręki, odwraca się, niesie do wieszaka i wiesza (WYDLUZ b_prog na to)
    # Gemini 4.12 (próbka, akt I 00:26–00:30: „skróć o ~2 s powolne gesty kozłów przy stole”): gag w 1,2 s zamiast 2,3 s,
    # ujęcie krótsze o 1,2 s (WYDLUZ b_prog 1,8 → 0,6)
    t_daje, t_wiesza = t_gag + 0.3, t_gag + 0.85
    siega = ease(pr(t, t_gag, 0.25))
    niesie = ease(pr(t, t_daje + 0.05, 0.45))
    wraca = ease(pr(t, t_wiesza + 0.1, 0.4))  # po powieszeniu odchodzi do garnka: miotłę na wieszaku widać
    gx = lerp(lerp(lerp(250, 640, idzie), 560, niesie), 680, wraca)
    # 4.12 (reżyser: „na początku ujęcia mało się dzieje”): od »hundred« za progiem w zamieci zbliża się ciemna sylwetka
    # z rogami — ten sam kozioł; na »horns« staje w progu i wchodzi w światło pokoju (nie wyrasta spod podłogi)
    t_cien, t_prog = t_150 + 0.2, t_rog - 0.25
    noc = (0.17, 0.2, 0.32)
    kol_koz = noc if t < t_prog else (None if t > t_prog + 0.4 else tuple(lerp(a_, 1.0, ease(pr(t, t_prog, 0.4))) for a_ in noc))
    if t < t_prog:
        zb = ease(pr(t, t_cien, max(0.5, t_prog - t_cien)))
        koz = None if t < t_cien else K.lalka(
            st, t, "kozioł", "koziol", 250 + 8 * math.sin(t * 2.5), lerp(140, 350, zb), rzad="drzwi", y=lerp(585, 706, zb), flip=1,
            wejscie=False, hop=4, tint=(0.17, 0.2, 0.32), alpha=lerp(0.45, 0.95, zb), shadow=False, przod=lambda s: 30, tyl=lambda s: 60)
    else:
        koz = K.lalka(st, t, "kozioł", "koziol", gx, 380, flip=1 if (t < t_daje + 0.15 or t > t_wiesza + 0.15) else -1,
                      wejscie=False, hop=5 * (0 < idzie < 1 or 0 < niesie < 1 or 0 < wraca < 1),
                      tint=kol_koz,
                      przod=lambda s: (40 + 70 * siega) if t < t_daje + 0.15 else 70 + 80 * ease(pr(t, t_wiesza - 0.45, 0.35)),
                      tyl=lambda s: 60 + 30 * ease(pr(t, t_take, 0.5)), glebia=0.3)
    rzecz(st, t, "kubek kozła", J.kubek(), koz, 56, chwyt=(0.9, 0.4), reka="tyl", tint=kol_koz)
    if wraca >= 1:  # z powrotem przy garnku: bierze chochlę (z nią w dłoni zaczyna „b_nazwa”)
        rzecz(st, t, "chochla", J.chochla(), koz, 110, chwyt=(0.5, 0.1), rot=170)
    pod = ease(pr(t, t_take + 0.2, 0.6))  # dzieci pod stół
    puszcza = ease(pr(t, t_op + 0.25, 0.35))  # dziewczynka puszcza klamkę, kiedy drzwi ruszą
    K.lalka(st, t, "dziewczynka", "dziewczynka", lerp(lerp(300, 330, puszcza), 780, pod), 262, flip=1 if pod > 0 else -1,
            sink=0.22 * pod, glebia=0.1, przod=lambda s: 70 * (1 - puszcza) + 40 * _bump(t, t_rog + 0.1, 0.4))
    K.lalka(st, t, "chłopiec", "chlopiec", lerp(400, 900, pod), 248, flip=1 if pod > 0 else -1, sink=0.22 * pod, glebia=0.15)
    t_lap = t_rog + 0.35  # tata odwraca się do ściany i chwyta miotłę
    bierze = ease(pr(t, t_rog - 0.15, 0.5))
    tata = K.lalka(st, t, "tata", "tata", lerp(1000, 860, ease(pr(t, t_take, 0.6))), 390,
                   flip=1 if t_rog - 0.15 < t < t_lap + 0.15 else -1,
                   przod=lambda s: (w_zasiegu(s, (MIOTLA_X - 8, 470)) if t < t_lap else
                                    120 * ease(pr(t, t_take, 0.4)) * (1 - ease(pr(t, t_daje, 0.4)))) if bierze > 0 else 25,
                   glebia=0.6)
    if t < t_lap:
        miotla_pod_sciana(st, t)
    elif t < t_daje:
        rzecz(st, t, "miotła", J.miotla(), tata, 220, chwyt=(0.5, 0.25), rot=-20)
    elif t < t_wiesza:  # w dłoni kozła, w drodze do wieszaka
        rzecz(st, t, "miotła", J.miotla(), koz, 220, chwyt=(0.5, 0.25), rot=-10)
    else:  # miotła wisi na wieszaku
        K.uk(st, t).put("miotła", J.miotla(), 436, 262, P.miasto + 0.016, "rzecz", h=220, anchor=(0.5, 0.05), shadow=(3, 4, 6, 0.3))
    mama_z_recznikiem(st, t, lerp(880, 1080, ease(pr(t, t_take, 0.6))), flip=-1, przod=lambda s: 30 + 40 * ease(pr(t, t_rog, 0.4)))
    ucieka = pr(t, t_rog + 0.2, 0.7)  # kot spod pieca daje nogę, kiedy w progu stają rogi
    if ucieka < 1:
        K.uk(st, t).put("kot", J.kot(1 if ucieka > 0 else 0), lerp(930, 1350, ucieka), 708 - 80 * math.sin(math.pi * ucieka),
                        P.lalki + 0.012, "rzecz", h=70, anchor=(0.5, 1.0), sx=1)
    koniec(st, w, t, extra=(lerp(1, 0.8, sine), lerp(1, 0.86, sine), 1.0))


def s_b_nazwa(st, w, t, T):
    """Ciąg „b_prog”: kozioł z kubkiem i chochlą przy garnku, tata za stołem (już bez miotły), dzieci pod stołem, mama
    z ręcznikiem z prawej, miotła na wieszaku · od pierwszej klatki kozioł chlipie grzane wino prosto z chochli, dzieci
    wyglądają spod obrusa · »Joulupukki« CIĘCIE: na nitce zjeżdża tabliczka JOULUPUKKI · »Christmas goat« obok niej
    „= CHRISTMAS GOAT”; z drzwiczek pieca wypada drugi kozioł, tata podnosi ręce, mama okłada go ręcznikiem · gag: kozioł
    z garnkiem grzanego wina pod pachą idzie do drzwi i kłania się jak gość (tak zaczyna się „b_pytanie”)."""
    t_nf, t_jp, t_cg = sl("b_nazwa", "never"), sl("b_nazwa", "joulupukki"), sl("b_nazwa", "christmas")
    t_gag = po_kw("b_nazwa", 0.2)
    plany(st, t, "b_nazwa", (None, 700, 380, 1.25), ("joulupukki", 760, 370, 1.0))
    pokoj_sc(st, t, w, drzwi_k=1.0, sine=0.65, kot=False)
    snieg(st, t, 1.0, n=20, seed=7, wiatr=6.0, p=P.lalki + 0.03)
    stol_pokoju(st, t, w, garnek=1.0 if t < t_gag - 0.6 else 0.0)  # garnek jest albo na stole, albo pod pachą — nigdy dwa
    gx = lerp(700, 400, ease(pr(t, t_gag - 0.4, 1.2)))  # staje przy framudze: garnek pod pachą cały w kadrze (przy 300 wystawał za lewą krawędź)
    koz = K.lalka(st, t, "kozioł", "koziol", gx, 380, flip=1 if t < t_gag - 0.4 else -1,
                  przod=lambda s: (140 - 40 * math.sin(t * 6) * (t < t_nf + 2.5)) if t < t_gag - 0.6 else 70,
                  tyl=lambda s: 90 - 50 * ease(pr(t, 0.2, 0.6)),
                  # Gemini 4.12 (akt I 00:26–00:30 „powolne gesty kozłów przy stole”): od pierwszej klatki duży łyk z odchyleniem,
                  # na sięgającą rękę taty uchyla się z chochlą
                  lean=8 * _bump(t, t_gag + 0.9, 0.5) - 14 * _bump(t, 0.45, 0.7) + 12 * _bump(t, 1.75, 0.5), glebia=0.3)
    rzecz(st, t, "kubek kozła", J.kubek(), koz, 56, chwyt=(0.9, 0.4), reka="tyl")
    K.uk(st, t).put("miotła", J.miotla(), 436, 262, P.miasto + 0.016, "rzecz", h=220, anchor=(0.5, 0.05), shadow=(3, 4, 6, 0.3))
    zerka = 0.22 - 0.08 * ease(pr(t, 0.3, 0.4)) * (1 - ease(pr(t, t_cg + 0.2, 0.3)))  # dzieci wyglądają spod obrusa i chowają się
    K.lalka(st, t, "dziewczynka", "dziewczynka", 780, 262, flip=1, sink=zerka, glebia=0.1)
    K.lalka(st, t, "chłopiec", "chlopiec", 900, 248, flip=1, sink=zerka, glebia=0.15)
    if t < t_gag - 0.6:
        rzecz(st, t, "chochla", J.chochla(), koz, 110, chwyt=(0.5, 0.1), rot=170)
    else:
        rzecz(st, t, "garnek pod pachą", J.garnek(), koz, 80, chwyt=(0.045, 0.25), napis=True)
    # reżyser 3.12 (marker): „ten drugi kozioł ma wypaść z dziury w kominku na dole” — z drzwiczek paleniska pieca, w kłębie
    # sadzy; uwaga: „matka ma się przybliżyć w scenie i go bić ręcznikiem” — mama podchodzi i okłada go z bliska
    t_wy = t_cg - 0.25
    kurz_z_pieca(st, t, t_wy - 0.1, n=12)
    wy = pr(t, t_wy, 0.75)
    bije = t > t_wy + 0.9
    if wy > 0:
        u = ease_out(wy)
        K.lalka(st, t, "drugi kozioł", "koziol2", lerp(1200, 1265, u), lerp(110, 400, ease(min(1.0, wy * 1.3))), flip=-1, wejscie=False,
                y=lerp(562, STOPY, u) - 50 * math.sin(math.pi * u), lean=lerp(-75, 0, u) - 10 * bije,
                sink=0.12 * bije, przod=lambda s: 150 if bije else 60, tyl=lambda s: 140 if bije else 20, glebia=0.05)
    # reżyser 4.12 (akt I 0:32): „przesuń tę kobietę trochę w lewo, żeby było widać, jak ona bije tego drugiego kozła” — mama
    # zostaje z lewej strony kozła (wcześniej weszła na niego i zasłaniała go), przed nim w głębi: ręcznik spada na kozła
    podchodzi = ease(pr(t, t_wy + 0.3, 0.7))
    mama_z_recznikiem(st, t, lerp(1080, 1095, podchodzi), flip=1 if podchodzi > 0 else -1, glebia=0.12 * (podchodzi > 0),
                      lean=7 * abs(math.sin((t - t_wy) * 9)) * bije,
                      przod=lambda s: (60 + 90 * abs(math.sin((t - t_wy) * 9)) * bije) if podchodzi > 0 else 70)
    K.lalka(st, t, "tata", "tata", 860, 390, flip=-1 if t < t_wy + 0.2 else 1,
            przod=lambda s: 25 + 120 * ease(pr(t, t_wy + 0.3, 0.3)) + 110 * _bump(t, 1.6, 0.7) * (t < t_wy), tyl=lambda s: 20 + 110 * ease(pr(t, t_wy + 0.35, 0.3)), glebia=0.6)
    # obie tabliczki obok siebie jak równanie: druga nie zjeżdża przez pierwszą (przy jednym x zasłaniała ją w locie)
    podpis(w, t, "JOULUPUKKI", 500, 70, t_jp, 3.2)
    podpis(w, t, "= CHRISTMAS GOAT", 790, 70, t_cg, 2.4)
    koniec(st, w, t, extra=(0.8, 0.86, 1.0))


def s_b_pytanie(st, w, t, T):
    """Skok przed ten sam dom (z zewnątrz, w zamieci): od pierwszej klatki z otwartych drzwi wychodzi kozioł z garnkiem
    (jak w „b_nazwa” poszedł do drzwi) i wskakuje na sanie, za nim wybiega drugi kozioł · »greedy goat« kozły odjeżdżają
    saniami, garnek paruje · »kindest visitor« CIĘCIE: drzwi się zamykają (światło w progu gaśnie), świeczka w oknie migocze;
    kamera jedzie powoli do okna ze świecznikiem, a zamieć gęstnieje w wir (reżyser 4.12: do końca ujęcia coś się dzieje,
    nie stoi pusty dom) · »year« na nitce zjeżdża zawieszka „Finland, 1800s”, obraz gaśnie w śnieżnym wirze — bez kurtyny
    przed aktem I."""
    t_gg, t_kv, t_y = sl("b_pytanie", "greedy"), sl("b_pytanie", "kindest"), sl("b_pytanie", "year")
    jedzie = ease(pr(t, t_gg - 0.3, 3.4))  # kozły odjeżdżają saniami: kozioł z garnkiem powozi, drugi pcha (reżyser 3.12:
    sx = lerp(700, -260, jedzie)            # „bezalkoholowe, bo prowadzi sanie”)
    # reżyser 3.12: „w 1:00 zbliżenie na nich, po czym po 1 s oddalenie i podążenie kamerą za nimi” — 1,0 s osi: zbliżenie
    # na kozły na saniach; 2,0 s: kamera odjeżdża i jedzie za saniami (nie dalej niż brzeg dekoracji, Wytyczne 1.3);
    # potem CIĘCIE na drzwi domu, które się zamykają
    t1, t2, t_cut = rs("b_pytanie", 1.0), rs("b_pytanie", 2.0), t_kv + 0.6
    i_k = I["b_pytanie"]
    if t < t1:
        kam(st, t, i_k, 640, 380, 1.0 + 0.02 * t / t1, 0.8)
    elif t < t2:
        kam(st, t, i_k + 10, sx + 70, 470, 1.75 + 0.05 * pr(t, t1, t2 - t1), 0.8)
    elif t < t_cut:
        f = ease(pr(t, t2, 0.7))
        kam(st, t, i_k + 20, max(340.0, sx + 70), lerp(470, 400, f), lerp(1.8, 1.2, f), 0.8)
    else:
        f = ease(pr(t, t_cut + 0.15, max(1.0, T - t_cut - 0.15)))  # powoli do okna ze świecznikiem (x 450)
        kam(st, t, i_k + 30, lerp(640, 470, f), lerp(360, 430, f), lerp(1.3, 1.75, f), 0.8)
    wir = ease(pr(t, t_cut, max(1.0, T - t_cut)))
    dom_dzis_sc(st, t, w, zamiec=1.0 + 3.5 * wir)
    if wir > 0:  # wir śniegu przed domem: skok o 150 lat wstecz
        snieg(st, t, wir, n=int(150 * wir), seed=91, wiatr=10.0 + 8 * wir, p=P.lalki + 0.04)
    otwarte = 1 - ease(pr(t, t_cut, 0.6))
    if otwarte > 0:
        st.put(J.glow(), 640, 600, P.miasto + 0.002, w=260, anchor=(0.5, 0.5), mode="add", alpha=0.5 * otwarte, shadow=None,
               tint=(1.0, 0.8, 0.5))
    K.uk(st, t).put("sanie", J.sanie(), sx, 716, P.lalki + 0.016, "rzecz", h=120, anchor=(0.5, 1.0), sx=-1)
    # 4.12 (ciągłość z „b_nazwa”): kozły wychodzą z drzwi domu (x 640) — pierwszy z garnkiem wskakuje na sanie, drugi wybiega za nim
    wyj1, wyj2 = pr(t, 0.0, 0.7), ease(pr(t, 0.25, 0.75))
    x1 = lerp(600, sx - 20, ease(wyj1))
    y1 = lerp(STOPY, 650, ease(pr(wyj1, 0.5, 0.5))) - 40 * math.sin(math.pi * pr(wyj1, 0.5, 0.5))
    szk = K.lalka(st, t, "kozioł", "koziol", x1, 300, y=y1, flip=-1 if wyj1 >= 1 else 1, wejscie=False,
                  przod=lambda s: 80, hop=5 * (0 < wyj1 < 0.5))
    rzecz(st, t, "garnek", J.garnek(), szk, 80, chwyt=(0.045, 0.25), napis=True)
    K.lalka(st, t, "drugi kozioł", "koziol2", lerp(660, sx + 200, wyj2), 330, flip=-1 if wyj2 >= 1 else 1, wejscie=False,
            lean=-14 * (wyj2 >= 1), hop=5 * ((0 < jedzie < 1) or (0 < wyj2 < 1)), przod=lambda s: 90)
    if t > t_gg + 0.6:
        podpis(w, t, "HE'S DRIVING THE SLEIGH!", CX, 90, t_gg + 0.6, max(1.2, t_y - t_gg - 1.3))  # odjeżdża, zanim zjedzie „Finland, 1800s”
    mig = 0.25 + 0.2 * abs(noise(t, 77, 6.0))
    st.put(J.glow(), 450, 470, P.miasto + 0.003, w=200, anchor=(0.5, 0.5), mode="add", alpha=mig * pr(t, t_cut + 0.3, 0.3), shadow=None,
           tint=(1.0, 0.8, 0.5))
    podpis(w, t, "Finland, 1800s", CX, 40, t_y, T)
    koniec(st, w, t, dim=1 - 0.55 * ease(pr(t, t_y, 1.0)))


# ---------------------------------------------------------------- akt I · nuuttipukki w XIX w.

CHLOPCY = (("chlopak", "koziol", 380), ("chlopak2", "koziol2", 390), ("chlopak3", "koziol3_ok", 320), ("chlopak4", "koziol4", 370),
           ("chlopak5", "koziol5", 350))  # banda z XIX w.: ci sami chłopcy we „wies” i „stroj”, te same kozły od „drzwi” do „koniec1”


def s_wies(st, w, t, T):
    """Skok o 150 lat (ściemnienie, „Finland, 1800s”): droga przez wieś o zmierzchu, od pierwszej klatki piątka chłopaków dokazuje
    na drodze (ci sami, którzy w „stroj” przebierają się w oborze) · »Christmas ended« z drzwi chaty wylatuje choinka i ląduje
    w zaspie (13 stycznia wynosi się święta z domu), „JANUARY 13” · »young men« CIĘCIE bliżej: chłopcy zrywają się do biegu,
    pies na nich szczeka · »across Finland« szerzej: biegną w prawo do obory i znikają za prawą kulisą, pies za nimi ·
    »turned into goats« CIĘCIE na oborę: wrota trzaskają (BANG!), obora drży, z dachu sypie się śnieg · gag: pies podkula
    ogon i ucieka (YIP!). Reżyser 4.12: wcześniej chłopcy wyskakiwali zza zaspy już jako kozły, a w „stroj” przebierali się od
    nowa — teraz przebranie widać raz, w oborze."""
    t_ce, t_ym, t_ac, t_tg = (sl("wies", s_) for s_ in ("christmas", "young", "across", "turned"))
    t_bang = t_tg + 0.2
    plany(st, t, "wies", (None, lerp(560, 680, t / T), 380, 1.0), ("young", 420, 430, 1.4), ("across", 700, 400, 1.05),
          ("turned", 1000, 520, 1.5))
    drzy = ease(pr(t, t_bang, 0.15)) * (0.55 + 0.45 * abs(math.sin(t * 5.0)))
    wies_sc(st, t, w, slonce_k=1 - ease(pr(t, t_ce, 1.6)), obora=drzy)
    for n, x0 in enumerate((262, 1066, 650)):  # dym z kominów
        for j in range(3):
            f = (t * 0.25 + j / 3 + n * 0.2) % 1.0
            st.put(Z0.prop("kulka"), x0 + 20 * math.sin(t + j) + 30 * f, 470 - 200 * f - 60 * (n == 2), P.gory + 0.004 + 0.05 * (n == 2),
                   h=18 + 30 * f, anchor=(0.5, 0.5), alpha=0.35 * (1 - f) * bk(w, 0.5), tint=(0.85, 0.85, 0.9), shadow=None)
    # Gemini 3.12 („pusta wieś stoi, martwe sekundy”): na „Christmas ended” z drzwi chaty wylatuje choinka i ląduje w zaspie
    t_en = sl("wies", "ended") + 0.15
    f = pr(t, t_en, 0.9)
    if f > 0:
        st.put(J.choinka(), lerp(470, 330, f), lerp(600, 660, f) - 190 * math.sin(math.pi * f), P.miasto + 0.03 if f < 0.45 else P.droga + 0.03,
               h=lerp(170, 230, f), anchor=(0.5, 0.5), rot=lerp(0, -270, ease_out(f)), shadow=(4, 6, 6, 0.35))
        for n in range(7):  # śnieg pryska przy lądowaniu
            g = pr(t, t_en + 0.9, 0.6)
            if 0 < g < 1:
                st.put(Z0.prop("kulka"), 330 + (n - 3) * 30 * (0.5 + g), 676 - 90 * math.sin(math.pi * g) * (0.6 + 0.1 * n), P.droga + 0.031,
                       h=16, anchor=(0.5, 0.5), alpha=0.9 * (1 - g), tint=(1.0, 1.0, 1.0), shadow=None)
    podpis(w, t, "JANUARY 13", 640, 150, t_en + 0.55, max(0.4, t_ym - t_en - 0.9))
    # chłopcy: dokazują na drodze (podskoki, przepychanki) → na »young« zrywają się → biegną w prawo za kulisę (do obory)
    for n, (key, _po, h) in enumerate(CHLOPCY):
        x0 = 470 + 95 * n - 25 * (n % 2)
        t_b0 = t_ym - 0.15 + 0.07 * n  # zrywają się na »young« i znikają za prawą kulisą przed cięciem na oborę
        bieg = pr(t, t_b0, max(0.8, t_tg - 0.12 - t_b0))
        x = lerp(x0 + 18 * math.sin(t * (1.6 + 0.3 * n) + n), 1700 + 70 * n, bieg ** 1.5)
        K.lalka(st, t, f"chłopak {n + 1}", key, x, h, flip=1 if bieg > 0 else (1 if math.sin(t * 1.3 + n) > 0 else -1), wejscie=False,
                hop=(10 if bieg > 0 else 6 * abs(math.sin(t * (3.0 + 0.4 * n) + n))),
                przod=lambda s, n=n: 70 + 50 * math.sin(t * (2.2 + 0.5 * n) + 2 * n), glebia=0.1 * n)
    goni = pr(t, t_ac, 0.9)  # pies szczeka, biegnie za nimi kawałek, a na trzask wrót ucieka w lewo
    ucieka = pr(t, t_bang + 0.45, 1.1)
    px = lerp(lerp(900, 1180, ease(goni)), -200, ucieka)
    K.uk(st, t).put("pies", J.pies(1 if (0 < goni < 1 or ucieka > 0) else 0), px, 712, P.lalki + 0.01, "rzecz", h=110, anchor=(0.5, 1.0),
                    sx=-1 if ucieka == 0 else 1)
    if t_ym + 0.3 < t < t_tg:
        podpis(w, t, "WOOF!", 900, 400, t_ym + 0.3, max(0.6, t_tg - t_ym - 0.9))
    if t > t_bang:
        podpis(w, t, "BANG!", 1000, 300, t_bang, 1.1)
    if t > t_bang + 0.45:
        podpis(w, t, "YIP!", 1150, 430, t_bang + 0.45, 1.0)
    for n in range(10):  # śnieg zsypuje się z dachu drżącej obory
        g = pr(t, t_bang + 0.05 * n, 0.9)
        if 0 < g < 1:
            st.put(Z0.prop("kulka"), 860 + 30 * n + 8 * math.sin(n), lerp(470, 650, g * g), P.miasto + 0.011, h=12, anchor=(0.5, 0.5),
                   alpha=0.9 * (1 - g), tint=(1.0, 1.0, 1.0), shadow=None)
    koniec(st, w, t, extra=(1.0, lerp(1.0, 0.85, pr(t, t_ce, 2.0)), lerp(1.0, 0.92, pr(t, t_ce, 2.0))))


def chmura_siana(st, t, x, y, t0, dl=0.7, w=300, h=400, seed=0):
    """Kłąb siana i kurzu (jak bójka w kreskówce): zasłania lalkę, która w tym czasie się przebiera (reżyser 4.12: zmiana stroju
    nigdy na oczach widza bez osłony)."""
    f = pr(t, t0, dl)
    if not 0 < f < 1:
        return
    a = ease(min(1.0, f / 0.18)) * (1 - ease(max(0.0, (f - 0.7) / 0.3)))
    r = random.Random(seed)
    for n in range(16):
        dx, dy, hh = r.uniform(-0.5, 0.5) * w, r.uniform(-0.5, 0.5) * h, r.uniform(90, 150)
        st.put(Z0.prop("kulka"), x + dx + 10 * math.sin(t * 9 + n), y + dy + 8 * math.cos(t * 8 + n), P.lalki + 0.03 + 0.0002 * n,
               h=hh * (0.6 + 0.4 * a), anchor=(0.5, 0.5), alpha=0.97 * a, tint=(0.86, 0.74, 0.42), shadow=None)
    for n in range(6):  # źdźbła siana fruwają
        st.put(Z0.prop("kulka"), x + r.uniform(-0.7, 0.7) * w, y - 0.6 * h * f + r.uniform(-60, 60), P.lalki + 0.034, h=10,
               anchor=(0.5, 0.5), alpha=a, tint=(0.95, 0.82, 0.4), shadow=None)


def s_stroj(st, w, t, T):
    """Wnętrze tej obory, do której we „wies” wbiegli chłopcy: od pierwszej klatki ta sama piątka wpada z lewej (kierunek biegu
    jak we „wies”) i staje w kręgu latarni · chłopak 1 przebiera się na oczach widza: »inside out« kożuch obraca się futrem
    na wierzch (obrót lalki) · »birch bark« maska z kory opada na twarz · »horns« CIĘCIE: rogi zjeżdżają na nitce i wskakują
    na głowę, z belki sypie się siano — w kłębie siana dwaj chłopcy w głębi wychodzą już w strojach kozłów · po rogach
    szerzej: chłopak podskakuje i chwali się; w drugim kłębie przebierają się sąsiad i chłopak z prawej · »sauna whisk« CIĘCIE:
    pęk brzozowych witek przypina się jako ogon · gag: ogon-witka merda i chlasta sąsiada po nosie (OUCH!). Na końcu cała
    piątka w strojach kozłów, w których w „drzwi” maszeruje od domu do domu."""
    t_io, t_bb, t_h, t_sw = (sl("stroj", s_) for s_ in ("inside", "birch", "horns", "sauna"))
    t_gag = po_kw("stroj", 0.2)
    t_pk = t_h + 1.1  # Gemini 3.12 („strój statyczny, wolny”): po rogach CIĘCIE szerzej — chłopak podskakuje i chwali się, sąsiad wytyka
    plany(st, t, "stroj", (None, 640, 400, 1.15), ("inside", 640, 430, 1.6), ("birch", 655, 330, 2.0), ("horns", 655, 300, 1.75),
          (t_pk, 700, 420, 1.3), ("sauna", 590, 500, 1.6), (t_gag - 0.15, 720, 400, 1.15))  # ocena Gemini 3.12: zbliżenia na każdą część stroju
    obora_sc(st, t, w)
    # reżyser 3.12: rogi „nierówno położone na głowie — połóż równo” → rogi zjeżdżają na nitce dokładnie nad głowę, w tym
    # samym kącie, w którym siedzą na głowie (kapelusz „nad”); „dziwna zamiana stroju w 7:20” → cała rodzina kostiumu ma jedną
    # fakturę (zestaw_jp ziarno="koziol"): przy witce dochodzi tylko ogon, kożuch zostaje ten sam
    # rogi zjeżdżają dopiero, gdy maska już leży na twarzy (po wydłużeniach 3.12 okna nachodziły na siebie: lalka w kożuchu
    # bez kapelusza dostawała rogi „nad” → pusty wycinek kapelusza)
    t_r0 = max(t_h - 0.55, t_bb + 0.45)
    t_r1 = max(t_h + 0.15, t_r0 + 0.4)
    klucz = ("chlopak" if t < t_io + 0.25 else "chlopak_kozuch" if t < t_bb + 0.45 else "chlopak_maska" if t < t_r0
             else "chlopak_rogi" if t < t_sw + 0.5 else "koziol")
    kap = {"gdzie": "nad", "dy": 380 * (1 - ease_out(pr(t, t_r0, t_r1 - t_r0)))} if t_r0 <= t < t_r1 else None
    obrot = math.cos(math.pi * 2 * pr(t, t_io - 0.25, 0.5))
    smiga = _bump(t, t_gag + 0.3, 0.3)
    chwali = _bump(t, t_pk + 0.35, 0.35) + _bump(t, t_pk + 1.0, 0.35)
    wpada = [ease(pr(t, 0.0, 0.7 + 0.1 * n)) for n in range(5)]  # od pierwszej klatki wbiegają z lewej (ciąg biegu z „wies”)
    K.lalka(st, t, "chłopak 1", klucz, lerp(120, 640, wpada[0]), 380,
            flip=obrot if t_io - 0.25 < t < t_io + 0.25 else (1 if t < t_gag else -1 + 0.4 * smiga),
            przod=lambda s: 30 + 120 * _bump(t, t_pk + 0.6, 0.6), kapelusz=kap, hop=16 * chwali + 10 * (0 < wpada[0] < 1),
            lean=-6 * _bump(t, t_pk + 0.6, 0.6), wejscie=False)
    if t_bb - 0.4 < t < t_bb + 0.45:  # maska spada na twarz
        f = ease(pr(t, t_bb - 0.4, 0.85))
        st.put(J.maska_kora(), 655, lerp(-60, 352, f), P.lalki + 0.02, h=40, anchor=(0.5, 0.5), rot=20 * (1 - f))
    for n in range(8):  # siano sypie się z belki, kiedy rogi zjeżdżają na nitce
        f = pr(t, t_h - 0.5 + 0.07 * n, 1.2)
        if 0 < f < 1:
            st.put(Z0.prop("kulka"), 560 + 24 * n + 10 * math.sin(t * 3 + n), lerp(60, 700, f), P.lalki + 0.025, h=8, anchor=(0.5, 0.5),
                   tint=(0.9, 0.78, 0.4), shadow=None)
    if t_sw - 0.5 < t < t_sw + 0.5:  # witka leci i przypina się
        f = ease(pr(t, t_sw - 0.5, 0.9))
        st.put(J.witka(), lerp(1100, 600, f), lerp(300, 560, f) - 80 * math.sin(math.pi * f), P.lalki + 0.02, h=70, anchor=(0.5, 0.5),
               rot=360 * f)
    # dwa kłęby siana: w głębi z lewej (na »horns«, kiedy z belki sypie się siano) i z prawej (po przechwałkach, przed gagiem)
    t_ch1, t_ch2 = t_h - 0.2, t_pk + 0.35
    przebrani = lambda n: t >= (t_ch1 if n in (2, 4) else t_ch2) + 0.35
    for n, x_, gl, fl in ((1, 860, 0.0, -1), (2, 250, -0.6, 1), (3, 1060, -0.7, -1), (4, 400, -0.8, 1)):
        key = CHLOPCY[n][1] if przebrani(n) else CHLOPCY[n][0]
        stoi = wpada[n] >= 1
        if n == 1:
            K.lalka(st, t, "chłopak 2", key, lerp(340, x_, wpada[n]), 390, flip=fl if stoi else 1, wejscie=False,
                    lean=-14 * smiga + 8 * _bump(t, t_ch2 + 0.9, 0.5),
                    przod=lambda s: 20 + 80 * _bump(t, t_ch2 + 0.9, 0.7), hop=8 * _bump(t, t_ch2 + 1.0, 0.3) + 10 * (not stoi))
        else:
            # Gemini 4.12 (próbka, akt I 00:50–00:58): „zbyt długie stanie i machanie ręką w jednej linii” — zamiast stałego
            # machania każdy reaguje na kolejną część stroju (obrót kożucha, maska, rogi, wyskok z siana): ręce w górę i podskok
            reakcja = sum(_bump(t, t0 + 0.07 * n, 0.4) for t0 in (t_io + 0.15, t_bb + 0.1, t_h + 0.1, t_ch2 + 0.45))
            K.lalka(st, t, f"chłopak {n + 1}", key, lerp(x_ - 520, x_, wpada[n]), CHLOPCY[n][2], flip=fl if stoi else 1, wejscie=False,
                    przod=lambda s, n=n, r=reakcja: 30 + 140 * min(1.0, r), hop=10 * (not stoi) + 14 * min(1.0, reakcja), rzad="lalki", glebia=gl)
    chmura_siana(st, t, 325, 520, t_ch1, w=330, h=420, seed=1)
    chmura_siana(st, t, 960, 520, t_ch2, w=330, h=440, seed=2)
    if t > t_gag + 0.3:
        podpis(w, t, "OUCH!", 860, 170, t_gag + 0.3, 1.4)
    koniec(st, w, t)


def s_drzwi(st, w, t, T):
    """Skok: noc, pierwszy dom — ta sama piątka kozłów co w oborze („stroj”), w tych samych strojach; od pierwszej klatki brną
    przez zaspy pod chatę (prowadzi kozioł z kijem, najmniejszy w środku) · »marched« dochodzą do drzwi · »pounding« kozioł trzy razy
    wali końcem kija w drzwi (w rytm PUK-PUK-PUK), drzwi drżą · »demanding« CIĘCIE: drzwi otwierają się do końca, z ciemnego
    otworu wychodzi gospodarz i podsuwa kozłom talerz z ośćmi · gag: z dachu zsuwa się czapa śniegu prosto na kozły.
    Reżyser 3.12 (markery): 2,67 s „tu masz uderzać tym końcem patyka” — koniec kija trafia w lewą górną część skrzydła
    przy każdym uderzeniu; 4,07 s „otwórz drzwi do końca, po czym ma z nich wyjść ten gość” — skrzydło do końca, gospodarz
    najpierw w progu (plan chaty, z ciemności otworu), potem schodzi z progu do rzędu lalek (Wytyczne 1.2, 1.32)."""
    t_m, t_p, t_d = sl("drzwi", "marched"), sl("drzwi", "pounding"), sl("drzwi", "demanding")
    t_gag = po_kw("drzwi", 0.3)
    plany(st, t, "drzwi", (None, 600, 380, 1.0), ("demanding", 560, 420, 1.35))
    puk = puk_puls(t, t_p)  # te same trzy uderzenia co efekt puk3_mocno na »pounding«
    drzwi_k = ease(pr(t, t_d, 0.6))
    dx, dy = chata_sc(st, t, w, czapa=pr(t, t_gag, 0.9), drzwi_k=drzwi_k + 0.04 * puk, czapa_w_lewo=True)
    idzie = ease(pr(t, 0.0, t_m + 1.1))  # w marszu od pierwszej klatki (reżyser 4.12: bez pustej sceny na początku)
    gotow = ease(pr(t, t_p - 0.45, 0.35)) * (1 - ease(pr(t, t_p + 0.75, 0.45)))  # kij w pozycji do pukania
    for n, (key, x1, h) in enumerate((("koziol", 385, 370), ("koziol3_ok", 285, 320), ("koziol4", 190, 380), ("koziol2", 85, 390),
                                       ("koziol5", -20, 350))):
        sink = 0.12 * ease(pr(t, t_gag + 0.4, 0.4))
        if n == 0:  # dłoń: opuszczona → zamach → uderzenie (cel liczony od barku; koniec kija w drzwiach przy puk = 1)
            reka = lambda s, g=gotow, u=puk: (s["bark_przod"][0] + lerp(40, lerp(64, 90, u), g),
                                              s["bark_przod"][1] + lerp(100, lerp(85, 76, u), g))
            szk = K.lalka(st, t, "kozioł 1", key, lerp(x1 - 250, x1, idzie), h, flip=1, hop=4 * (0 < idzie < 1), przod=reka,
                          lean=4 * puk, sink=sink)
            rzecz(st, t, "kij", J.kij(), szk, 150, chwyt=(0.5, 0.72), rot=lerp(-8, lerp(62, 101, puk), gotow))
        else:
            K.lalka(st, t, f"kozioł {n + 1}", key, lerp(x1 - 250 - 30 * n, x1, idzie), h, flip=1, hop=4 * (0 < idzie < 1),
                    przod=lambda s: 90, sink=sink)
    wyj = pr(t, t_d + 0.3, 1.2)
    if wyj > 0:  # gospodarz: z ciemnego otworu na próg (plan chaty), potem schodzi z progu do rzędu lalek i rośnie
        # reżyser 4.12 (akt I 1:04): „przesuń tego gościa z tacą na wierzch, żeby tę tacę było widać, a nie że on jest za
        # kozłami” — kończy przed kozłami (plan przed rzędem lalek), staje dalej w prawo, a talerz trzyma w wolnym miejscu
        f = ease(wyj)
        p_ = lerp(P.miasto + 0.011, P.lalki + 0.032, f)
        jasn = 0.3 + 0.7 * ease(pr(wyj, 0.0, 0.3))  # wyłania się z ciemności otworu w światło latarni
        g = K.lalka(st, t, "gospodarz", "gospodarz", lerp(dx, 720, f), lerp(232, 380, f), y=lerp(712, STOPY, f), flip=-1,
                    wejscie=False, hop=5 * (0 < wyj < 1), rzad="sciana", glebia=(p_ - P.miasto) / 0.003,
                    przod=lambda s: 40 + 70 * ease(pr(wyj, 0.55, 0.45)) + 8 * math.sin(t * 7) * (wyj >= 1), tint=(jasn, jasn, jasn))
        rzecz(st, t, "talerz z ośćmi", J.talerz_osci(), g, 64 * lerp(232, 380, f) / 380, chwyt=(0.15, 0.5), z=0.2)
    spada = pr(t, t_gag + 0.45, 0.3)  # czapa zsunięta z lewej połaci (chata_sc) spada z okapu jako kupa śniegu
    if spada > 0:  # ląduje na kozłach: przykrywa ich do ramion, wystają rogi i maski
        st.put(J.kupa_sniegu(), 215, lerp(520, 716, spada * spada) + 10 * _bump(t, t_gag + 0.8, 0.12), P.lalki + 0.03, w=600,
               anchor=(0.5, 1.0), shadow=(3, 5, 7, 0.3))
    if t > t_gag + 0.75:
        podpis(w, t, "FLUMP!", 300, 200, t_gag + 0.75, 1.0)
    koniec(st, w, t, extra=(0.86, 0.9, 1.0))


def s_stol(st, w, t, T):
    """Skok do środka tej samej chaty („drzwi”): od pierwszej klatki dwa kozły z bandy otrzepują się ze śniegu, który spadł
    na nich z dachu (FLUMP!), i siadają do resztek uczty · izba, stół z resztkami (szynka, zapiekanki, śledź), beczka ·
    »drink« kozioł chwyta dzban ze stołu i pije ·
    potem odrzuca pusty dzban za stół, obraca się i przechodzi za stołem do beczki, kamera jedzie za nim · »dregs«
    przechyla beczkę i wlewa w siebie mętny osad · gag: beknięcie gasi świecę na stole (BURP!).
    Reżyser 3.12 (marker 3,67 s, »dregs«): „on ma przejść z jednego miejsca na drugie, a nie przeteleportować się”."""
    t_dr, t_dg = sl("stol", "drink"), sl("stol", "dregs")
    t_gag = po_kw("stol", 0.1)  # Gemini 4.12 („nie ciągnij BURP”): beknięcie zaraz po kwestii, ujęcie krótsze o 1,1 s
    t_most, t_sth = sl("stol", "most"), sl("stol", "something")
    t_w0, t_w1 = t_dr + 0.85, t_dg + 0.05  # przejście od stołu do beczki (reżyser 3.12: nie teleport)
    plany(st, t, "stol", (None, 560, 400, 1.1), ("most", 330, 470, 1.6), ("drink", 560, 450, 1.6),
          ("bottom", 1040, 560, 1.9), (t_gag - 0.1, 800, 480, 1.7))  # ocena Gemini 3.12: częstsze cięcia, drobne rekwizyty;
    # gag: kadr na świecę bez ręki drugiego kozła z szynką wystającej zza lewej krawędzi
    if t_w0 <= t < sl("stol", "bottom"):  # kamera jedzie za kozłem od stołu do beczki (ciąg dalszy planu »drink«)
        f = ease(pr(t, t_w0, t_w1 - t_w0 + 0.2))
        kam(st, t, I["stol"] + int(t_dr * 10), lerp(560, 980, f), lerp(450, 420, f),
            lerp(1.6, 1.5, f) * (1 + 0.025 * min(1.0, (t - t_dr) / 4.0)), 0.8)
    izba_jp(st, t, w, v=1)
    blat = stol_izby(st, t, w, 520)
    kradnie = ease(pr(t, t_most, 0.5))
    otrz = 8 * math.sin(t * 22) * (1 - ease(pr(t, 0.0, 0.9)))  # otrzepuje się
    k2 = K.lalka(st, t, "drugi kozioł", "koziol3_ok", 340, 330, flip=1, przod=lambda s: 60 + 60 * kradnie - 50 * _bump(t, t_sth + 0.3, 0.3),
                 lean=-10 * _bump(t, t_sth + 0.3, 0.3) + otrz, glebia=0.2, wejscie=False)
    if kradnie > 0:
        rzecz(st, t, "kość szynki", J.kosc_szynki(), k2, 36, chwyt=(0.85, 0.45))
    for n in range(14):  # śnieg z „drzwi” (FLUMP!) sypie się z kożuchów i rogów (ciągłość: weszli prosto spod czapy śniegu)
        g = pr(t, 0.05 * (n % 7), 0.8)
        if 0 < g < 1:
            x_ = (340 if n < 7 else 520) + (n % 7 - 3) * 14
            st.put(Z0.prop("kulka"), x_ + 6 * math.sin(t * 9 + n), lerp(330 + 10 * (n % 3), 700, g * g), P.lalki + 0.025, h=11,
                   anchor=(0.5, 0.5), alpha=0.95 * (1 - g), tint=(1.0, 1.0, 1.0), shadow=None)
    swieca_k = 1 - pr(t, t_gag + 0.1, 0.15)
    swieca_k *= bk(w, 0.6) >= 1  # świeca staje, kiedy stół już stoi
    if bk(w, 0.6) >= 1:
        st.put(J.swieca(), 760, blat + 2, P.lalki + 0.022, h=60, anchor=(0.5, 1.0), shadow=(2, 3, 4, 0.3), alpha=1.0)
    if swieca_k > 0:
        st.put(J.glow(), 760, blat - 56, P.lalki + 0.023, w=240, anchor=(0.5, 0.5), mode="add", alpha=0.45 * swieca_k, shadow=None,
               tint=(1.0, 0.8, 0.5))
    gosp = K.lalka(st, t, "gospodyni", "gospodyni2", 180, 360, flip=1, przod=lambda s: 40 + 110 * _bump(t, t_sth + 0.25, 0.3))
    rzecz(st, t, "łyżka", J.lyzka_drewniana(), gosp, 70, chwyt=(0.5, 0.9), rot=-90 + 60 * _bump(t, t_sth + 0.25, 0.3))
    if t > t_sth + 0.3:
        podpis(w, t, "THWACK!", 330, 200, t_sth + 0.3, 1.0)
    idzie = ease(pr(t, t_w0, t_w1 - t_w0))
    przy_beczce = t >= t_w1
    if t < t_w0:
        reka = 80 + 60 * ease(pr(t, t_dr, 0.4)) - 40 * _bump(t, t_dr + 0.9, 0.5)
    elif not przy_beczce:  # zamach za siebie (rzut dzbanem), potem ręka do przodu w marszu
        reka = 150 * _bump(t, t_w0 + 0.05, 0.2) + 60 * ease(pr(t, t_w0 + 0.2, 0.3))
    else:
        reka = 100
    koz = K.lalka(st, t, "kozioł", "koziol", lerp(520, 930, idzie), 380, flip=lerp(-1, 1, ease(pr(t, t_w0 + 0.1, 0.25))),
                  wejscie=False, hop=8 * (0 < idzie < 1), lean=(26 * ease(pr(t, t_dg, 0.6)) if przy_beczce else 0.0) - otrz,
                  przod=lambda s: reka, glebia=lerp(0.4, 0.0, idzie))
    if t_dr < t < t_w0 + 0.05:
        rzecz(st, t, "dzban", J.dzban(2), koz, 70, chwyt=(0.88, 0.4))
    lot = pr(t, t_w0 + 0.05, 0.45)
    if 0 < lot:  # pusty dzban leci za siebie i spada za stół (dźwięk dzban_upadek)
        st.put(J.dzban(2), lerp(470, 330, lot), lerp(470, blat + 60, lot) - 150 * math.sin(math.pi * lot), P.lalki + 0.012, h=70,
               anchor=(0.5, 0.5), rot=-540 * lot, shadow=(2, 3, 4, 0.3))
    if przy_beczce:  # strumień osadu z czopu
        for n in range(4):  # mętny osad z czopu beczki leci do maski kozła
            f = (t * 2.2 + n / 4) % 1.0
            st.put(Z0.prop("kulka"), lerp(1068, 1010, f), 630 - 40 * math.sin(math.pi * f), P.lalki - 0.01, h=10, anchor=(0.5, 0.5),
                   tint=(0.6, 0.45, 0.25), shadow=None, alpha=pr(t, t_dg, 0.3))
    if t > t_gag:
        podpis(w, t, "BURP!", 1000, 180, t_gag, 1.2)
    koniec(st, w, t, dim=1 - 0.15 * (1 - swieca_k))


def s_psoty(st, w, t, T):
    """Skok na podwórze tej samej chaty: od pierwszej klatki dwa kozły z bandy wylatują z prawej (wyrzuceni z izby po
    beknięciu) i lądują w śniegu; za nimi wybiega ten sam gospodarz co w „drzwi”, z miotłą · »troublemakers« kozioł wpada
    na stos drew, polana lecą · »mischief« CIĘCIE: sanie same suną
    z górki · »turned away« gospodarz z miotłą goni kozły w zaspę · gag: gospodarz odbija się z biegu i wskakuje łukiem na
    przejeżdżające sanie, odjeżdża, wymachując miotłą (reżyser 4.12).
    Reżyser 3.12 (marker 5,30 s): „podnieś sanki, żeby było widać te szyny” — sanie wyżej, płozy nad rampą."""
    t_tm, t_mi, t_ta = sl("psoty", "troublemakers"), sl("psoty", "mischief"), sl("psoty", "turned")
    t_gag = po_kw("psoty", 0.2)
    plany(st, t, "psoty", (None, 600, 400, 1.0), ("troublemakers", 340, 560, 1.6), ("mischief", 980, 560, 1.5),
          ("turned", 600, 400, 1.05), (t_gag, 430, 430, 1.3))  # ocena Gemini 3.12: częstsze cięcia
    podworze_sc(st, t, w)
    sypie = pr(t, t_tm, 0.9)
    K.uk(st, t).put("stos drew", J.stos_drew(), 330, 712, P.most + 0.01, "dekoracja", h=190 * (1 - 0.5 * ease(sypie)), anchor=(0.5, 1.0),
                    sy=1.0, shadow=(3, 4, 6, 0.3))
    for n in range(6):
        f = pr(t, t_tm + 0.06 * n, 0.8)
        if f > 0:
            st.put(J.polano(), 330 + (n - 2.5) * 50 + 140 * f * (1 if n % 2 else -1), 560 - 160 * math.sin(math.pi * min(f, 1)) + 140 * f,
                   P.most + 0.02, h=26, anchor=(0.5, 0.5), rot=300 * f * (1 if n % 2 else -1))
    v = (1150 - 420) / max(0.5, t_gag + 0.2 - t_mi)  # sanie mijają gospodarza dokładnie w chwili gagu i jadą dalej w lewo
    sx = 1150 - v * max(0.0, t - t_mi)
    zj = clamp((1150 - sx) / 500)
    PLOZY = 50  # reżyser 3.12 (marker 5,30 s): „podnieś sanki, żeby było widać te szyny” — płozy nad rampą
    st.put(J.sanie(), sx, 712 - PLOZY - 70 * (1 - zj), P.lalki + 0.015, h=110, anchor=(0.5, 1.0), rot=-8 * (1 - zj), sx=-1)
    goni = ease(pr(t, t_ta, 1.6))
    for n, key in enumerate(("koziol4", "koziol5")):
        lot = pr(t, 0.12 * n, 0.75)  # wylatują zza prawej kulisy łukiem i lądują w śniegu
        x_ = lerp(1450 + 60 * n, 620 + 140 * n, ease_out(lot))
        K.lalka(st, t, f"kozioł {n + 1}", key, lerp(x_, -200 + 140 * n, goni), 370 + 10 * n, flip=-1, wejscie=False,
                hop=8 * (0 < goni < 1), lift=160 * math.sin(math.pi * lot) if lot < 1 else 0.0,
                lean=lerp(-50, 0, ease(lot)) + 12 * _bump(t, 0.75 + 0.12 * n, 0.3), sink=0.1 * _bump(t, 0.75 + 0.12 * n, 0.35))
    K.uk(st, t).put("pies", J.pies(1 if goni > 0 else 0), lerp(880, -120, goni), 712, P.lalki + 0.012, "rzecz", h=110, anchor=(0.5, 1.0),
                    sx=-1)
    if t_tm < t < t_ta:
        podpis(w, t, "WOOF! WOOF!", 880, 400, t_tm + 0.2, 1.6)
    # reżyser 4.12 (akt I 1:17): „ten gość z miotłą wskakuje na sanki” — wcześniej po prostu pojawiał się na saniach; teraz
    # odbija się z biegu łukiem na przejeżdżające sanie (ląduje na nich w chwili, w której sanie go mijają) i odjeżdża,
    # wymachując miotłą jak szablą
    t_j0, t_j1 = t_gag - 0.35, t_gag + 0.12

    def x_biegu(tt):
        return lerp(lerp(1420, 1000, ease(pr(tt, 0.35, 0.8))), 380, ease(pr(tt, t_ta, 1.6)))

    def x_sanek(tt):
        return 1150 - v * max(0.0, tt - t_mi)

    skacze = pr(t, t_j0, t_j1 - t_j0)
    if t < t_j0:
        wbiega = ease(pr(t, 0.35, 0.8))
        g = K.lalka(st, t, "gospodarz", "gospodarz", x_biegu(t), 380, flip=-1, wejscie=False,
                    hop=6 * (0 < goni < 1 or 0 < wbiega < 1), przod=lambda s: 120 + 30 * math.sin(t * 10),
                    sink=0.06 * _bump(t, t_j0 - 0.12, 0.2))  # przysiad przed skokiem
        rzecz(st, t, "miotła", J.miotla(), g, 200, chwyt=(0.5, 0.2), rot=-140)
    else:  # skok łukiem na sanie, potem jazda
        x_ = lerp(x_biegu(t_j0), x_sanek(t_j1), ease(skacze)) if skacze < 1 else sx
        y_ = lerp(STOPY, 640 - PLOZY, ease(skacze)) - 130 * math.sin(math.pi * skacze) + 10 * _bump(t, t_j1, 0.15)
        g = K.lalka(st, t, "gospodarz", "gospodarz", x_, 380, y=y_, flip=-1, wejscie=False, lean=-12 * math.sin(math.pi * skacze),
                    przod=lambda s: 165 if skacze < 1 else 150 + 25 * math.sin(t * 9), tyl=lambda s: 150 if skacze < 1 else 120)
        rzecz(st, t, "miotła", J.miotla(), g, 200, chwyt=(0.5, 0.2), rot=-140 + 70 * ease(skacze) + 25 * math.sin(t * 9) * (skacze >= 1))
    koniec(st, w, t, extra=(0.86, 0.9, 1.0))


def s_maska(st, w, t, T):
    """Chata nocą z bliska, drzwi i latarnia · »Nobody« kozioł łapie się za maskę z kory, po chwili zrywa ją i wyrzuca łukiem
    za siebie w lewo — pod maską twarz sąsiada · »neighbour« CIĘCIE: gospodarz w drzwiach mruży oczy — tabliczka „MATTI?!”
    · »mask« kozioł zasłania twarz dłonią i ucieka · gag: MATTI?! (inscenizacja; źródła: przebrani zostawali anonimowi).
    Reżyser 3.12 (marker 0,87 s): „zrób, żeby złapał się za maskę i ją po chwili wyrzucił za siebie w lewo”; uwaga: „znowu
    zmieniłeś mu ubiór w trakcie ujęcia” — lalka z maską i bez maski to ta sama rodzina ziarna („koziol”), kożuch się nie zmienia."""
    t_nb, t_ng, t_mk = sl("maska", "nobody"), sl("maska", "neighbour"), sl("maska", "mask")
    plany(st, t, "maska", (None, 560, 430, 1.55), ("neighbour", 520, 420, 1.85))
    dx, dy = chata_sc(st, t, w, czapa=1.0, drzwi_k=0.45, v=1, drzewa=(6, 7))
    t_lap, t_zd, t_rz = t_nb + 0.05, t_nb + 0.75, t_nb + 1.05  # dłoń do maski · zrywa · wyrzuca
    ucieka = ease(pr(t, t_mk + 0.3, 1.0))
    bez = t >= t_zd

    def reka(s):  # cel dłoni przedniej ręki (od barku), łuk zamachu liczony biegunowo wokół barku
        S = s["bark_przod"]
        R0 = (S[0] + 25, S[1] + 118)
        F = s["punkt"](178, 150)
        if t < t_zd:
            f = ease(pr(t, t_lap, 0.25))
            return (lerp(R0[0], F[0], f), lerp(R0[1], F[1], f))
        if t < t_zd + 0.12:
            f = ease(pr(t, t_zd, 0.12))
            return (lerp(F[0], S[0] + 95, f), lerp(F[1], S[1] + 10, f))
        if t < t_rz:  # łuk do przodu → nad głowę → za siebie
            f = ease(pr(t, t_zd + 0.12, t_rz - t_zd - 0.12))
            a0, a1 = math.atan2(10, 95), math.atan2(-100, -50)
            a = lerp(a0, a1, f)  # kąt maleje: przód → pion (−π/2) → za głowę
            r_ = lerp(math.hypot(95, 10), math.hypot(50, 100), f)
            return (S[0] + r_ * math.cos(a), S[1] + r_ * math.sin(a))
        if t < t_mk:
            f = ease(pr(t, t_rz, 0.4))
            return (lerp(S[0] - 50, R0[0], f), lerp(S[1] - 100, R0[1], f))
        f = ease(pr(t, t_mk, 0.25))  # zasłania twarz dłonią i tak ucieka
        return (lerp(R0[0], F[0], f), lerp(R0[1], F[1], f))

    szk = K.lalka(st, t, "kozioł", "koziol_bez" if bez else "koziol", lerp(360, 1500, ucieka), 380, flip=1, przod=reka,
                  hop=8 * (0 < ucieka < 1))
    if szk is not None and t_zd <= t < t_rz:
        rzecz(st, t, "maska z kory", J.maska_kory(), szk, 62, chwyt=(0.5, 0.5), rot=lerp(0, -160, pr(t, t_zd + 0.12, t_rz - t_zd)))
    lot = pr(t, t_rz, 0.7)
    if szk is not None and 0 < lot < 1:  # maska leci łukiem za plecy, w lewo za kadr
        S = szk["bark_przod"]
        st.put(J.maska_kory(), lerp(S[0] - 50, S[0] - 620, lot), S[1] - 100 - 140 * math.sin(math.pi * lot * 0.8) + 260 * lot * lot,
               P.lalki + 0.02, h=62, anchor=(0.5, 0.5), rot=-160 - 720 * lot, shadow=(2, 3, 4, 0.3))
    K.lalka(st, t, "sąsiad w drzwiach", "gospodarz2", dx + 30, 380, flip=-1, wejscie=False, lean=10 * ease(pr(t, t_ng, 0.4)), glebia=-0.5)
    podpis(w, t, "MATTI?!", dx + 30, 120, t_ng + 0.3, 2.2)
    koniec(st, w, t, extra=(0.86, 0.9, 1.0))


def s_foto(st, w, t, T):
    """Podwórze w wiosce w 1928, w dzień: spichlerz na palach, studnia z żurawiem · trzy inne kozły (runo szare, płowe i białe;
    maski z kory z rumieńcami, z łyka, ze skóry) pozują przed aparatem na statywie, obok ludoznawca w meloniku · »1928« nad
    sceną zjeżdża na nitkach pusta rama fotografii · »camera« BŁYSK magnezji z lampy aparatu: zdjęcie nuuttipukki z 1928 na
    cały kadr ok. 1,8 s (dziś karta zastępcza — prawdziwe zdjęcie po zgodzie reżysera na pobranie; Gemini: ostry akcent 1–2 s)
    · »anyway« CIĘCIE: z powrotem w teatrze, kozioł zasłania twarz · gag: kozioł z dzwonkiem pozuje z ręką na biodrze,
    „CHEESE!”.
    Reżyser 3.12: „ujęcie ze zdjęciem trochę dłużej i mega flesz na ekranie” — flesz bieli cały kadr (0,1 s pełnej bieli,
    potem z bieli wyłania się fotografia), fotografia stoi ok. 2,6 s — przez »anyway« — i dopiero wtedy cięcie do teatru."""
    t_19, t_cam, t_any = sl("foto", "nineteen"), sl("foto", "camera"), sl("foto", "anyway")
    t_wr = t_cam + 3.0  # koniec fotografii: powrót do teatru (było t_cam + 1,85; reżyser 3.12: „trochę dłużej”)
    t_gag = max(po_kw("foto", 0.2), t_wr + 0.5)
    plany(st, t, "foto", (None, 640, 400, 1.05), (t_wr, 520, 420, 1.3))
    foto_sc(st, t, w)
    J.hang(st, J.rama_foto(), 640, 60, P.rekwizyty + 0.01, ease(pr(t, t_19, 0.8)) * (1 - pr(t, t_wr + 0.15, 0.4)), t, 520, w=340,
           drop=460, sway=0.5, strings=(0.15, 0.85))
    K.lalka(st, t, "kozioł 1928 a", "koziol6", 300, 380, flip=1, przod=lambda s: do_twarzy(s, ease(pr(t, t_wr, 0.3))))
    K.lalka(st, t, "kozioł 1928 b", "koziol7", 470, 400, flip=1, przod=lambda s: 40 + 20 * ease(pr(t, t_gag, 0.3)),
            tyl=-30 * ease(pr(t, t_gag, 0.3)))
    K.lalka(st, t, "kozioł 1928 c", "koziol8", 620, 350, flip=1, przod=lambda s: 30)
    K.uk(st, t).put("aparat", J.aparat_statyw(), 1000, 716, P.lalki + 0.01, "rzecz", h=300, anchor=(0.5, 1.0), sx=-1)
    K.lalka(st, t, "ludoznawca", "ludoznawca", 1130, 370, flip=-1, przod=lambda s: 150 * _bump(t, t_cam, 0.5) + 40)
    blysk(st, 1020, 450, P.rekwizyty + 0.02, t, t_cam, r=1400, dl=0.25)
    if t_cam + 0.05 < t < t_wr:  # papierowa „fotografia” w sepii: ten sam kadr zatrzymany błyskiem (Gemini 3.12: zamiast
        x0, kx, y0, ky = _ekran(st, 0.97)  # planszy zastępczej; prawdziwe zdjęcie z 1928 tylko po zgodzie reżysera na pobranie)
        zoom = 1.0 + 0.07 * pr(t, t_cam, t_wr - t_cam)
        na = lambda sx_, sy_: ((CX + (sx_ - CX) * zoom - x0) / kx, (360 + (sy_ - 360) * zoom - y0) / ky)
        st.put(J.foto_sepia(), *na(640, 360), 0.97, w=1280 / kx * zoom, anchor=(0.5, 0.5), shadow=None)
        # Gemini 3.12 („Tammela, 1928 wygląda jak szara plansza zastępcza”): na fotografii jest też tło podwórza — las, chata,
        # spichlerz na palach i brzoza, wyblakłe w sepii, jak na starej odbitce
        sep = (0.66, 0.54, 0.4)
        for n, (spr, sx_, sy_, kw) in enumerate(((J.brzeg_swierki(), 640, 470, dict(w=1150)), (J.dom_wsi(7), 250, 476, dict(w=300)),
                                                  (J.aitta(2), 1060, 520, dict(h=290)), (J.brzoza(3), 185, 606, dict(h=470)))):
            kw = {k_: v_ / (kx if k_ == "w" else ky) * zoom for k_, v_ in kw.items()}
            st.put(spr, *na(sx_, sy_), 0.9702 + 0.0001 * n, anchor=(0.5, 1.0), shadow=None, tint=sep, alpha=0.85, **kw)
        for n, (key, sx_, hh) in enumerate((("koziol6", 430, 420), ("koziol7", 640, 450), ("koziol8", 850, 390))):
            f = J.figura(key)
            st.put(f.body, *na(sx_, 600), 0.971 + 0.001 * n, h=hh * f.ch / f.wys / ky * zoom, anchor=(0.5, f.stopa / f.ch),
                   tint=(0.8, 0.66, 0.48), shadow=None)
    if t_cam <= t < t_cam + 0.45:  # mega flesz: cały kadr biały, potem biel gaśnie i odsłania fotografię
        x0, kx, y0, ky = _ekran(st, 0.985)
        st.put(J.biel(), (CX - x0) / kx, (360 - y0) / ky, 0.985, w=1400 / kx, anchor=(0.5, 0.5), shadow=None,
               alpha=1.0 if t < t_cam + 0.1 else 1 - ease(pr(t, t_cam + 0.1, 0.35)))
    if t > t_gag:
        podpis(w, t, "CHEESE!", 470, 160, t_gag, 1.6)
    koniec(st, w, t)


def _ekran(st, p):
    a0, ax, ay = st.cam.screen(0, 0, p), st.cam.screen(1, 0, p), st.cam.screen(0, 1, p)
    return a0[0], ax[0] - a0[0], a0[1], ay[1] - a0[1]


def s_koniec1(st, w, t, T):
    """Zamarznięte jezioro nocą · »pushy goat« kozły idą po lodzie z dzbanami · »gift-giver« CIĘCIE: zorza rozwija się na
    nitkach · »bishop« CIĘCIE: na horyzoncie zamiast księżyca wschodzi sylwetka mitry · kurtyna aktu zasuwa się w pauzie
    (render), na niej „Act 2 · Who was the real Saint Nicholas?”."""
    t_pg, t_gg, t_b = sl("koniec1", "pushy"), sl("koniec1", "gift"), sl("koniec1", "bishop")
    t_de = sl("koniec1", "destined")
    # Gemini 4.12 (próbka, akt I 01:36–01:42): „za długi i zbyt równy marsz wzdłuż płotu — wejdź szybciej na zorzę i mitrę”:
    # CIĘCIE na zorzę już na »destined« (nie na »gift-giver«), mitra zaczyna wschodzić na »Christmas« i stoi cała na »bishop«
    plany(st, t, "koniec1", (None, 520, 420, 1.15), ("destined", 640, 330, 1.0), ("bishop", 900, 380, 1.3))
    jezioro_sc(st, t, w, zorza_k=ease(pr(t, t_de, 1.4)), mitra_k=pr(t, sl("koniec1", "christmas"), t_b + 0.4 - sl("koniec1", "christmas")))
    # Gemini 3.12 („płot kozłów za długi, jednostajne tempo”): każdy kozioł idzie swoim krokiem i robi co innego z dzbanem —
    # pierwszy pije w marszu, drugi wymachuje, najmniejszy pośliźnie się na lodzie, czwarty wznosi toast, ostatni wlecze dzban
    slizg = _bump(t, t_gg + 0.7, 0.45)
    reka = (lambda s: do_twarzy(s, 0.85 * (0.5 + 0.5 * math.sin(t * 2.3))), lambda s: 45 + 40 * math.sin(t * 3.1 + 1.0),
            lambda s: 60 + 100 * slizg, lambda s: 115 + 15 * math.sin(t * 2.0), lambda s: 25 + 15 * math.sin(t * 2.7))
    for n, key in enumerate(("koziol", "koziol2", "koziol3_ok", "koziol4", "koziol5")):
        x_ = 150 + 170 * (4 - n)  # w połowie ujęcia cała piątka jest w kadrze
        # wbiegają szybko, każdy swoim tempem, i stają na lodzie (wcześniej szły jednym tempem przez całe ujęcie); na mitrę
        # podskakują i zadzierają głowy
        idzie = ease_out(pr(t, t_pg - 1.1 - 0.2 * n, 2.6 + 0.45 * n))
        stoi = idzie >= 1.0
        szk = K.lalka(st, t, f"kozioł {n + 1}", key, lerp(x_ - 520, x_ + 260, idzie) - 12 * math.sin(t * (1.1 + 0.3 * n) + n) * (not stoi),
                      300 - 8 * (n % 3), y=650, flip=1, hop=(3 + 2 * (n % 3)) * (not stoi) + 16 * _bump(t, t_b + 0.35 + 0.08 * n, 0.3),
                      przod=reka[n] if n == 0 else _toast(reka[n], t, t_b + 1.1 + 0.12 * n),
                      lean=(-22 * slizg if n == 2 else 4 * math.sin(t * 1.7 + n)) - 8 * _bump(t, t_b + 0.5 + 0.08 * n, 0.8),
                      lift=18 * slizg if n == 2 else 0.0)
        rzecz(st, t, f"dzban {n + 1}", J.dzban(n), szk, 46, chwyt=(0.88, 0.4))
    koniec(st, w, t, extra=(0.8, 0.86, 1.0))


def _toast(reka, t, t0):
    """Ręka z dzbanem: po mitrze kozioł wznosi toast (dzban w górę i z powrotem) — koniec aktu I nie stoi (Gemini 4.12)."""
    return lambda s: reka(s) if _bump(t, t0, 0.9) < 0.3 else 60 + 110 * _bump(t, t0, 0.9)
