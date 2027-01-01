"""Głos lektora na osi filmu i miks: kwestie z lektor_en/ stoją tam, gdzie zaplanowała je rozpiska (J-cut przed pierwszym ujęciem kwestii), a muzyka i efekty schodzą pod nimi.
Kwestia z kilku zdań jest cięta w ciszy między zdaniami i każde zdanie staje przy swoim ujęciu; zmieniają się tylko pauzy, słowa zostają nietknięte.

Głos nie robi się głośniejszy: ciszej gra tło, aż lektor jest nad nim o PROG_MEDIANA / PROG_P10 dB (Podręcznik → Dźwięk, „Lektor nad muzyką”).
python3 glos.py                → raport: długości nagrań wobec planu, o ile rozmijają się z obrazem, czego brakuje
film.py zloz                   → gdy są wszystkie kwestie, składa film z głosem (BEZ_GLOSU=1: bez niego)
LEKTOR=<katalog>               → inne nagrania, np. próba
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

import film
import muzyka as M

dane, SR, HERE = film.dane, M.SR, Path(__file__).resolve().parent
KAT = Path(os.environ.get("LEKTOR", HERE / "lektor_en"))
GLOS = -16.0  # LUFS każdej kwestii
MUZ, EFE = -8.0, -5.0  # ściszenie pod kwestią (Dźwięk, zasada 5)
TLO = -4.0  # z lektorem całe tło gra ciszej także między kwestiami; gdy to za mało, schodzi dalej
PROG_MEDIANA, PROG_P10 = 16.0, 10.0
TEMPO = (0.97, 1.08)  # o tyle wolno zwolnić i przyspieszyć mowę bez zniekształceń (Lektor, zasada 8)
ODSTEP = 0.25  # najkrótsza cisza przed następną kwestią
PAUZA = (0.30, 1.20)  # najkrótsza i najdłuższa pauza między zdaniami (Lektor, zasada 8)


def plan():
    """[(kwestia, początek w filmie, ile sekund mowy zaplanowano, najpóźniejszy koniec)]"""
    L = []
    for k, t in dane._T.items():
        u = dane.CZESCI[k][0][0] if k in dane.CZESCI else k
        L.append([k, M.P0[u] + (0.20 if k == "zap_idea" else -dane.J_CUT), len(dane._SL.findall(t)) / 2.6])
    return [(*a, (L[i + 1][1] if i + 1 < len(L) else M.CALY) - ODSTEP) for i, a in enumerate(L)]


brakuje = lambda: [k for k in dane._T if not (KAT / f"{k}.wav").exists()]


def wczytaj(k, tempo=1.0):
    """Kwestia mono 48 kHz, bez ciszy na brzegach, GLOS LUFS."""
    f = f"atempo={tempo:.4f}," if abs(tempo - 1) > 0.004 else ""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(KAT / f"{k}.wav"), "-af", f + "aresample=48000", "-ac", "1", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    x = np.frombuffer(r, np.float32).astype(float)
    g = np.nonzero(np.abs(x) > 10 ** (-50 / 20) * np.abs(x).max())[0]
    x = x[max(0, g[0] - int(0.02 * SR)):g[-1] + int(0.12 * SR)]
    s = np.stack([x, x], 1)
    dop = s if len(s) > SR else np.pad(s, ((0, SR - len(s)), (0, 0)))
    return s * 10 ** ((GLOS - M.lufs(M.waga_k(dop))) / 20)


def zdania(x, tekst):
    """[(słów przed zdaniem, słów w zdaniu, dźwięk)]; gdy cisz między zdaniami nie da się wskazać pewnie, cała kwestia jako jedno."""
    n = [len(dane._SL.findall(z)) for z in re.split(r"(?<=[.?!])\s+", tekst)]
    calosc = [(0, sum(n), x)]
    if len(n) == 1:
        return calosc
    h = SR // 100
    r = np.sqrt((x[:len(x) // h * h, 0].reshape(-1, h) ** 2).mean(1))
    c = np.r_[False, r < 0.02 * np.percentile(r, 98), False].astype(int)
    a, b = np.nonzero(np.diff(c) == 1)[0], np.nonzero(np.diff(c) == -1)[0]
    L = sorted((d for d in zip(a, b) if d[0] > 20 and d[1] < len(r) - 20 and d[1] - d[0] >= 16), key=lambda d: d[0] - d[1])[:len(n) - 1]
    if len(L) < len(n) - 1:
        return calosc
    br = [0] + [v for a, b in sorted(L) for v in (a + 12, b - 6)] + [len(r)]  # 0,12 s na wybrzmienie, 0,06 s nabiegu
    cz = [(br[2 * i] * h, br[2 * i + 1] * h) for i in range(len(n))]
    tempo = [(b - a) / SR / w for (a, b), w in zip(cz, n)]
    sr = (sum(b - a for a, b in cz) / SR + 0.4) / (sum(n) + 1)
    if any(not 0.45 * sr < t < 2.4 * sr for t in tempo):  # kawałek nie pasuje do liczby słów: cisza była w środku zdania
        return calosc
    w = []
    for i, (a, b) in enumerate(cz):
        y = x[a:b].copy()
        k = int(0.01 * SR)
        y[:k] *= np.linspace(0, 1, k)[:, None]
        y[-k:] *= np.linspace(1, 0, k)[:, None]
        w.append((sum(n[:i]), n[i], y))
    return w


def uloz():
    """Ścieżka głosu na cały film i [(kwestia, początek, koniec, tempo, największa odchyłka początku zdania albo końca kwestii od planu, zdań)]."""
    y, okna = np.zeros((int(M.CALY * SR), 2)), []
    for k, t, d, kon in plan():
        x = wczytaj(k)
        te = min(TEMPO[1], max(TEMPO[0], len(x) / SR / d))
        if len(x) / SR / te > kon - t:
            te = TEMPO[1]
        if abs(te - 1) > 0.004:
            x = wczytaj(k, te)
        Z = zdania(x, dane._T[k])
        zost, kiedy, od = sum(len(z) for *_, z in Z) / SR + PAUZA[0] * (len(Z) - 1), t, []
        for i, (przed, _, z) in enumerate(Z):
            cel = t + przed / 2.6
            if i:  # przy swoim obrazie, ale nie dłużej niż PAUZA i tak, żeby reszta zdążyła przed następną kwestią
                kiedy = max(kiedy + PAUZA[0], min(cel, kiedy + PAUZA[1], kon - zost))
            od.append(kiedy - cel)
            a = int(kiedy * SR)
            z = z[:len(y) - a]
            y[a:a + len(z)] += z
            kiedy += len(z) / SR
            zost -= len(z) / SR + PAUZA[0]
        od.append(kiedy - t - d)
        okna.append((k, t, kiedy, te, max(od[:-1] + ([od[-1]] if len(Z) == 1 or od[-1] > 0 else []), key=abs), len(Z)))
    return y, okna


def sciszenie(n, okna, db):
    """Łagodnie: w dół 0,3 s (zaczyna 0,25 s przed kwestią), w górę 0,9 s; przerwy krótsze niż 1,2 s zostają ściszone."""
    Z = []
    for _, a, b, *_ in okna:
        if Z and a - Z[-1][1] < 1.2:
            Z[-1][1] = b
        else:
            Z.append([a, b])
    x, g = np.arange(n) / SR, np.zeros(n)
    for a, b in Z:
        i, j = max(0, int((a - 0.3) * SR)), min(n, int((b + 1.0) * SR))
        g[i:j] = np.maximum(g[i:j], np.clip(np.minimum((x[i:j] - a + 0.25) / 0.3, (b + 0.9 - x[i:j]) / 0.9), 0, 1))
    return (10 ** (db * g / 20))[:, None]


def nad_tlem(glos, tlo):
    """O ile dB głos jest nad tłem w chwilach mowy (okna 0,4 s, ważenie K): mediana, 10. centyl, tablice do raportu."""
    o = lambda x: 10 * np.log10(np.convolve(M.waga_k(x), np.ones(4) / 4, "valid") + 1e-12)
    a, b = o(glos), o(tlo)
    m = a > np.percentile(a[a > -100], 95) - 15
    return float(np.median((a - b)[m])), float(np.percentile((a - b)[m], 10)), a - b, m


def miks(e, m):
    """e, m: efekty i muzyka w głośnościach filmu bez lektora → (całość z głosem, raport)."""
    y, okna = uloz()
    n = min(len(e), len(m), len(y))
    e, m, y = e[:n], m[:n], y[:n]
    pod = e * sciszenie(n, okna, EFE) + m * sciszenie(n, okna, MUZ)
    for db in np.arange(TLO, -12.1, -1.0):
        g = 10 ** (db / 20)
        med, p10, r, mowa = nad_tlem(y, pod * g)
        if med >= PROG_MEDIANA and p10 >= PROG_P10:
            break
    ok = med >= PROG_MEDIANA and p10 >= PROG_P10
    s = [f"lektor nad muzyką i efektami: mediana {med:.1f} dB (próg {PROG_MEDIANA:.0f}), 10. centyl {p10:.1f} dB (próg {PROG_P10:.0f}), tło {db:.0f} dB → {'OK' if ok else 'ZA CICHO'}"]
    sr = np.arange(len(r)) * 0.1 + 0.2
    naj = sorted((float(np.median(r[w])), k, a) for k, a, b, *_ in okna if (w := mowa & (sr >= a) & (sr <= b)).any())[:5]
    s.append("najsłabiej słyszalne: " + ", ".join(f"{k} {int(a // 60)}:{a % 60:04.1f} ({d:.0f} dB)" for d, k, a in naj))
    return y + pod * g, "\n".join(s + raport(okna))


def raport(okna):
    L = [f"{'kwestia':11s} początek  koniec   tempo  zdań  najdalej od obrazu  do następnej"]
    P = {k: kon for k, _, _, kon in plan()}
    for k, a, b, te, od, ile in okna:
        z = P[k] + ODSTEP - b
        L.append(f"{k:11s} {int(a // 60)}:{a % 60:05.2f}  {int(b // 60)}:{b % 60:05.2f}  ×{te:.2f}  {ile}     {od:+.2f} s              {z:5.2f} s" + ("   ← NACHODZI" if z < 0 else "   ← mija się z obrazem" if abs(od) > 0.6 else ""))
    return L


if __name__ == "__main__":
    b = brakuje()
    if b:
        sys.exit(f"brakuje {len(b)} z {len(dane._T)} kwestii w {KAT}: {', '.join(b)}")
    print("\n".join(raport(uloz()[1])))
