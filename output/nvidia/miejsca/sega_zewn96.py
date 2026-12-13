"""Miejsce: ulica pod siedzibą Segi w Tokio, noc 1996 (PLAN_MIEJSC: sega_zewn96).

Paleta: granat nocy, chłodny błękit neonu SEGA, ciepłe okno na najwyższym piętrze, mokry asfalt. Szklany wieżowiec
z siatką ciemnych okien, przeszklone wejście, neon SEGA, w tle światła miasta; mokra jezdnia z pasami przejścia,
latarnie, przechodnie z parasolami. Ujęcie: tokio_wejscie (Akt I, scena poważna).
"""
import math

import wspolne as W
from sega import H_KONTR, kontrakt
from wspolne import A, K, KL, sl

MIEJSCE = "sega_zewn96"
PLENER = True  # plener (reguła różnorodności: kontrola_scenografii.py)
FX0, FY0, FW, FH = 560, -420, 760, 1024  # wieżowiec: x 560…1320, szczyt nad kadrem, ściana do ziemi (y 604)
KOL_X = [600 + 118 * i for i in range(6)]  # kolumny okien (szer. 86)
OKNO_IRI = (944, 54, 1168, 166)  # jedyne jasne okno (szerokie, na dwie kolumny): gabinet prezesa na górze kadru
WEJSCIE = (780, 450, 1000, 604)
X_STOP = 690  # Jensen staje przed wejściem i patrzy w górę


def _okna():
    """Siatka okien wieżowca w kadrze: wszystkie ciemne, jedno (gabinet Irimajiriego) jasne."""
    out = {}
    for r, y in enumerate(range(-380, 400, 110)):
        for c, x in enumerate(KOL_X):
            prost = (x, y, x + 86, y + 80)
            if prost[1] < 440 and not (x < WEJSCIE[2] + 10 and x + 86 > WEJSCIE[0] - 10 and y + 80 > 420):
                out[f"o{r}_{c}"] = prost
    out = {k: v for k, v in out.items() if not (v[0] < OKNO_IRI[2] and v[2] > OKNO_IRI[0] and v[1] < OKNO_IRI[3] and v[3] > OKNO_IRI[1])}
    out["iri"] = OKNO_IRI
    return out


OKNA = _okna()


def wiezowiec():
    ark = lambda p: (p[0] - FX0, p[1] - FY0, p[2] - FX0, p[3] - FY0)  # noqa: E731
    return KL.fasada(FW, FH, (58, 66, 88), wzor="panele", okna=[ark(o) for o in OKNA.values()], drzwi=[ark(WEJSCIE)],
                     opaska=(92, 102, 124), cokol=(FH - 34, (44, 50, 64)), seed=4601)


def scena(st, w, t):
    W.niebo(st, "noc", seed=4603, ksiezyc=(1900, 150))
    st.put(KL.spr("tokio nocą", KL.widok(1600, 520, "miasto", "noc", seed=4605, akcent=(120, 180, 250))), 300, 120, W.P_WIDOK,
           w=1600, anchor=(0.5, 0.0), shadow=None)
    jasno = {o: (1.0 if o == "iri" else 0.0) for o in OKNA}
    W.wnetrza_okien(st, OKNA, jasno, cieplo=(240, 206, 140), ciemno=(30, 38, 60), seed=4607)
    st.put(KL.spr("hol Segi", KL.wnetrze_za_oknem(240, 170, (214, 226, 240), meble=False, seed=4609)), (WEJSCIE[0] + WEJSCIE[2]) / 2,
           WEJSCIE[1] - 6, W.P_ZA_FASADA, w=240, anchor=(0.5, 0.0), shadow=None)
    st.put(KL.spr("wieżowiec Segi", wiezowiec(), rim=2), FX0, FY0, W.P_SC, w=FW, anchor=(0.0, 0.0), shadow=(3, 6, 8, 0.4))
    W.ramy_okien(st, OKNA, jasno, rama=(110, 120, 140), szpr=(1, 1), poswiata=0.6)
    st.put(W.J.glow(), (OKNO_IRI[0] + OKNO_IRI[2]) / 2, (OKNO_IRI[1] + OKNO_IRI[3]) / 2, W.P_SC + 0.005, w=560, anchor=(0.5, 0.5),
           mode="add", alpha=0.35, shadow=None, tint=(1.0, 0.84, 0.56))  # jedyne światło w ciemnym wieżowcu
    x0, y0, x1, y1 = WEJSCIE
    st.put(KL.spr("drzwi Segi", KL.okno(int(x1 - x0), int(y1 - y0), (150, 160, 176), szpr=(3, 1), seed=4611)), (x0 + x1) / 2, (y0 + y1) / 2,
           W.P_SC + 0.002, w=x1 - x0, anchor=(0.5, 0.5), shadow=None)
    st.put(W.J.glow(), (x0 + x1) / 2, y0 + 70, W.P_SC + 0.004, w=420, anchor=(0.5, 0.5), mode="add", alpha=0.3, shadow=None,
           tint=(0.8, 0.9, 1.0))
    W.deko(st, "neon SEGA", KL.szyld(300, 84, "SEGA", tlo=(20, 26, 50), kolor=(120, 190, 255), styl="neon", ramka=(70, 90, 140),
                                     seed=4613), 890, 330, h=84)
    st.put(W.J.glow(), 890, 372, W.P_DEKO + 0.002, w=520, anchor=(0.5, 0.5), mode="add", alpha=0.3 + 0.03 * math.sin(t * 17),
           shadow=None, tint=(0.45, 0.7, 1.0))
    W.podloga(st, KL.ulica(2800, 170, chodnik=0.26, asfalt=(40, 44, 58), plyty=(96, 100, 112), linie="przejscie", mokra=True, seed=4615))
    W.przechodnie(st, t, [(1350, -60, 150, (52, 58, 74), "parasol", 4621), (1180, -46, 144, (70, 60, 64), "parasol", 4623),
                          (180, 52, 152, (60, 70, 90), "teczka", 4625), (-40, 66, 146, (84, 70, 62), "parasol", 4627)])
    W.latarnia(st, 200, y=140, h=560, barwa=(0.9, 0.92, 1.0), seed=4631)
    W.pierwszy_plan(st, "barierka", 1180, y=720, w=420, h=130, kolor=(36, 40, 50), seed=4633)


def s_tokio_wejscie(st, w, t, T):
    """PO, poważne: noc, TOKYO, 1996; mokra ulica pod szklanym wieżowcem z neonem SEGA, w całym budynku ciemno, świeci
    tylko jedno okno na górze; od pierwszej klatki młody Jensen idzie z lewej z grubym kontraktem NV2 (kamera z nim),
    na „face” staje przed wejściem i podnosi wzrok do jasnego okna, w którym czeka Irimajiri; na „Shoichiro” podpis."""
    t_face, t_sho = sl("tokio_wejscie", "face"), sl("tokio_wejscie", "Shoichiro")
    A.kadr(st, t, T, "PO", na=(700, 360), ruch_="dojazd", pf=0.7, seed=81, wejscie=(-80, 0, 1.0))
    scena(st, w, t)
    K.lalka(st, t, "irimajiri", "irimajiri", 1030, h=210, rzad="korytarz", y=300, flip=-1, przod=20, tyl=16, mina="neutral",
            kiwa=6 * A.gladko(A.okno(t, t_face, t_face + 0.6)))  # patrzy w dół na ulicę
    ch = A.chod(t, (-0.45, -150), (t_face - 0.1, X_STOP), krok=7, pochyl=2)
    q = A.gladko(A.okno(t, t_face, t_face + 0.5))
    jen = K.lalka(st, t, "jensen_mlody", "jensen_mlody", flip=1, przod=lambda szk: A.niesie(szk, 0.6, "przod", 34), tyl=8,
                  mina="neutral", kiwa=4 - 12 * q, **ch)  # na „face” zadziera głowę do okna
    W.w_dloni(st, t, "kontrakt NV2 w dłoni", kontrakt(), jen, (0.3, 0.5), H_KONTR)
    W.zawieszka_czas(st, t, "TOKYO, 1996", t0=0.2, trwanie=2.4, x=330, y=110)
    W.podpis(st, t, "SHOICHIRO IRIMAJIRI", 800, 190, t0=t_sho, trwanie=T - t_sho)
    W.swiatlo(st, w, t, dim=0.82, extra=(0.86, 0.92, 1.08))
