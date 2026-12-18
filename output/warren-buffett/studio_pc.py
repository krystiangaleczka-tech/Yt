"""Wgrywa „Warrena Buffetta” (wersja angielska, lektor z output/warren-buffett/lektor_en) do DocOS Studio ujęcie po ujęciu,
żeby reżyser obejrzał lektora i rytm w Studio przed renderem 1440p.

uruchom (Studio musi działać, ffmpeg w PATH):
  set JEZYK=en
  python -I output/warren-buffett/studio_pc.py [--port 8876] [--klipy klipy_en_1440p] [--projekt prj_…] [--tytul …]
- długości ujęć liczy dane.ujecia() z nagrań lektora (lektor_en/*.json), tak jak przyszły render;
- obraz: gotowe klipy ujęć (--klipy, stary render) zmniejszone do 720p i dopasowane tempem do nowej długości ujęcia
  (setpts) — animacje ujęć i tak rozciągają się na długość ujęcia, więc podgląd ruchu odpowiada przyszłemu renderowi;
- ścieżka Lektor (a1): kwestie w swoich oknach (start ujęcia + 0,6 s), w opisie ujęcia tekst ze znacznikami emocji;
- muzyka (a2) i efekty (a3) z dzwiek_en/ (JEZYK=en python efekty.py — czasy z nagrań lektora), jeśli są;
- bez eksportu. Kopie klipów: build/studio_klipy (można skasować; w nazwie liczba klatek, więc po zmianie długości
  ujęcia klip liczy się od nowa).
"""
import argparse
import json
import math
import mimetypes
import os
import re
import subprocess
import sys
import urllib.request
import uuid
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "docs/filmy/warren-buffett/ujecia"))
LEKTOR_GLOSNOSC = round(10 ** (2 / 20), 3)  # jak zloz.py: reżyser 3.12 „troszkę głośniej”
FPS_IN, FPS = 24, 30
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda", "szarp": "szarpnięcie"}


def sid_ujecia(akt, k):
    """Id ujęcia w Studio: „scene_” + 16 znaków hex (Studio przyjmuje markery tylko dla takich id; „scene_d01_01” → 422).
    Stałe dla ujęcia (skrót z filmu i numeru), więc --aktualizuj/--podmien trafiają w te same ujęcia."""
    import hashlib
    return "scene_" + hashlib.sha1(f"warren-buffett/d{akt:02d}_{k:02d}".encode()).hexdigest()[:16]


class Api:
    def __init__(self, port):
        self.base = f"http://127.0.0.1:{port}/api"

    def call(self, path, body=None, method=None):
        req = urllib.request.Request(self.base + path, method=method or ("POST" if body is not None else "GET"),
                                     headers={"Content-Type": "application/json", "X-Docos-Request": "1"},
                                     data=None if body is None else json.dumps(body).encode())
        try:
            with urllib.request.urlopen(req, timeout=600) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            raise SystemExit(f"{path}: {e.code} {e.read().decode('utf-8', 'replace')[:600]}")

    def upload(self, pid, path, name):
        b = uuid.uuid4().hex
        head = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
                f"Content-Type: {mimetypes.guess_type(name)[0] or 'application/octet-stream'}\r\n\r\n").encode()
        req = urllib.request.Request(self.base + f"/projects/{pid}/media", method="POST",
                                     data=head + Path(path).read_bytes() + f"\r\n--{b}--\r\n".encode(),
                                     headers={"Content-Type": f"multipart/form-data; boundary={b}", "X-Docos-Request": "1"})
        with urllib.request.urlopen(req, timeout=600) as r:
            return json.load(r)["asset"]["id"]


def title_of(desc):
    head = re.split(r"[:;]", desc)[0].strip()
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def wav_len(path):
    with wave.open(str(path)) as w:
        return w.getnframes() / w.getframerate()


def klatki(p):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries",
                          "stream=nb_read_packets", "-of", "csv=p=0", str(p)], capture_output=True, text=True, check=True)
    return int(out.stdout.strip())


def dopasuj(job):
    """Stary klip ujęcia → 720p o długości nowego ujęcia (tempo obrazu × nowa/stara długość), zapas 0,25 s na końcu."""
    src, dur, out = job
    if out.exists() and out.stat().st_size > 0:
        return out
    old = klatki(src) / FPS_IN
    k = 1.0 if ARGS.stopklatka else dur / old  # stopklatka: ruch w starym tempie, ostatnia klatka stoi do końca ujęcia
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(src), "-vf",
                    f"setpts=PTS*{k:.6f},fps={FPS_IN},scale=1280:720:flags=lanczos,tpad=stop_mode=clone:stop_duration={max(0.0, dur - old * k) + 0.25:.4f}",
                    "-an", "-t", f"{dur + 0.25:.4f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-threads", "2",
                    "-pix_fmt", "yuv420p", str(out)], check=True)
    return out


def aktualizuj(api, pid, p, UJ, tmp, okno_kwestii):
    """Nowe długości ujęć (dane.ujecia()) w istniejącym projekcie: te same ujęcia i klipy (uwagi reżysera zostają),
    zmienia się start i długość ujęcia, obraz ujęć o nowej długości (--klipy), start kwestii lektora oraz muzyka
    i efekty (dzwiek_en/, przeliczone pod nowe długości)."""
    scenes = {s["id"]: s for s in p["scenes"]}
    clips = p["sequence"]["clips"]
    plan, jobs, t = {}, [], 0.0
    for akt, k, klucz, kadr, ruch, sec, opis, dzwiek in UJ:
        f0, f1 = round(t * FPS), round((t + sec) * FPS)
        t += sec
        sid = sid_ujecia(akt, k)
        if sid not in scenes:
            raise SystemExit(f"brak ujęcia {sid} w projekcie {pid} — najpierw wgraj film bez --aktualizuj")
        out = tmp / f"d{akt:02d}_{k:02d}_{f1 - f0}.mp4"
        plan[sid] = (f0, f1 - f0, klucz, dzwiek, out)
        if scenes[sid]["duration"] != f1 - f0:  # samo przesunięcie: obraz zostaje, nowy klip tylko przy nowej długości
            jobs.append((Path(ARGS.klipy) / f"d{akt:02d}_{k:02d}.mp4", (f1 - f0) / FPS, out))
    zmiana = {sid for sid, (f0, fd, *_r) in plan.items() if (scenes[sid]["start"], scenes[sid]["duration"]) != (f0, fd)}
    dluzsze = {sid for sid, (f0, fd, *_r) in plan.items() if scenes[sid]["duration"] != fd}
    print(f"projekt {pid}: film {t:.1f} s, ujęć do przesunięcia {len(zmiana)}, nowych klipów obrazu {len(jobs)}", flush=True)
    with ThreadPoolExecutor(ARGS.j) as ex:
        list(ex.map(dopasuj, jobs))
    # najpierw media (każde wgranie podnosi rewizję projektu), potem zmiany na świeżo wczytanym projekcie
    obraz = {}
    for sid in sorted(dluzsze):
        f0, fd, klucz, dzwiek, out = plan[sid]
        obraz[sid] = api.upload(pid, out, f"{sid[7:]} {klucz}.mp4")
    dzwieki = {}
    for track, name in (("a2", "muzyka"), ("a3", "efekty")):
        wav = HERE / "dzwiek_en" / f"{name}.wav"
        if wav.exists() and any(c["track_id"] == track for c in clips):
            dzwieki[track] = (api.upload(pid, wav, f"{name} — cały film.wav"), min(round(t * FPS), math.floor(wav_len(wav) * FPS)))
    p = api.call(f"/projects/{pid}")
    clips = p["sequence"]["clips"]
    nowe = []
    for s in p["scenes"]:
        if s["id"] in zmiana:
            f0, fd, *_r = plan[s["id"]]
            s = {**s, "start": f0, "duration": fd, "asset_id": obraz.get(s["id"], s["asset_id"])}
        nowe.append(s)
    # 1) obraz ujęcia na nowy (dłuższy) klip i muzyka/efekty na nowe nagrania; 2) nowe start/długość ujęć — Studio samo
    # przesuwa wtedy wszystkie klipy ujęcia (obraz, kwestię lektora) i wydłuża klip obrazu do długości ujęcia
    ops = []
    for c in clips:
        if c.get("scene_id") in obraz and c["track_id"] == "v1":  # z nową długością: krótszy klip nie może zostać na starej
            ops.append({"type": "update_clip", "clip_id": c["id"], "changes": {"asset_id": obraz[c["scene_id"]],
                                                                               "duration": min(c["duration"], plan[c["scene_id"]][1])}})
        elif c["track_id"] in dzwieki:
            aid, dur = dzwieki[c["track_id"]]
            ops.append({"type": "update_clip", "clip_id": c["id"], "changes": {"asset_id": aid, "duration": dur}})
    for k in range(0, len(ops), 200):
        p = api.call(f"/projects/{pid}/edits", {"expected_revision": p["revision"], "operations": ops[k:k + 200]})
    p = api.call(f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": nowe}}, "PATCH")
    if ARGS.lektor:
        p = nowy_lektor(api, pid, UJ, okno_kwestii, set(ARGS.kwestie.split(",")) if ARGS.kwestie else None)
    koniec = max(c["start"] + c["duration"] for c in p["sequence"]["clips"]) / FPS
    print(f"gotowe: przesunięto {len(zmiana)} ujęć, nowy obraz {len(obraz)}, oś {koniec:.1f} s, rewizja {p['revision']}", flush=True)
    return pid


def opis_ujecia(klucz, kadr, ruch, opis, dzwiek, aktorskie):
    """Opis ujęcia w Studio: kadr i ruch, wydarzenie, kwestia ze znacznikami albo dźwięk ujęcia bez słów."""
    from dane import HAK, LEKTOR, kwestia
    import render
    txt = kwestia(dzwiek) or ""
    description = f"({KADR.get(kadr, kadr)} · {RUCH.get(ruch, ruch)}) {render.opis_na_osi(klucz, opis)}"
    if txt and klucz in aktorskie:
        description += f"\nLektor (Chatterbox Turbo, znaczniki emocji): {aktorskie[klucz]}"
        wm = LEKTOR / f"{klucz}.json"
        m = json.loads(wm.read_text(encoding="utf-8")) if wm.exists() else {}
        if "podejscie" in m:
            description += (f"\nPodejście s{m['podejscie']} ({m['wybral']}); pozostałe do odsłuchu: output/warren-buffett/"
                            f"lektor_en/podejscia/{klucz}_s*.wav, inny wybór: lektor_en/podejscia/wybor.json")
    elif dzwiek and not txt:
        description += f"\nDźwięk: {dzwiek}"
    return description[:3000]


def nowy_lektor(api, pid, UJ, okno_kwestii, tylko=None):
    """Nowe nagrania lektora (lektor_en/*.wav, np. po przepisie teatru papierowego: 3% wolniej i pauzy z zakresów):
    każda kwestia wgrana od nowa, klip na ścieżce Lektor dostaje nowy plik, start (ujęcie + oddech) i długość.
    tylko — klucze ujęć (np. {"ognie", "dzieki"}): wgrywa się tylko te kwestie; ujęcie, które dotąd nie miało kwestii,
    dostaje nowy klip na ścieżce Lektor, a w opisie i narracji ujęcia nowy tekst (reżyser 16.11: „dograj narrację”)."""
    from dane import HAK, LEKTOR, kwestia
    aktorskie = {}  # model 3 (Multilingual) bez znaczników emocji
    p = api.call(f"/projects/{pid}")
    sceny = {s["id"]: s for s in p["scenes"]}
    glos, opisy = {}, {}
    for akt, k, klucz, kadr, ruch, sec, opis, dzwiek in UJ:
        sid = sid_ujecia(akt, k)
        wav = LEKTOR / f"{klucz}.wav"
        if tylko and klucz not in tylko:
            continue
        if okno_kwestii(dzwiek, klucz in HAK)[1] and wav.exists() and sid in sceny:
            glos[sid] = (api.upload(pid, wav, f"lektor {klucz} (teatr).wav"), wav_len(wav), okno_kwestii(dzwiek, klucz in HAK)[0], kwestia(dzwiek))
            if tylko:
                opisy[sid] = opis_ujecia(klucz, kadr, ruch, opis, dzwiek, aktorskie)
    p = api.call(f"/projects/{pid}")
    sceny = {s["id"]: s for s in p["scenes"]}
    ops, sa = [], set()
    for c in p["sequence"]["clips"]:
        if c["track_id"] == "a1" and c.get("scene_id") in glos:
            aid, dl, oddech, txt = glos[c["scene_id"]]
            sa.add(c["scene_id"])
            ops.append({"type": "update_clip", "clip_id": c["id"], "changes": {
                "asset_id": aid, "start": sceny[c["scene_id"]]["start"] + round(oddech * FPS), "duration": max(1, math.ceil(dl * FPS))}})
    for sid, (aid, dl, oddech, txt) in glos.items():
        if sid not in sa:  # ujęcie dotąd bez kwestii: nowy klip na ścieżce Lektor
            ops.append({"type": "add_clip", "clip": {"track_id": "a1", "asset_id": aid, "scene_id": sid, "title": f"Lektor · {txt[:80]}",
                                                     "start": sceny[sid]["start"] + round(oddech * FPS), "duration": max(1, math.ceil(dl * FPS))}})
    for k in range(0, len(ops), 200):
        p = api.call(f"/projects/{pid}/edits", {"expected_revision": p["revision"], "operations": ops[k:k + 200]})
    nowe = []
    for s in p["scenes"]:
        if s["id"] in glos:
            s = {**s, "voice_asset_id": glos[s["id"]][0], "narration": glos[s["id"]][3]}
            if s["id"] in opisy:
                s["description"] = opisy[s["id"]]
        nowe.append(s)
    p = api.call(f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": nowe}}, "PATCH")
    print(f"lektor: {len(ops)} kwestii z nowym nagraniem ({len(glos) - len(sa)} nowych klipów)", flush=True)
    return p



def podglad(api, pid, p, UJ, numery, zmiany, kiedy):
    """Zmiana rysunku bez renderu klipów: dla każdego ujęcia trzy klatki kontrolne (początek, środek, koniec) z obecnego kodu
    jako obraz w Bibliotece Studio, a w opisie ujęcia — co się zmieniło. Klip na osi zostaje stary do renderu końcowego,
    który robi reżyser; długości ujęć, lektor i montaż się nie zmieniają."""
    sys.path.insert(0, str(HERE))
    import render
    from PIL import Image, ImageDraw, ImageFont
    font = ImageFont.truetype(next(f for f in ("/System/Library/Fonts/Helvetica.ttc", "C:/Windows/Fonts/arial.ttf",
                                               "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf") if Path(f).exists()), 22)
    katalog = HERE / "build" / "podglad"
    katalog.mkdir(parents=True, exist_ok=True)
    obrazy = {}
    for n in numery:
        akt, k, klucz = UJ[n - 1][:3]
        a, b = render.SCENES[n - 1][:2]
        pasek = Image.new("RGB", (1920, 360))
        for j, f in enumerate((0.1, 0.5, 0.9)):
            kl = render.frame(a + (b - a) * f).convert("RGB").resize((640, 360), Image.LANCZOS)
            d = ImageDraw.Draw(kl)
            d.rectangle([0, 0, 150, 30], fill=(0, 0, 0))
            d.text((8, 3), f"{(b - a) * f:.1f} s", fill=(255, 220, 90), font=font)
            pasek.paste(kl, (640 * j, 0))
        plik = katalog / f"d{akt:02d}_{k:02d}.png"
        pasek.save(plik)
        nazwa = f"d{akt:02d}_{k:02d} {klucz} · nowy rysunek {kiedy} (podgląd, bez renderu).png"
        obrazy[sid_ujecia(akt, k)] = (api.upload(pid, plik, nazwa), nazwa, n)
        print(f"  podgląd {n} {klucz}", flush=True)
    p = api.call(f"/projects/{pid}")
    nowe = []
    for s in p["scenes"]:
        if s["id"] in obrazy:
            aid, nazwa, n = obrazy[s["id"]]
            akt, k, klucz, kadr, ruch, sec, opis, dzwiek = UJ[n - 1]
            linie = [x for x in s.get("description", "").split("\n")[1:] if not x.startswith("Nowy rysunek")]
            nota = (f"Nowy rysunek ({kiedy}): {zmiany[str(n)]}. Klip na osi jest jeszcze stary — nowy powstanie przy renderze "
                    f"końcowym. Podgląd: obraz „{nazwa}” w Bibliotece.")
            opis_ = "\n".join([f"({KADR.get(kadr, kadr)} · {RUCH.get(ruch, ruch)}) {opis}"] + linie + [nota])
            s = {**s, "title": ("Karta · " if kadr == "TYT" else "") + title_of(opis), "description": opis_[:3000],
                 "legacy": {**s.get("legacy", {}), "do_renderu": {"od": kiedy, "zmiana": zmiany[str(n)], "podglad": aid}}}
        nowe.append(s)
    p = api.call(f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": nowe}}, "PATCH")
    print(f"gotowe: {len(obrazy)} ujęć z podglądem nowego rysunku, rewizja {p['revision']}", flush=True)
    return pid


def podmien(api, pid, p, UJ, numery, zmiany, kiedy):
    """Nowy rysunek ujęć w Studio: świeżo narysowane klipy (--klipy, render.py klipy) na miejsce starych. Długości ujęć,
    kwestie lektora, muzyka, efekty i uwagi reżysera zostają; klip dostaje 0,25 s zapasu (stopklatka) na zaokrąglenia."""
    ARGS.stopklatka = True  # klip ma już długość ujęcia: nie zmieniamy tempa, najwyżej dokładamy stopklatkę
    scenes = {s["id"]: s for s in p["scenes"]}
    jobs, meta = [], {}
    for n in numery:
        akt, k, klucz = UJ[n - 1][:3]
        sid = sid_ujecia(akt, k)
        src = Path(ARGS.klipy) / f"d{akt:02d}_{k:02d}.mp4"
        fd = scenes[sid]["duration"]
        out = HERE / "build" / "studio_klipy" / f"d{akt:02d}_{k:02d}_{fd}_{int(src.stat().st_mtime)}.mp4"  # nowy plik = nowa nazwa
        jobs.append((src, fd / FPS, out))
        meta[sid] = (out, klucz, n)
    with ThreadPoolExecutor(ARGS.j) as ex:
        list(ex.map(dopasuj, jobs))
    obraz = {sid: api.upload(pid, out, f"{sid[6:]} {klucz} · nowy rysunek {kiedy}.mp4") for sid, (out, klucz, n) in meta.items()}
    p = api.call(f"/projects/{pid}")
    ops = [{"type": "update_clip", "clip_id": c["id"], "changes": {"asset_id": obraz[c["scene_id"]]}}
           for c in p["sequence"]["clips"] if c["track_id"] == "v1" and c.get("scene_id") in obraz]
    for k in range(0, len(ops), 200):
        p = api.call(f"/projects/{pid}/edits", {"expected_revision": p["revision"], "operations": ops[k:k + 200]})
    nowe = []
    for s in p["scenes"]:
        if s["id"] in obraz:
            n = meta[s["id"]][2]
            linie = [x for x in s.get("description", "").split("\n") if not x.startswith("Nowy rysunek")]
            linie.append(f"Nowy rysunek ({kiedy}): {zmiany[str(n)]} — już w klipie na osi.")
            leg = {k: v for k, v in s.get("legacy", {}).items() if k != "do_renderu"}
            s = {**s, "asset_id": obraz[s["id"]], "description": "\n".join(linie)[:3000], "legacy": {**leg, "nowy_rysunek": kiedy}}
        nowe.append(s)
    p = api.call(f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": nowe}}, "PATCH")
    koniec = max(c["start"] + c["duration"] for c in p["sequence"]["clips"]) / FPS
    print(f"gotowe: nowy rysunek w {len(obraz)} ujęciach, oś {koniec:.1f} s, rewizja {p['revision']}", flush=True)
    return pid

def podmien_efekty(api, pid, p, UJ, nazwa):
    """Nowa ścieżka efektów (dzwiek_en/efekty.wav) na klip ścieżki Efekty (a3). Długości ujęć, obraz, lektor, muzyka
    i uwagi reżysera zostają. Długość filmu w pliku musi się zgadzać z osią (inaczej: --aktualizuj)."""
    wav = HERE / "dzwiek_en" / "efekty.wav"
    t = sum(u[5] for u in UJ)
    dur = min(round(t * FPS), math.floor(wav_len(wav) * FPS))
    a3 = [c for c in p["sequence"]["clips"] if c["track_id"] == "a3"]
    if len(a3) != 1 or a3[0]["duration"] != dur:
        raise SystemExit(f"oś efektów w projekcie ({[c['duration'] for c in a3]} kl.) ≠ plik ({dur} kl.) — użyj --aktualizuj")
    aid = api.upload(pid, wav, f"efekty — cały film ({nazwa}).wav")
    p = api.call(f"/projects/{pid}")
    p = api.call(f"/projects/{pid}/edits", {"expected_revision": p["revision"], "operations": [
        {"type": "update_clip", "clip_id": a3[0]["id"], "changes": {"asset_id": aid}}]})
    print(f"gotowe: nowa ścieżka efektów {aid} ({dur} kl.), rewizja {p['revision']}", flush=True)
    return pid


def main():
    from dane import HAK, LEKTOR, kwestia, okno_kwestii, ujecia
    aktorskie = {}  # model 3 (Multilingual) bez znaczników emocji
    api = Api(ARGS.port)
    tmp = HERE / "build" / "studio_klipy"
    tmp.mkdir(parents=True, exist_ok=True)
    if ARGS.projekt:
        pid = ARGS.projekt
    else:
        found = [p for p in api.call("/projects") if p["title"] == ARGS.tytul]
        pid = found[0]["id"] if found else api.call("/projects", {"title": ARGS.tytul, "language": "en", "production_mode": "documentary"})["id"]
    p = api.call(f"/projects/{pid}")
    have = {s["id"] for s in p["scenes"]}
    UJ = ujecia()
    if ARGS.aktualizuj:
        return aktualizuj(api, pid, p, UJ, tmp, okno_kwestii)
    if ARGS.efekty:
        return podmien_efekty(api, pid, p, UJ, ARGS.efekty)
    if ARGS.podmien:
        zmiany = json.loads(Path(ARGS.zmiany).read_text(encoding="utf-8"))
        return podmien(api, pid, p, UJ, [int(x) for x in ARGS.podmien.split(",")], zmiany["ujecia"], zmiany["kiedy"])
    if ARGS.podglad:
        zmiany = json.loads(Path(ARGS.zmiany).read_text(encoding="utf-8"))
        return podglad(api, pid, p, UJ, [int(x) for x in ARGS.podglad.split(",")], zmiany["ujecia"], zmiany["kiedy"])
    meta, jobs, t = [], [], 0.0
    for akt, k, klucz, kadr, ruch, sec, opis, dzwiek in UJ:
        f0, f1 = round(t * FPS), round((t + sec) * FPS)
        t += sec
        sid = sid_ujecia(akt, k)
        if sid in have:
            continue
        out = tmp / f"d{akt:02d}_{k:02d}_{f1 - f0}.mp4"  # liczba klatek w nazwie: inna długość ujęcia = nowy klip
        jobs.append((Path(ARGS.klipy) / f"d{akt:02d}_{k:02d}.mp4", (f1 - f0) / FPS, out))
        meta.append((akt, k, klucz, kadr, ruch, opis, dzwiek, f0, f1 - f0, out))
    print(f"projekt {pid}: ujęć {len(UJ)}, film {t:.1f} s, do wgrania {len(meta)}", flush=True)
    with ThreadPoolExecutor(ARGS.j) as ex:
        for n, _ in enumerate(ex.map(dopasuj, jobs), 1):
            if n % 20 == 0:
                print(f"  klipy: {n}/{len(jobs)}", flush=True)
    scenes, clips = [], []
    for akt, k, klucz, kadr, ruch, opis, dzwiek, f0, fd, out in meta:
        sid = sid_ujecia(akt, k)
        txt = kwestia(dzwiek) or ""
        aid = api.upload(pid, out, f"d{akt:02d}_{k:02d} {klucz}.mp4")
        description = opis_ujecia(klucz, kadr, ruch, opis, dzwiek, aktorskie)
        sc = {"id": sid, "title": ("Karta · " if kadr == "TYT" else "") + title_of(opis), "narration": txt,
              "description": description[:3000], "start": f0, "duration": fd, "timing": "measured", "mode": "upload",
              "animation": "static", "asset_id": aid, "role": "reconstruction",
              "legacy": {"flow_section_id": f"seq_a{akt:02d}", "akt": akt, "ujecie": k, "klucz": klucz,
                         "zrodlo": "output/warren-buffett/ujecia_a.py, ujecia_b.py (render.py)", "lektor": "Chatterbox Multilingual V2, przepis teatru"}}
        clips.append({"track_id": "v1", "asset_id": aid, "scene_id": sid, "title": sc["title"][:120], "start": f0, "duration": fd})
        wav = LEKTOR / f"{klucz}.wav"
        if txt and wav.exists():
            vaid = api.upload(pid, wav, f"lektor {klucz}.wav")
            sc["voice_asset_id"] = vaid
            clips.append({"track_id": "a1", "asset_id": vaid, "scene_id": sid, "title": f"Lektor · {txt[:80]}",
                          "start": f0 + round(okno_kwestii(dzwiek, klucz in HAK)[0] * FPS), "duration": max(1, math.ceil(wav_len(wav) * FPS)), "volume": LEKTOR_GLOSNOSC})
        scenes.append(sc)
    # muzyka i efekty: po jednym klipie na cały film (synteza efekty.py pod długości nagrań lektora)
    for track, name, vol in (("a2", "muzyka", 0.8), ("a3", "efekty", 1.0)):
        wav = HERE / "dzwiek_en" / f"{name}.wav"
        if not meta:
            break
        if any(c["track_id"] == track for c in p["sequence"]["clips"]):  # dokładane ujęcie: muzyka i efekty już są na osi
            continue
        if not wav.exists():
            print(f"brak {wav} — bez ścieżki {name} (JEZYK=en python efekty.py)", flush=True)
            continue
        clips.append({"track_id": track, "asset_id": api.upload(pid, wav, f"{name} — cały film.wav"),
                      "title": f"{name.capitalize()} · cały film", "start": 0,
                      "duration": min(round(t * FPS), math.floor(wav_len(wav) * FPS)), "volume": vol})
    p = api.call(f"/projects/{pid}")
    p = api.call(f"/projects/{pid}", {"expected_revision": p["revision"], "changes": {"scenes": p["scenes"] + scenes}}, "PATCH")
    ops = [{"type": "add_clip", "clip": c} for c in clips]
    for k in range(0, len(ops), 200):
        p = api.call(f"/projects/{pid}/edits", {"expected_revision": p["revision"], "operations": ops[k:k + 200]})
    print(f"gotowe: ujęć {len(p['scenes'])}, klipów na osi {len(p['sequence']['clips'])}, rewizja {p['revision']}", flush=True)
    if have:  # dołożone ujęcie w istniejącym projekcie — wpis do dziennika robi wykonawca (co i dlaczego), nie skrypt
        print(pid)
        return pid
    try:
        api.call(f"/projects/{pid}/flow/log", {"entry": {
            "who": "studio_pc.py", "kind": "wgranie",
            "summary": f"Warren Buffett EN do korekty reżysera: {len(scenes)} ujęć, lektor Chatterbox Multilingual V2 (przepis teatru, "
                       f"+2 dB), film {t:.0f} s, muzyka i efekty efekty.py; obraz z podglądu 720p",
            "details": "Lektor: Chatterbox Multilingual V2 z próbką ref_en_teatr_nizej_0.25pt, przepis teatru (tempo 1,06, "
                       "pauzy 0,85), 3 podejścia na kwestię, wybór bez wpadek (docos/wybor_bez_wpadek.py, docos/wpadki_lektora.py): "
                       "output/warren-buffett/lektor_en/podejscia/wybor.json. Render 1080p dopiero po akceptacji reżysera.",
            "files": ["output/warren-buffett/lektor_en.py", "docos/lektor_studio.py",
                      "output/warren-buffett/efekty.py", "output/warren-buffett/studio_pc.py"]}})
    except SystemExit as e:
        print("dziennik:", e)
    print(pid)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8876)
    ap.add_argument("--klipy", default=str(REPO / "klipy_warren_buffett_podglad720"))
    ap.add_argument("--projekt", default="")
    ap.add_argument("-j", type=int, default=3)
    ap.add_argument("--stopklatka", action="store_true",
                    help="dłuższe ujęcie bez nowego renderu: stary klip + stopklatka na końcu (przegląd w Studio; render robi reżyser na końcu)")
    ap.add_argument("--aktualizuj", action="store_true",
                    help="istniejący projekt: nowe długości ujęć, obraz z --klipy, kwestie i muzyka/efekty na nowe miejsca")
    ap.add_argument("--lektor", action="store_true",
                    help="przy --aktualizuj: nowe nagrania lektora (lektor_en/*.wav) na ścieżkę Lektor, z nowymi długościami")
    ap.add_argument("--kwestie", default="",
                    help="przy --lektor: tylko te kwestie (klucze ujęć, np. ognie,dzieki); nowa kwestia dostaje klip na ścieżce Lektor")
    ap.add_argument("--podglad", default="",
                    help="numery ujęć (np. 3,6,31): zmiana rysunku bez renderu — klatki kontrolne jako obraz w Bibliotece i opis zmiany")
    ap.add_argument("--podmien", default="",
                    help="numery ujęć: nowy rysunek — klipy z --klipy (render.py klipy) na miejsce starych, oś i dźwięk bez zmian")
    ap.add_argument("--efekty", default="",
                    help="nazwa wersji (np. „markery 16.11”): sama nowa ścieżka efektów z dzwiek_en/ na oś, reszta bez zmian")
    ap.add_argument("--zmiany", default="", help="przy --podglad: plik JSON {kiedy, ujecia: {numer: co się zmieniło}}")
    ap.add_argument("--tytul", default="Warren Buffett · The Richest Man on Earth Lived in a $31,500 House (EN, do korekty)")
    ARGS = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    if os.environ.get("JEZYK") != "en":
        raise SystemExit("ustaw JEZYK=en (wersja angielska: kwestie_en.py, lektor_en/)")
    main()
