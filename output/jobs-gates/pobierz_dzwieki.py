"""Paczka dźwięków filmu o Jobsie i Gatesie: prawdziwe nagrania i utwory CC0 ze spisu dzwieki_spis.json → dzwieki/.

Paczka zostaje poza repozytorium (Podręcznik → Dźwięk), w repo jest tylko spis: plik, kategoria, źródło, autor, licencja.
Ten skrypt odtwarza ją na nowym komputerze, żeby można było zmienić muzykę albo efekt:

  python3 -I pobierz_dzwieki.py [katalog na pliki źródłowe]    (potrzebne: pyarrow, soundfile, numpy; ok. 1,3 GB pobierania)

Efekty: Freesound przez zbiór FSD50K (tylko klipy z licencją CC0), muzyka: zbiór utworów CC0 — oba na Hugging Face.
Nagrania są tylko przycinane (od–do) i wyrównywane głośnością (db); nic tu nie jest liczone.
"""
import io
import json
import os
import sys
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPIS = HERE / "dzwieki_spis.json"
PACZKA = Path(os.environ.get("DZWIEKI", HERE / "dzwieki"))
SR = 48000


def wczytaj(dane):
    """Bajty nagrania → (n, 2) float32 w 48 kHz."""
    import numpy as np
    import soundfile as sf
    x, sr = sf.read(io.BytesIO(dane), dtype="float32", always_2d=True)
    x = x[:, :2] if x.shape[1] >= 2 else np.repeat(x, 2, 1)
    if sr != SR:
        n = int(len(x) * SR / sr)
        x = np.stack([np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1).astype(np.float32)
    return x


def wytnij(x, w):
    """Wycinek od–do ze spisu z krótkim wygaszeniem brzegów i głośnością wyrównaną o db."""
    import numpy as np
    y = x[int(w["od"] * SR):int(w["do"] * SR)].copy() * 10 ** (w["db"] / 20)
    a, b = min(len(y), int(0.002 * SR)), min(len(y), int(w.get("wyj", 0.03) * SR))
    y[:a] *= np.linspace(0, 1, a, dtype=np.float32)[:, None]
    y[len(y) - b:] *= np.linspace(1, 0, b, dtype=np.float32)[:, None]
    return np.clip(y, -0.98, 0.98)


def _plik(url, cel):
    if not cel.exists():
        cel.parent.mkdir(parents=True, exist_ok=True)
        print("pobieram", cel.name, flush=True)
        urllib.request.urlretrieve(url, cel.with_suffix(".part"))
        cel.with_suffix(".part").rename(cel)
    return cel


def main():
    import pyarrow.parquet as pq
    import soundfile as sf
    zr = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "build/dzwieki_zrodla"
    spis = json.loads(SPIS.read_text(encoding="utf-8"))
    for m in spis["muzyka"]:
        _plik(urllib.parse.quote(m["adres"], safe=":/%"), PACZKA / m["plik"])
    grupy = {}
    for e in spis["efekty"]:
        grupy.setdefault((e["parquet"], e["grupa"]), []).append(e)
    for (p, g), lista in sorted(grupy.items()):
        f = pq.ParquetFile(_plik(spis["zrodlo_efektow"] + p, zr / p))
        tab = f.read_row_group(g, columns=["audio"])
        for e in lista:
            x = wczytaj(tab.slice(e["wiersz"], 1).to_pylist()[0]["audio"]["bytes"])
            for w in e["wycinki"]:
                (PACZKA / w["plik"]).parent.mkdir(parents=True, exist_ok=True)
                sf.write(PACZKA / w["plik"], wytnij(x, w), SR, subtype="PCM_16")
    print("paczka:", PACZKA)


if __name__ == "__main__":
    main()
