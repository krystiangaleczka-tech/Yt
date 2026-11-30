"""Studio: Shorts „Italy Didn't Exist — How 7 States Became One” (pion 1080 × 1920) — etapy od Story Bible do ujęć.

Kopia studio_it.py filmu o Szamilu; Shorts nie ma podglądu na żywo (silnik w pionie), więc obraz ujęć to klipy mp4
z render.py (`klipy`), a nowy projekt zakłada `nowy`.

  python3 -I studio_it.py nowy      — nowy projekt (kanał Paper Theatre, sekwencja 1080 × 1920, 30 kl./s); id do studio.json
  python3 -I studio_it.py klipy [katalog] — klipy ujęć (render.py klipy / calosc) jako obraz ujęć i na oś v1

  python3 -I studio_it.py rozwoj   — Story Bible, fakty i źródła, księga świata i warsztat (nic poza tym nie rusza)
  python3 -I studio_it.py lektor   — kwestie lektora z lektor_en/*.wav na ścieżkę Lektor (a1), od oddechu w ujęciu
  python3 -I studio_it.py dzwiek   — muzyka (a2, głośność 0,8) i efekty (a3) z dzwiek_en/*.wav, po jednym klipie na cały
                                       film (efekty.py; próbkę zatwierdza reżyser — ZGODA="cytat" trafia do dziennika)
  python3 -I studio_it.py plan     — Master Story, akty, sekwencje, scenariusz, plan scen, reżyseria i ujęcia z rozpiski
                                       (dane.py); ujęcia Studio dopasowane po legacy.klucz; kontrola ciągłości i wpis w dzienniku
Studio musi działać (port 8876). Identyfikator projektu pamięta studio.json obok skryptu.
"""
import hashlib
import json
import math
import mimetypes
import wave
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import uuid
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/krystiangaleczka/Documents/YT")  # Studio i flowTypes.ts żyją w głównym katalogu (worktree filmu ma dowiązania)
FILM = REPO / "docs/filmy/zjednoczenie-wloch"
sys.path.insert(0, str(FILM / "ujecia"))
import ksiega  # noqa: E402
from dane import AKTY, HAK, LEKTOR, kwestia, okno_kwestii, ujecia  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
HEAD = {"Content-Type": "application/json", "X-Docos-Request": "1"}
STATE = HERE / "studio.json"
TITLE = "Italy Didn't Exist — How 7 States Became One (Shorts)"
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery", "kb": "Ken Burns po obrazie z wydarzeniem"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {1: 7}  # jedna jednostka

ZRODLA = [
    {"id": "src_wiki_unif", "title": "Italian unification", "author": "Wikipedia", "url": "https://en.wikipedia.org/wiki/Italian_unification",
     "accessed_at": "2026-11-30"},
    {"id": "src_wiki_plomb", "title": "Plombières Agreement", "author": "Wikipedia", "url": "https://en.wikipedia.org/wiki/Plombi%C3%A8res_Agreement",
     "accessed_at": "2026-11-30"},
    {"id": "src_wiki_mille", "title": "Expedition of the Thousand", "author": "Wikipedia", "url": "https://en.wikipedia.org/wiki/Expedition_of_the_Thousand",
     "accessed_at": "2026-11-30"},
    {"id": "src_wiki_lang", "title": "Languages of Italy", "author": "Wikipedia", "url": "https://en.wikipedia.org/wiki/Languages_of_Italy",
     "accessed_at": "2026-11-30"},
    {"id": "src_istat", "title": "L'uso della lingua italiana, dei dialetti e delle lingue straniere — anno 2024", "author": "ISTAT",
     "url": "https://www.istat.it/comunicato-stampa/luso-della-lingua-italiana-dei-dialetti-e-delle-lingue-straniere-anno-2024/",
     "accessed_at": "2026-11-30"},
    {"id": "src_ne", "title": "Admin 0 – Countries 1:110m", "author": "Natural Earth", "url": "https://www.naturalearthdata.com/",
     "accessed_at": "2026-11-30"},
]
UN, PL, MI, LA, IS, NE = (z["id"] for z in ZRODLA)
FAKTY = [
    ("In 1847 Austrian chancellor Metternich called Italy 'a geographical expression'.", UN, "VERIFIED", "List z 1847 r."),
    ("Around 1850 the Italian peninsula was divided into seven states, with Lombardy-Venetia under Austria.", UN, "VERIFIED",
     "Sardynia-Piemont, Lombardia-Wenecja, Parma, Modena, Toskania, Państwo Kościelne, Obojga Sycylii (bez San Marino)."),
    ("At Plombières (21 July 1858) Cavour secured French help against Austria in exchange for Nice and Savoy.", PL, "VERIFIED",
     "Cesja: traktat turyński 24.03.1860."),
    ("In 1859 France and Piedmont defeated Austria (Magenta, Solferino); Piedmont gained Lombardy, then Parma, Modena, Tuscany "
     "and the Romagna by plebiscites in 1860.", UN, "VERIFIED", ""),
    ("In May 1860 Garibaldi sailed from Quarto with about a thousand volunteers (the Redshirts) and took Sicily and Naples by "
     "October.", MI, "VERIFIED", "Ok. 1089 ochotników."),
    ("At Teano (26 October 1860) Garibaldi handed southern Italy to King Victor Emmanuel II and retired to Caprera, refusing "
     "rewards.", MI, "VERIFIED", ""),
    ("The Kingdom of Italy was proclaimed on 17 March 1861; Venetia joined in 1866 and Rome in 1870.", UN, "VERIFIED", ""),
    ("In 1861 only about 2.5% (De Mauro) to about 10% (Castellani) of Italians could speak Italian.", LA, "VERIFIED",
     "Lektor: „Maybe one in forty” (dolny szacunek)."),
    ("According to ISTAT, in 2015 45.9% of people in Italy spoke only or mainly Italian with their family; 53.6% in 2024.", IS,
     "VERIFIED", ""),
]


def call(path, body=None, method=None):
    req = urllib.request.Request(API + path, method=method or ("POST" if body is not None else "GET"), headers=HEAD,
                                 data=None if body is None else json.dumps(body).encode())
    try:
        with urllib.request.urlopen(req) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Studio odrzuciło {method or 'POST'} {path}: {e.code} {e.read().decode()[:800]}")


def pid():
    return json.loads(STATE.read_text())["pid"]


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    head = opis.split(";")[0].split(":")[0].strip()
    head = head[0].upper() + head[1:]
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def zapisz_flow(p, flow):
    return call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": flow}, "PUT")


def rozwoj():
    """Story Bible, fakty, źródła, księga świata i warsztat."""
    p = call(f"/projects/{pid()}")
    flow = dict(p["legacy"].get("production_flow") or {})
    flow.setdefault("version", 1)
    flow.update(factual=True, bible=ksiega.BIBLIA, world=ksiega.SWIAT, book=ksiega.WARSZTAT)
    for k, v in {"master": {"id": "master", "variants": [], "selected": None}, "acts": [], "sequences": [], "outlines": [],
                 "scripts": {}, "approved": {}, "reviews": [], "director": {"mode": "manual", "plans": {}, "customPatterns": []}}.items():
        flow.setdefault(k, v)
    p = zapisz_flow(p, flow)
    zrodla = [{"provider": "web", **z} for z in ZRODLA]
    fakty = [{"id": f"fact_{i:02d}", "claim": c, "source": next(z["title"] for z in ZRODLA if z["id"] == s), "source_id": s,
              "url": next(z["url"] for z in ZRODLA if z["id"] == s), "status": st, "note": n, "checked_at": "2026-11-29"}
             for i, (c, s, st, n) in enumerate(FAKTY, 1)]
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"sources": zrodla, "facts": fakty}}, "PATCH")
    print(f"projekt {p['id']} rev {p['revision']}: Story Bible, {len(fakty)} faktów, {len(zrodla)} źródeł, księga świata, warsztat")


def rozpiska():
    flat, out = iter(ujecia()), []
    for n, _, _, sceny in AKTY:
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            for bi, (btitle, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    out.append(dict(akt=n, nr=nr, scena=si, stitle=stitle, place=place, beat=bi, btitle=btitle, k=k, klucz=klucz,
                                    kadr=kadr, ruch=ruch, sec=sec, opis=opis, snd=snd, ref=f"d{n:02d}_{nr:02d}",
                                    oid=f"sc_d{n:02d}_{si}", bid=f"sc_d{n:02d}_{si}_b{bi}", sid=f"sc_d{n:02d}_{si}_b{bi}_s{k}"))
    return out


def plan():
    p = call(f"/projects/{pid()}")
    rows = rozpiska()
    old = p["legacy"].get("production_flow") or {}
    flow = {**old, "version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT,
            "acts": [], "sequences": [], "outlines": [], "scripts": {},
            "director": {"mode": "manual", "plans": {}, "customPatterns": []}}
    flow["master"] = node("master", TITLE, " ".join(a[2] for a in AKTY))
    n0 = sum(r["akt"] == 0 for r in rows)
    flow["world"]["prologue"] = {"1": n0}
    t = 0.0
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{n:02d}", f"seq_d{n:02d}"
        owner = "act_01" if n == 0 else act
        mine = [r for r in rows if r["akt"] == n]
        if n != 0:
            opis = aopis if n != 1 or not any(a[0] == 0 for a in AKTY) else next(a[2] for a in AKTY if a[0] == 0) + " " + aopis
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", opis))
        flow["sequences"].append({**node(seq, f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · {atitle}",
                                         " → ".join(s[0] for s in sceny) + "."), "actId": owner,
                                  "seconds": round(sum(r["sec"] for r in mine), 1)})
        flow["scripts"][owner] = "\n\n".join(x for x in [flow["scripts"].get(owner, "")] + [kwestia(r["snd"]) for r in mine] if x)
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            oid = f"sc_d{n:02d}_{si}"
            srows = [r for r in mine if r["scena"] == si]
            s0, nap = t, NAPIECIE[n]
            beats, shots = [], []
            for bi, (btitle, _) in enumerate(beaty, 1):
                brows = [r for r in srows if r["beat"] == bi]
                beats.append({"id": f"{oid}_b{bi}", "title": btitle, "goal": "; ".join(r["opis"] for r in brows)[:3900],
                              "tensionBefore": max(0, nap - 1), "tensionAfter": min(10, nap + (1 if bi == len(beaty) else 0)),
                              "viewerKnows": " ".join(kwestia(r["snd"]) for r in brows)[:1900], "characterKnows": "",
                              "soundCue": "; ".join(r["snd"] for r in brows if r["snd"] and not r["snd"].startswith("L:"))[:990],
                              "patternId": "exposition" if any(r["kadr"] == "TYT" for r in brows) else
                              ("rapid-intercut" if any(r["ruch"] == "szarp" for r in brows) else
                               "evidence" if n == 6 else "slow-burn")})
                for r in brows:
                    shots.append({"id": r["sid"], "beatId": r["bid"], "typeId": TYPE[r["kadr"]], "title": tytul(r["opis"]),
                                  "description": f"[{tc(t)}–{tc(t + r['sec'])}] ({KADR[r['kadr']]} · {RUCH[r['ruch']]}) {r['opis']}",
                                  "duration": r["sec"], "transition": "dip" if r["kadr"] == "TYT" else "cut", "sound": r["snd"]})
                    r["t0"], r["title"] = t, tytul(r["opis"])
                    t += r["sec"]
            flow["outlines"].append({**node(oid, stitle, f"{place}. Beaty: " + ", ".join(b[0] for b in beaty) + "."),
                                     "sectionId": seq, "seconds": round(t - s0, 1)})
            flow["director"]["plans"][oid] = {"outlineId": oid, "sourceSignature": "", "patternId": beats[0]["patternId"],
                                              "mode": "manual", "notes": f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · scena {si} · "
                                              f"{tc(s0)}–{tc(t)} Shortsa. Rozpiska: docs/filmy/zjednoczenie-wloch/ujecia/dane.py",
                                              "beats": beats, "shots": shots}
    # etapy, które były już zatwierdzone, dostają nowy podpis (ZATWIERDZ=…); inaczej zmiana planu zostawia je nieaktualne
    zatw = os.environ.get("ZATWIERDZ", "")
    signed = subprocess.run(["node", "--experimental-strip-types", str(HERE / "podpisy.mjs"),
                             str(REPO / "apps/studio/src/flowTypes.ts")], input=json.dumps(flow), capture_output=True, text=True,
                            check=True, env={**os.environ, "ZATWIERDZ": zatw}).stdout
    p = zapisz_flow(p, json.loads(signed))

    # ujęcia: istniejące zostają (uwagi, markery), zmienia się opis, kwestia i miejsce na osi
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    by_key = {s["legacy"]["klucz"]: s for s in p["scenes"] if s["legacy"].get("klucz")}
    scenes, cursor = [], 0
    for r in rows:
        frames = max(1, round(r["sec"] * fps))
        s = by_key.get(r["klucz"]) or {"mode": "search", "asset_id": None, "voice_asset_id": None, "variants": [], "fact_ids": [],
                                       "role": "illustration", "locked": False, "animation": "static", "timing": "estimated"}
        jego = [l for l in (s.get("director_notes") or "").split("\n") if l.strip() and not AUTO_UWAGA.match(l.strip())]
        auto_ = f"Kadr: {KADR[r['kadr']]} · {RUCH[r['ruch']]}. Beat: {r['btitle']}. Dźwięk: {r['snd']}"
        s.update(title=f"{r['stitle']} · {r['nr']:02d} · {r['title']}", narration=kwestia(r["snd"]), description=r["opis"],
                 director_notes=("\n\n".join([auto_] + (["\n".join(jego)] if jego else [])))[:3000],
                 start=cursor, duration=frames,
                 prompt=f"Rysowane kodem: output/zjednoczenie-wloch/ujecia.py, funkcja s_{r['klucz']} ({r['ref']}); klip mp4 z render.py.",
                 motion_prompt=RUCH[r["ruch"]] if r["ruch"] != "stat" else "", search_query=r["title"],
                 legacy={**s.get("legacy", {}), "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                         "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"],
                         "flow_director_kind": TYPE[r["kadr"]], "klucz": r["klucz"]})
        scenes.append(s)
        cursor += frames
    # klipy osi, których ujęcia znikają z rozpiski (przebudowa 28.11: wszystkie ujęcia szkicu D), wypadają przed zapisem ujęć
    # (operacja osi `remove_clip`); NOWA_OS=1 zdejmuje też klipy ujęć, które zostają, bo stoją w starych miejscach — `klatki`
    # kładzie je od nowa w miejscu ujęcia
    zostaja = {s.get("id") for s in scenes if s.get("id")}
    usun = [c for c in p["sequence"]["clips"] if (c.get("scene_id") and c["scene_id"] not in zostaja)
            or (os.environ.get("NOWA_OS") == "1" and c["track_id"] == "v1")]
    for i in range(0, len(usun), 200):
        p = call(f"/projects/{p['id']}/edits", {"expected_revision": p["revision"],
                                                 "operations": [{"type": "remove_clip", "clip_id": c["id"]} for c in usun[i:i + 200]]})
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    rep = call(f"/projects/{p['id']}/continuity/check", {})
    tot = rep["totals"]
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or ('akt ' + str(i.get('unit')))} {i['rule']}: {i['message']}")
    call(f"/projects/{p['id']}/flow/log", {"entry": {
        "who": "Claude (studio_it.py)", "kind": "tworzenie",
        "summary": f"Plan filmu wgrany z rozpiski: {len(AKTY)} jednostek (prolog + {len(AKTY) - 1} aktów), {len(rows)} ujęć, {tc(t)}",
        "details": f"Kontrola ciągłości (waga 3 / 2 / 1): {tot.get('3', 0)} / {tot.get('2', 0)} / {tot.get('1', 0)}. Źródło: "
                   "Shorts w pionie 9:16, kąt „Zemsta za Toronto” (reżyser 29.11.2026: „zrób mi shorts tak jak robiliśmy w Grunwald”, "
                   "wybór kąta „Zemsta za Toronto (polecam)”); ujęcia "
                   "narysowane kodem (output/zjednoczenie-wloch, klipy mp4).",
        "files": ["docs/filmy/zjednoczenie-wloch/ujecia/dane.py", "docs/filmy/zjednoczenie-wloch/ujecia/ksiega.py"]}})
    print(f"projekt {p['id']} | {len(rows)} ujęć, {tc(t)} | kontrola {tot.get('3', 0)}/{tot.get('2', 0)}/{tot.get('1', 0)}")


def upload(pid_, path, name):
    b = uuid.uuid4().hex
    head = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
            f"Content-Type: {mimetypes.guess_type(name)[0] or 'image/png'}\r\n\r\n").encode()
    req = urllib.request.Request(API + f"/projects/{pid_}/media", method="POST", data=head + path.read_bytes() + f"\r\n--{b}--\r\n".encode(),
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}", "X-Docos-Request": "1"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)["asset"]["id"]


def nowy():
    """Nowy projekt Shortsa w kanale Paper Theatre (ten sam co filmy), sekwencja 1080 × 1920."""
    if STATE.exists():
        raise SystemExit(f"projekt już jest: {pid()}")
    wzor = call("/projects/prj_738d7663d85e4b2d")  # film o Szamilu: kanał Paper Theatre
    p = call("/projects", {"title": TITLE, "language": "en", "channel_id": wzor["channel_id"], "production_mode": "documentary",
                           "film_format": "teatr papierowy · Shorts 9:16 · Zjednoczenie Włoch 1850–1870"})
    STATE.write_text(json.dumps({"pid": p["id"]}, ensure_ascii=False, indent=1))
    p = call(f"/projects/{p['id']}/edits", {"expected_revision": p["revision"],
                                            "operations": [{"type": "set_sequence", "changes": {"width": 1080, "height": 1920}}]})
    STATE.write_text(json.dumps({"pid": p["id"]}, ensure_ascii=False, indent=1))
    print(f"nowy projekt {p['id']} | sekwencja {p['sequence']['width']} × {p['sequence']['height']}")


def klipy(args):
    """Klipy ujęć (dNN_KK.mp4 z render.py) jako obraz ujęć i na oś v1, każdy w miejscu i długości swojego ujęcia."""
    pid_ = pid()
    kat = Path(args[0]) if args else HERE / "probki" / "zjednoczenie_calosc"
    done = {}
    for r in rozpiska():
        mp4 = kat / f"{r['ref']}.mp4"
        if mp4.exists():
            done[r["klucz"]] = upload(pid_, mp4, f"{r['ref']} {r['klucz']}.mp4")
    p = call(f"/projects/{pid_}")
    scenes = [{**s, **({"asset_id": done[k], "mode": "upload", "animation": "static"} if (k := s["legacy"].get("klucz")) in done else {})}
              for s in p["scenes"]]
    p = call(f"/projects/{pid_}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    on_axis = {c.get("scene_id"): c for c in p["sequence"]["clips"] if c["track_id"] == "v1"}
    mine = [s for s in p["scenes"] if s["legacy"].get("klucz") in done]
    ops = [{"type": "update_clip", "clip_id": on_axis[s["id"]]["id"], "changes": {"asset_id": s["asset_id"]}} for s in mine if s["id"] in on_axis]
    if ops:
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops})
    for s in sorted(mine, key=lambda s: s["start"]):
        if s["id"] not in on_axis:
            p = call(f"/projects/{pid_}/scenes/{s['id']}/to-timeline", {"expected_revision": p["revision"]})
    print(f"klipy: {len(done)} ujęć | klipów na osi {len(p['sequence']['clips'])} | rewizja {p['revision']}")


def dzwiek():
    """Muzyka (a2) i efekty (a3), po jednym klipie na cały film — wzór: „Bonnie and Clyde” studio_film.dzwiek. Stare klipy
    a2/a3 schodzą z osi; klip nie wychodzi poza koniec ostatniego ujęcia."""
    pid_ = pid()
    p = call(f"/projects/{pid_}")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    total = max(s["start"] + s["duration"] for s in p["scenes"])
    ops = [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] in ("a2", "a3")]
    wgrane = []
    for track, name, vol in (("a2", "muzyka", 0.8), ("a3", "efekty", 1.0)):
        wav = HERE / "dzwiek_en" / f"{name}.wav"
        if not wav.exists():
            print(f"brak {wav} — bez ścieżki {name}")
            continue
        aid = upload(pid_, wav, f"{name} — cały film.wav")
        with wave.open(str(wav)) as w:
            frames = min(total, math.floor(w.getnframes() / w.getframerate() * fps))
        ops.append({"type": "add_clip", "clip": {"track_id": track, "asset_id": aid, "title": f"{name.capitalize()} · cały film",
                                                 "start": 0, "duration": frames, "volume": vol}})
        wgrane.append(f"{name} {frames / fps:.1f} s")
    p = call(f"/projects/{pid_}")  # wgrane pliki podbiły rewizję
    p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops})
    zgoda = os.environ.get("ZGODA", "")
    call(f"/projects/{pid_}/flow/log", {"entry": {
        "who": "studio_it.py", "kind": "wgranie", "summary": "Dźwięk wgrany: " + ", ".join(wgrane),
        "details": "Muzyka i efekty: synteza w numpy, output/zjednoczenie-wloch/efekty_it.py — Włochy 1850–1870 (własna tarantela: "
                   "mandolina z tremolo, akordeon, tamburyn; walczyk fortepianu w Plombières; werbel i fanfara bersalierów przy wojnie "
                   "1859 r.; fanfara blachy i dzwon przy Królestwie), przystanki na gagach; efekty na słowach lektora i na każdym "
                   "znaku „à la After Effects” (pop, pisanie dymków, moneta przy +1, kasa, drzwi, osioł, dzwony wiosek, kreda, szum "
                   "telewizora, przejścia: przelot, spalenie, pierścień, przetarcie); pod lektorem ściszone. "
                   "Bez głosów ludzi." + (f" Próbkę zatwierdził reżyser: „{zgoda}”." if zgoda else " Brzmienie muzyki czeka na zgodę reżysera."),
        "files": ["output/zjednoczenie-wloch/efekty_it.py"]}})
    print(f"dźwięk: {', '.join(wgrane) or 'nic'} | klipów na osi {len(p['sequence']['clips'])} | rewizja {p['revision']}")


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def lektor():
    """Lektor (ścieżka a1, klip na kwestię, od oddechu w ujęciu) — wzór: „Bonnie and Clyde” studio_film.dzwiek(lektor=True).
    Plik wgrywa się raz (studio.json pamięta jego sumę), zmieniona kwestia albo nowe nagranie idą od nowa."""
    st = json.loads(STATE.read_text())
    pid_ = st["pid"]
    p = call(f"/projects/{pid_}")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    by_shot = {s["legacy"].get("flow_director_shot_id"): s for s in p["scenes"]}
    ops = [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] == "a1"]
    brak = []
    for r in rozpiska():
        if not kwestia(r["snd"]):
            continue
        sc, wav = by_shot[r["sid"]], LEKTOR / f"{r['klucz']}.wav"
        meta = json.loads(wav.with_suffix(".json").read_text()) if wav.with_suffix(".json").exists() else {}
        if not wav.exists() or meta.get("text") != kwestia(r["snd"]):
            brak.append(r["klucz"])
            continue
        cached = st.setdefault("lektor", {}).get(r["klucz"])
        if not cached or cached["sha"] != _sha(wav):
            cached = st["lektor"][r["klucz"]] = {"asset": upload(pid_, wav, f"lektor {r['ref']} {r['klucz']}.wav"), "sha": _sha(wav)}
            STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1))
        start = sc["start"] + round(okno_kwestii(r["snd"], r["klucz"] in HAK)[0] * fps)  # w haku krótszy oddech
        ops.append({"type": "add_clip", "clip": {"track_id": "a1", "asset_id": cached["asset"], "scene_id": sc["id"],
                                                 "title": f"Lektor · {kwestia(r['snd'])[:80]}", "start": start,
                                                 "duration": max(1, math.ceil(meta["duration"] * fps))}})
    p = call(f"/projects/{pid_}")  # wgrane pliki podbiły rewizję
    for i in range(0, len(ops), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    n1 = sum(c["track_id"] == "a1" for c in p["sequence"]["clips"])
    call(f"/projects/{pid_}/flow/log", {"entry": {
        "who": "studio_it.py", "kind": "wgranie", "summary": f"Lektor wgrany: {n1} kwestii na ścieżce Lektor",
        "details": "Klon głosu autora (Chatterbox Multilingual, przepis TEATR, jedno podejście na kwestię, ziarno 42; "
                   "lektor_studio.py podejscia --teatr, TEATR_TEMPO=1.08, PAUZY_SKALA=0.8 — Shorts ≤ 60 s). Długości ujęć z nagrań "
                   "(dane.nagranie), wydarzenia na słowach (slowa.py)." + (f" Bez nagrania: {', '.join(brak)}." if brak else ""),
        "files": ["output/zjednoczenie-wloch/lektor_en.py", "output/zjednoczenie-wloch/lektor_en/"]}})
    print(f"lektor: {n1} klipów | bez nagrania: {', '.join(brak) or '—'} | rewizja {p['revision']}")


if __name__ == "__main__":
    if sys.argv[1] == "klipy":
        klipy(sys.argv[2:])
        sys.exit(0)
    {"nowy": nowy, "rozwoj": rozwoj, "plan": plan, "lektor": lektor, "dzwiek": dzwiek}[sys.argv[1]]()
