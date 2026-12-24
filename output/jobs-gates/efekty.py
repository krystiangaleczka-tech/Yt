"""Efekty filmu o Jobsie i Gatesie: gotowe nagrania CC0 z paczki dzwieki/, wyzwalane w chwilach z zdarzenia.py.

  python3 -I efekty.py             → dzwiek_en/efekty.m4a (cały film; głośność w Studio 1,0)
  python3 -I efekty.py --lista     → docs/filmy/jobs-gates/kontrola_dzwieku.md (co i kiedy gra, głośność na ujęcie)

Kod niczego nie gra sam: wybiera wariant nagrania ziarnem ujęcia, ustawia chwilę, głośność, stronę (lewo–prawo),
ściszenie pod lektorem i tło miejsc grające przez cięcia (Podręcznik → Dźwięk, zasady 5–9).
"""
import json
import math
import os
import random
import sys
import wave
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/jobs-gates/ujecia"))
from lektor import os_filmu, sciszanie, sl  # noqa: E402
from muzyka import PACZKA, SR, WYNIK, zapisz  # noqa: E402
from zdarzenia import TLA, ZDARZENIA  # noqa: E402

EFEKTY_DB, TLO_DB = 1.5, -8.0  # poziom ścieżki względem nagrań wyrównanych w paczce (zdarzenia −16 dB, tła −26 dB)
POD_LEKTOREM, TLO_POD_LEKTOREM = -9.0, -8.0  # zdarzenie pod kwestią ciszej w całości, więc nic nie faluje; tło schodzi łagodnie
RAPORT = HERE.parents[1] / "docs/filmy/jobs-gates/kontrola_dzwieku.md"
_PAM = {}


def nagranie(plik):
    if plik not in _PAM:
        p = PACZKA / plik
        if not p.exists():
            raise SystemExit(f"brak {p} — odtwórz paczkę: python3 -I pobierz_dzwieki.py")
        with wave.open(str(p)) as w:
            assert w.getframerate() == SR and w.getnchannels() == 2, plik
            _PAM[plik] = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2).astype(np.float32) / 32768
    return _PAM[plik]


def warianty():
    """Kategoria → pliki ze spisu (każdy użyty plik ma źródło i licencję)."""
    out = {}
    for e in json.loads((HERE / "dzwieki_spis.json").read_text(encoding="utf-8"))["efekty"]:
        for w in e["wycinki"]:
            out.setdefault(w["kat"], []).append(w["plik"])
    return out


def zdarzenia():
    """[(chwila na osi, kategoria, dB, opcje, klucz)] — całego filmu, w kolejności."""
    out = []
    for kl, t, d in os_filmu()[0]:
        s = lambda slowo, n=1, kl=kl: sl(kl, slowo, n)  # noqa: E731
        for (dt, kat, db, o) in ZDARZENIA[kl](s, d):
            for i in range(o.get("ile", 1)):
                x = dt + i * o.get("co", 0.4)
                if not -0.05 <= x < d:
                    raise SystemExit(f"{kl}: {kat} w {x:.2f} s poza ujęciem ({d:.2f} s)")
                out.append((t + max(0.0, x), kat, db, o, kl))
    return sorted(out, key=lambda z: z[0])


def wstaw(buf, y, t, db, pan=0.0, wej=0.0, wyj=0.0):
    i = round(t * SR)
    y = y[:len(buf) - i]
    if not len(y):
        return
    g = np.full(len(y), 10 ** (db / 20), np.float32)
    if wej:
        a = min(len(y), int(wej * SR))
        g[:a] *= np.linspace(0, 1, a, dtype=np.float32)
    if wyj:
        a = min(len(y), int(wyj * SR))
        g[-a:] *= np.linspace(1, 0, a, dtype=np.float32)
    lp = (math.cos((pan * 0.8 + 1) * math.pi / 4) * math.sqrt(2), math.sin((pan * 0.8 + 1) * math.pi / 4) * math.sqrt(2))
    buf[i:i + len(y), 0] += y[:, 0] * g * lp[0]
    buf[i:i + len(y), 1] += y[:, 1] * g * lp[1]


def petla(x, n, zakladka=0.35):
    """Tło dłuższe niż nagranie: kolejne przebiegi z zakładką, bez dziury i trzasku."""
    z = int(zakladka * SR)
    out, i = np.zeros((n + len(x), 2), np.float32), 0
    f = np.sqrt(np.linspace(0, 1, z, dtype=np.float32))[:, None]
    while i < n:
        y = x.copy()
        if i:
            y[:z] *= f
        y[-z:] *= f[::-1]
        out[i:i + len(y)] += y
        i += len(x) - z
    return out[:n]


def main():
    os_, dur, okna = os_filmu()
    n = round(dur * SR)
    war, efk, tlo = warianty(), np.zeros((n, 2), np.float32), np.zeros((n, 2), np.float32)
    ostatni, uzyte, lista = {}, set(), {}
    for nr, (t, kat, db, o, kl) in enumerate(zdarzenia()):
        los = random.Random(f"{kl}-{kat}-{nr}")
        wyb = [p for p in war[kat] if p != ostatni.get(kat)] or war[kat]
        p = ostatni[kat] = los.choice(wyb)
        uzyte.add(p)
        y = nagranie(p)[int(o.get("od", 0) * SR):]
        if o.get("dl") and len(y) > o["dl"] * SR:
            y, wyj = y[:int(o["dl"] * SR)], max(o.get("wyj", 0), min(0.12, o["dl"] * 0.3))
        else:
            wyj = o.get("wyj", 0)
        mowa = sum(max(0.0, min(b, t + 0.35) - max(a, t)) for a, b in okna) / 0.35  # ile z początku dźwięku wypada pod głosem
        wstaw(efk, y, t, db + EFEKTY_DB + POD_LEKTOREM * mowa, o.get("pan", 0.0) + los.uniform(-0.05, 0.05), o.get("wej", 0), wyj)
        lista.setdefault(kl, []).append((t, kat, db, p))
    # tło: ta sama kategoria w sąsiednich ujęciach gra jednym ciągiem przez cięcie, zmienia się tylko głośność
    for kat in sorted({k for v in TLA.values() for k, _ in v}):
        g = np.zeros(int(math.ceil(dur * 100)) + 1)
        for kl, t, d in os_:
            for k, db in TLA.get(kl, []):
                if k == kat:
                    g[int(round(t * 100)):int(round((t + d) * 100)) + 1] = 10 ** ((db + TLO_DB) / 20)
        g = np.convolve(np.pad(g, 6, mode="edge"), np.ones(13) / 13, "valid")
        p = war[kat][0]
        uzyte.add(p)
        tlo += petla(nagranie(p), n) * np.interp(np.arange(n) * (100 / SR), np.arange(len(g)), g).astype(np.float32)[:, None]
    mix = efk + tlo * sciszanie(okna, n, SR, TLO_POD_LEKTOREM)[:, None]
    ogon = int(0.12 * SR)
    mix[-ogon:] *= np.linspace(1, 0, ogon, dtype=np.float32)[:, None]
    ponad = np.abs(mix) > 0.7
    mix[ponad] = np.sign(mix[ponad]) * (0.7 + 0.25 * np.tanh((np.abs(mix[ponad]) - 0.7) / 0.25))
    WYNIK.mkdir(exist_ok=True)
    zapisz(mix, WYNIK / "efekty.m4a")
    raport(os_, mix, lista, uzyte)
    print(f"efekty.m4a: {n / SR:.2f} s, zdarzeń {sum(map(len, lista.values()))}, plików {len(uzyte)}, szczyt {np.abs(mix).max():.2f}")


def raport(os_, mix, lista, uzyte):
    L = ["# Kontrola dźwięku — Jobs i Gates", "", "Pisze `output/jobs-gates/efekty.py`. Głośność ujęcia to RMS ścieżki efektów (dB), szczyt w dBFS.", "",
         f"Zdarzeń: {sum(map(len, lista.values()))}, użytych nagrań: {len(uzyte)} (źródła i licencje: `output/jobs-gates/dzwieki_spis.json`).", "",
         "| Ujęcie | Początek | Głośność | Szczyt | Zdarzenia (sekunda od początku ujęcia) |", "|---|---|---|---|---|"]
    ciche = []
    for kl, t, d in os_:
        y = mix[round(t * SR):round((t + d) * SR)]
        rms, sz = 10 * math.log10(float((y ** 2).mean()) + 1e-12), 20 * math.log10(float(np.abs(y).max()) + 1e-9)
        if rms < -62:
            ciche.append(kl)
        L.append(f"| {kl} | {int(t // 60)}:{t % 60:04.1f} | {rms:.0f} | {sz:.0f} | " + ", ".join(f"{k} {x - t:.1f}" for x, k, _d, _p in lista.get(kl, [])) + " |")
    L += ["", "Ujęcia prawie nieme: " + (", ".join(ciche) or "brak") + "."]
    RAPORT.write_text("\n".join(L) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
