"""Studio: Shorts „Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts” (pion 1080 × 1920) — etapy od Story Bible do ujęć.

Kopia studio_lt.py filmu o Szamilu; Shorts nie ma podglądu na żywo (silnik w pionie), więc obraz ujęć to klipy mp4
z render.py (`klipy`), a nowy projekt zakłada `nowy`.

  python3 -I studio_lt.py nowy      — nowy projekt (kanał Paper Theatre, sekwencja 1080 × 1920, 30 kl./s); id do studio.json
  python3 -I studio_lt.py klipy [katalog] — klipy ujęć (render.py klipy / calosc) jako obraz ujęć i na oś v1

  python3 -I studio_lt.py rozwoj   — Story Bible, fakty i źródła, księga świata i warsztat (nic poza tym nie rusza)
  python3 -I studio_lt.py lektor   — kwestie lektora z lektor_en/*.wav na ścieżkę Lektor (a1), od oddechu w ujęciu
  python3 -I studio_lt.py dzwiek   — muzyka (a2, głośność 0,8) i efekty (a3) z dzwiek_en/*.wav, po jednym klipie na cały
                                       film (efekty.py; próbkę zatwierdza reżyser — ZGODA="cytat" trafia do dziennika)
  python3 -I studio_lt.py plan     — Master Story, akty, sekwencje, scenariusz, plan scen, reżyseria i ujęcia z rozpiski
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
FILM = REPO / "docs/filmy/litwa-1992"
sys.path.insert(0, str(FILM / "ujecia"))
import ksiega  # noqa: E402
from dane import AKTY, HAK, LEKTOR, LEKTOR_EASE_OUT, kwestia, okno_kwestii, ujecia  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
HEAD = {"Content-Type": "application/json", "X-Docos-Request": "1"}
STATE = HERE / "studio.json"
TITLE = "Lithuania 1992 — Olympic Bronze in Grateful Dead Shirts (Shorts)"
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery", "kb": "Ken Burns po obrazie z wydarzeniem"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {1: 7}  # jedna jednostka

ZRODLA = [
    {"id": "src_fiba", "title": "Men's Olympic Basketball Tournament 1992: CIS–LTU 78–82", "author": "FIBA",
     "url": "https://www.fiba.basketball/en/history/320-mens-olympic-basketball-tournament/2539/games/16001-CIS-LTU", "accessed_at": "2026-12-01"},
    {"id": "src_lob", "title": "Unified Team vs. Lithuania, 78-82, 1992 Olympic Games - 3rd Place Game", "author": "Land of Basketball",
     "url": "https://www.landofbasketball.com/olympics/box_scores/1992_uni_lit_1.htm", "accessed_at": "2026-12-01"},
    {"id": "src_todt", "title": "The Other Dream Team", "author": "Wikipedia", "url": "https://en.wikipedia.org/wiki/The_Other_Dream_Team",
     "accessed_at": "2026-12-01"},
    {"id": "src_snopes", "title": "Did the Grateful Dead Fund Lithuania's Olympic Basketball Team?", "author": "Snopes (Dan Evon, 2021)",
     "url": "https://www.snopes.com/fact-check/grateful-dead-lithuania-basketball/", "accessed_at": "2026-12-01"},
    {"id": "src_r1988", "title": "Basketball at the 1988 Summer Olympics – Men's team rosters", "author": "Wikipedia",
     "url": "https://en.wikipedia.org/wiki/Basketball_at_the_1988_Summer_Olympics_%E2%80%93_Men%27s_team_rosters", "accessed_at": "2026-12-01"},
    {"id": "src_r1992", "title": "Basketball at the 1992 Summer Olympics – Men's team rosters", "author": "Wikipedia",
     "url": "https://en.wikipedia.org/wiki/Basketball_at_the_1992_Summer_Olympics_%E2%80%93_Men%27s_team_rosters", "accessed_at": "2026-12-01"},
    {"id": "src_blok", "title": "Soviet economic blockade of Lithuania", "author": "Wikipedia",
     "url": "https://en.wikipedia.org/wiki/Soviet_economic_blockade_of_Lithuania", "accessed_at": "2026-12-01"},
]
FI, LB, TD, SN, R88, R92, BL = (z["id"] for z in ZRODLA)
FAKTY = [
    ("Lithuania beat the Unified Team 82–78 in the bronze medal game on 8 August 1992.", FI, "VERIFIED", "Też Land of Basketball."),
    ("The Lithuanian team wore the slam-dunking skeleton tie-dye shirts to accept their bronze medals.", TD, "VERIFIED", ""),
    ("The USA Dream Team beat Lithuania 127–76 in the semifinal.", TD, "VERIFIED", ""),
    ("Volkov, Tikhonenko, Miglinieks and Belostenny won Olympic gold with Sabonis, Marčiulionis, Kurtinaitis and Chomičius for the "
     "USSR in 1988 and played for the Unified Team in 1992.", R92, "VERIFIED", "Składy 1988: src_r1988."),
    ("The Grateful Dead wrote a $5,000 check and granted Lithuania the rights to sell a Dead t-shirt.", SN, "VERIFIED",
     "Snopes: Mostly True — zespół nie był jedynym sponsorem; zyski z koszulek głównie na Atlantę 1996."),
    ("Marčiulionis and Donnie Nelson knocked on the door of a garage in San Francisco where the Dead were rehearsing.", SN, "VERIFIED",
     "Za NBC Olympics 2012."),
    ("About 20,000 shirts sold in the first week (Grateful Dead spokesman Dennis McNally, 1992).", SN, "VERIFIED", ""),
    ("Lithuania declared independence on 11 March 1990; Moscow imposed an economic blockade from 18 April to 2 July 1990.", BL,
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
    # 1.12: tytuły „Przejście” i „0,3 s „bronze game”” nic nie mówiły na osi — pomijam zdanie o przejściu i chwilę na słowie
    if opis.startswith("Przejście") and ". " in opis:
        opis = opis.split(". ", 1)[1]
    opis = re.sub(r"^\d+,\d+ s „[^”]*”:\s*", "", opis)
    head = opis.split(". ")[0].split(";")[0].split(":")[0].strip()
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
              "url": next(z["url"] for z in ZRODLA if z["id"] == s), "status": st, "note": n, "checked_at": "2026-12-01"}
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
                                              f"{tc(s0)}–{tc(t)} Shortsa. Rozpiska: docs/filmy/litwa-1992/ujecia/dane.py",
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
                 prompt=f"Rysowane kodem: output/litwa-1992/ujecia.py, funkcja s_{r['klucz']} ({r['ref']}); klip mp4 z render.py.",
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
        "who": "Claude (studio_lt.py)", "kind": "tworzenie",
        "summary": f"Plan filmu wgrany z rozpiski: {len(AKTY)} jednostek (prolog + {len(AKTY) - 1} aktów), {len(rows)} ujęć, {tc(t)}",
        "details": f"Kontrola ciągłości (waga 3 / 2 / 1): {tot.get('3', 0)} / {tot.get('2', 0)} / {tot.get('1', 0)}. Źródło: "
                   "Shorts w pionie 9:16, Litwa 1992 (reżyser 1.12.2026: „/short-tematy … Wybierz najlepszy · /short-nowy”); "
                   "próbka dwóch otwarć (podium_a, podium_b) do wyboru; ujęcia "
                   "narysowane kodem (output/litwa-1992, klipy mp4).",
        "files": ["docs/filmy/litwa-1992/ujecia/dane.py", "docs/filmy/litwa-1992/ujecia/ksiega.py"]}})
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
                           "film_format": "teatr papierowy · Shorts 9:16 · Litwa 1992, brąz w koszulkach Grateful Dead"})
    STATE.write_text(json.dumps({"pid": p["id"]}, ensure_ascii=False, indent=1))
    p = call(f"/projects/{p['id']}/edits", {"expected_revision": p["revision"],
                                            "operations": [{"type": "set_sequence", "changes": {"width": 1080, "height": 1920}}]})
    STATE.write_text(json.dumps({"pid": p["id"]}, ensure_ascii=False, indent=1))
    print(f"nowy projekt {p['id']} | sekwencja {p['sequence']['width']} × {p['sequence']['height']}")


def klipy(args):
    """Klipy ujęć (dNN_KK.mp4 z render.py) jako obraz ujęć i na oś v1, każdy w miejscu i długości swojego ujęcia."""
    pid_ = pid()
    kat = Path(args[0]) if args else HERE / "probki" / "litwa_calosc"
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
        "who": "studio_lt.py", "kind": "wgranie", "summary": "Dźwięk wgrany: " + ", ".join(wgrane),
        "details": "Muzyka i efekty: synteza w numpy, output/litwa-1992/efekty_lt.py; efekty na słowach lektora i na każdym "
                   "znaku „à la After Effects”; pod lektorem ściszone. "
                   "Bez głosów ludzi." + (f" Próbkę zatwierdził reżyser: „{zgoda}”." if zgoda else " Brzmienie muzyki czeka na zgodę reżysera."),
        "files": ["output/litwa-1992/efekty_lt.py"]}})
    print(f"dźwięk: {', '.join(wgrane) or 'nic'} | klipów na osi {len(p['sequence']['clips'])} | rewizja {p['revision']}")


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()[:16]


def ease_out_lektora(x, sr, sek, db):
    """Łagodne ściszenie końca kwestii (dane.LEKTOR_EASE_OUT): od `sek` s przed końcem głosu do jego końca wzmocnienie
    schodzi krzywą ease z 1 do 10^(db/20) i tak zostaje do końca pliku."""
    import numpy as _np
    glos = _np.nonzero(_np.abs(x) > 0.01)[0]
    if not len(glos):
        return x
    koniec = glos[-1] / sr
    t = _np.arange(len(x)) / sr
    u = _np.clip((t - (koniec - sek)) / sek, 0, 1)
    u = u * u * (3 - 2 * u)
    return x * (1 + (10 ** (db / 20) - 1) * u)


def _ease_out_wav(wav, sek, db):
    """Kopia nagrania z łagodnie ściszonym końcem (dzwiek_en/lektor_<klucz>_ease.wav) — tę wgrywa się do Studio."""
    import numpy as np
    with wave.open(str(wav)) as w:
        sr, ch, sw = w.getframerate(), w.getnchannels(), w.getsampwidth()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    x = x.reshape(-1, ch)
    y = np.stack([ease_out_lektora(x[:, c], sr, sek, db) for c in range(ch)], 1)
    out = HERE / "dzwiek_en" / f"lektor_{wav.stem}_ease.wav"
    out.parent.mkdir(exist_ok=True)
    with wave.open(str(out), "wb") as w:
        w.setnchannels(ch), w.setsampwidth(sw), w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
    return out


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
        if r["klucz"] in LEKTOR_EASE_OUT:  # reżyser 1.12: ease-out końca kwestii (plik do Studio, nagranie zostaje)
            wav = _ease_out_wav(wav, *LEKTOR_EASE_OUT[r["klucz"]])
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
        "who": "studio_lt.py", "kind": "wgranie", "summary": f"Lektor wgrany: {n1} kwestii na ścieżce Lektor",
        "details": "Klon głosu autora (Chatterbox Multilingual, przepis TEATR, jedno podejście na kwestię, ziarno 42; "
                   "lektor_studio.py podejscia --teatr, TEATR_TEMPO=1.14, PAUZY_SKALA=0.6 — Shorts ≤ 60 s). Długości ujęć z nagrań "
                   "(dane.nagranie), wydarzenia na słowach (slowa.py)." + (f" Bez nagrania: {', '.join(brak)}." if brak else ""),
        "files": ["output/litwa-1992/lektor_en.py", "output/litwa-1992/lektor_en/"]}})
    print(f"lektor: {n1} klipów | bez nagrania: {', '.join(brak) or '—'} | rewizja {p['revision']}")


if __name__ == "__main__":
    if sys.argv[1] == "klipy":
        klipy(sys.argv[2:])
        sys.exit(0)
    {"nowy": nowy, "rozwoj": rozwoj, "plan": plan, "lektor": lektor, "dzwiek": dzwiek}[sys.argv[1]]()
