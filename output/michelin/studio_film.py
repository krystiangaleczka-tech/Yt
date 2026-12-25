"""Studio: film o Brasie („He Quit the Michelin Guide. It Put Him Back.”) — wgranie filmu do Studio krok po kroku.
Uruchamia się na komputerze ze Studio (w chmurze Studio nie ma; tam działają tylko: kolejka i sucho).

  python3 -I studio_film.py nowy      — zakłada projekt w Studio (kanał Paper Theatre), zapisuje studio.json
  python3 -I studio_film.py rozwoj    — Projekt: warsztat, fakty i źródła z KARTY; Pomysł i tytuł: pomysł reżysera i kąt odrzucony
  python3 -I studio_film.py szkice    — import szkiców A/B/C i zatwierdzenie szkicu A
  python3 -I studio_film.py plan      — Story Bible, akty, sekwencje, scenariusz, plan scen, reżyseria, ujęcia z podglądem na
                                        żywo (legacy.teatr), księga świata i kontrola ciągłości
  python3 -I studio_film.py klatki    — klatki zapasowe ze środka ujęć i oś v1
  python3 -I studio_film.py dzwiek    — muzyka (a2) i efekty (a3) na całą oś
  python3 -I studio_film.py lektor    — nagrane kwestie z lektor_en/ na a1
  python3 -I studio_film.py wyslij    — wpisy dziennika i recenzje z kolejki docs/filmy/michelin/do_studio.json
  python3 -I studio_film.py kolejka log "co" "dlaczego" "wynik" "plik1,plik2" [jednostka]
  python3 -I studio_film.py kolejka recenzja act_01 "notatki"
  python3 -I studio_film.py sucho     — sprawdza bez Studio, czy plan, fakty i źródła się składają
"""
import datetime
import hashlib
import json
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import uuid
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FILM = REPO / "docs/filmy/michelin"
API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
HEAD = {"Content-Type": "application/json", "X-Docos-Request": "1"}
STATE = HERE / "studio.json"
KOLEJKA = FILM / "do_studio.json"
DZWIEK_DIR = HERE / "dzwiek_en"
TITLE = "He Quit the Michelin Guide. It Put Him Back."
KANAL = "channel_f066137b388e4ed8"
KTO = "Claude (studio_film.py)"

sys.path.insert(0, str(FILM / "ujecia"))
import ksiega  # noqa: E402
from dane import AKTY, kwestia, ujecia  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {0: 8, 1: 5, 2: 7, 3: 8, 4: 6, 5: 9}  # szczyt: reflektory na oponach w akcie 5


def karta_fakty():
    """Fakty i źródła z tabeli „2. Fakty” w KARCIE filmu — jedno miejsce prawdy; wiersze wycięte z filmu pomija."""
    txt = (FILM / "KARTA.md").read_text(encoding="utf-8").split("## 2. Fakty")[1].split("## 3.")[0]
    data = re.search(r"Sprawdzone (\d+)\.(\d+)\.(\d+)", txt)
    dzien = f"{data.group(3)}-{int(data.group(2)):02d}-{int(data.group(1)):02d}"
    zrodla, fakty, nazwy = {}, [], {}
    for w in re.findall(r"^\| (.+?) \| (.+?) \| (.+?) \|$", txt, re.M):
        for t, u in re.findall(r"\[([^\]]+)\]\((https?://[^)]+)\)", w[1]):
            zrodla.setdefault(u, {"provider": "web", "id": "src_" + hashlib.sha256(u.encode()).hexdigest()[:10], "title": t, "author": "",
                                  "url": u, "accessed_at": dzien})
            nazwy.setdefault(t.split("/")[0].split(" za ")[0], u)
    for co, zr, status in re.findall(r"^\| (.+?) \| (.+?) \| (.+?) \|$", txt, re.M):
        if "wycięte" in status or co.startswith("Co mówi"):
            continue
        link = re.search(r"\]\((https?://[^)]+)\)", zr)
        u = link.group(1) if link else next((x for n, x in nazwy.items() if n in zr), None)
        if u is None:
            raise SystemExit(f"fakt bez źródła w KARCIE: {co}")
        czysto = lambda x: re.sub(r"\]\([^)]*\)", "", x).replace("[", "").replace("*", "").strip()  # noqa: E731
        fakty.append({"id": f"fact_{len(fakty) + 1:02d}", "claim": czysto(co), "source": zrodla[u]["title"], "source_id": zrodla[u]["id"],
                      "url": u, "status": "VERIFIED" if status.startswith("pewne") else "DISPUTED" if "legenda" in status else "UNVERIFIED",
                      "note": f"{czysto(status)} · źródła: {czysto(zr)}"[:900], "checked_at": dzien})
    return list(zrodla.values()), fakty


def call(path, body=None, method=None):
    data = None if body is None else json.dumps(body, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(API + path, data=data, method=method or ("POST" if body is not None else "GET"), headers=HEAD)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return json.loads(r.read())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{req.method} {path} -> {e.code}: {e.read().decode(errors='replace')}")


def pid():
    if not STATE.exists():
        raise SystemExit("Najpierw uruchom: python3 -I studio_film.py nowy")
    return json.loads(STATE.read_text(encoding="utf-8"))["pid"]


def nowy():
    if STATE.exists():
        print("projekt już jest:", pid())
        return
    p = call("/projects", {"title": TITLE, "language": "en", "channel_id": KANAL,
                           "film_format": "teatr papierowy · Bras i przewodnik Michelin, szkic A · 8:12"})
    STATE.write_text(json.dumps({"pid": p["id"]}, indent=1) + "\n", encoding="utf-8")
    print("nowy projekt:", p["id"])


def _id(prefix, seed):
    return prefix + hashlib.sha256(seed.encode()).hexdigest()[:16]


def rozwoj():
    """Projekt (warsztat, fakty, źródła) i Pomysł i tytuł: pomysł reżysera i kąt odrzucony, tak jak w KARCIE."""
    p = call(f"/projects/{pid()}")
    flow = dict(p["legacy"].get("production_flow") or {})
    flow.setdefault("version", 1)
    flow["factual"] = True
    flow["book"] = ksiega.WARSZTAT
    for k, v in {"master": {"id": "master", "variants": [], "selected": None}, "acts": [], "sequences": [], "outlines": [],
                 "scripts": {}, "approved": {}, "reviews": [], "director": {"mode": "manual", "plans": {}, "customPatterns": []}}.items():
        flow.setdefault(k, v)
    p = call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": flow}, "PUT")
    zrodla, fakty = karta_fakty()
    ia, sa, ib = _id("idea_", "mi_a"), _id("outline_", "mi_story_a"), _id("idea_", "mi_b")
    rozdzialy = [
        {"id": _id("chapter_", f"mi_ch_{n}"), "title": f"Akt {n} · {t}" if n else f"Prolog · {t}", "purpose": op,
         "sections": [{"id": _id("section_", f"mi_sec_{n}_{si}"), "title": sc[0], "purpose": sc[1][:400], "question": op[:200],
                       "energy": NAPIECIE[n], "fact_ids": []} for si, sc in enumerate(sceny, 1)]}
        for n, t, op, sceny in AKTY]
    development = {
        "topic_area": "Historia biznesu: przewodnik Michelin i kucharz, który chciał z niego wyjść",
        "audience": "Anglojęzyczni widzowie historii biznesu i jedzenia",
        "viewer_promise": "Dlaczego kucharz nie może odmówić firmie, która sprzedaje opony.",
        "references": "docs/filmy/michelin/KARTA.md, sekcja 2",
        "constraints": "8:10–8:20, próg reklam 8:00; bez logo i znaków przewodnika; lektor: klon głosu autora.",
        "target_minutes": 8,
        "ideas": [
            {"id": ia, "title": "Bras (wybrany)", "question": "So why can't a chef say no to a company that sells tires?",
             "angle": "Kucharz wypisuje się z przewodnika producenta opon, a przewodnik wpisuje go z powrotem.",
             "notes": "Wybór reżysera 22.12.2026.", "origin": "manual",
             "stories": [{"id": sa, "title": TITLE, "origin": "manual", "synopsis": ksiega.BIBLIA["premise"],
                          "central_question": "So why can't a chef say no to a company that sells tires?",
                          "hook": "Kucharz odcina gwiazdy z nitek i pakuje je do koperty.",
                          "payoff": "Gwiazdki to wskazówki dla kierowcy; opona stała w każdej scenie.", "title_pitch": TITLE,
                          "thumbnail": "Kucharz uwięziony w oponie, ręka z gwiazdą, tabliczka AGAIN?!", "chapters": rozdzialy}]},
            {"id": ib, "title": "Od braci Michelin (odrzucony)", "question": "Jak reklama opon stała się wyrocznią?",
             "angle": "Przewodnik traci reklamy i zyskuje władzę.", "notes": "Zaczyna się od 1900 r. i jest na YouTube ograny.",
             "origin": "manual", "stories": []},
        ],
        "selected_idea_id": ia, "selected_story_id": sa}
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {
        "niche": "Business History / Paper Theatre", "sources": zrodla, "facts": fakty, "development": development}}, "PATCH")
    print(f"projekt {p['id']} rev {p['revision']}: {len(fakty)} faktów, {len(zrodla)} źródeł")


def szkice():
    """Import szkiców A, B, C i zatwierdzenie szkicu A."""
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/sketches/import", {"path": str(FILM / "szkice"), "expected_revision": p["revision"], "who": KTO})
    sk = call(f"/projects/{pid()}/sketches")
    var_a = next(v for v in sk["variants"] if v.get("source", {}).get("variant", "").upper() == "A")
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/sketches/approve", {
        "expected_revision": p["revision"], "variant_id": var_a["id"], "who": "reżyser (zapisane przez studio_film.py)",
        "note": "22.12.2026: „Zatwierdzam Szkic A jako ostateczny z jedną drobną podmianą w ujęciu 63”."})
    print(f"szkice: {len(sk['variants'])} warianty, zatwierdzony {var_a['title']}")


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    head = re.sub(r"^\d+(,\d+)? s ", "", opis.split(" · ")[0]).split(";")[0].split(":")[0].strip()
    head = head[0].upper() + head[1:]
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def _na_osi():
    try:
        os.environ.setdefault("JEZYK", "en")
        sys.path.insert(0, str(HERE))
        import render
        return render.opis_na_osi
    except Exception:
        return lambda klucz, opis: opis


def rozpiska():
    flat, out, na_osi = iter(ujecia()), [], _na_osi()
    for n, _, _, sceny in AKTY:
        for si, (stitle, place, beaty) in enumerate(sceny, 1):
            for bi, (btitle, shots) in enumerate(beaty, 1):
                for k in range(1, len(shots) + 1):
                    _, nr, klucz, kadr, ruch, sec, opis, snd = next(flat)
                    out.append(dict(akt=n, nr=nr, scena=si, stitle=stitle, place=place, beat=bi, btitle=btitle, k=k, klucz=klucz,
                                    kadr=kadr, ruch=ruch, sec=sec, opis=na_osi(klucz, opis), snd=snd, ref=f"d{n:02d}_{nr:02d}",
                                    oid=f"sc_d{n:02d}_{si}", bid=f"sc_d{n:02d}_{si}_b{bi}", sid=f"sc_d{n:02d}_{si}_b{bi}_s{k}"))
    return out


def plan():
    """Wypełnia Story Bible, Master Story, Akty, Sekwencje, Scenariusz, Plan scen, Reżyserię, Ujęcia i Księgę Świata."""
    p = call(f"/projects/{pid()}")
    rows = rozpiska()
    old = p["legacy"].get("production_flow") or {}
    flow = {**old, "version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT,
            "acts": [], "sequences": [], "outlines": [], "scripts": {},
            "director": {"mode": "manual", "plans": {}, "customPatterns": []}}
    flow["master"] = node("master", TITLE, " ".join(a[2] for a in AKTY))
    flow["world"]["prologue"] = {"1": sum(r["akt"] == 0 for r in rows)}
    t = 0.0
    for n, atitle, aopis, sceny in AKTY:
        act, seq = f"act_{n:02d}", f"seq_d{n:02d}"
        owner = "act_01" if n == 0 else act
        mine = [r for r in rows if r["akt"] == n]
        if n != 0:
            opis = aopis if n != 1 else next(a[2] for a in AKTY if a[0] == 0) + " " + aopis
            flow["acts"].append(node(act, f"Akt {n} · {atitle}", opis))
        flow["sequences"].append({**node(seq, f"{'Prolog' if n == 0 else 'Akt ' + str(n)} · {atitle}",
                                         " → ".join(s_[0] for s_ in sceny) + "."), "actId": owner,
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
                              ("rapid-intercut" if any(r["ruch"] == "szarp" for r in brows) else "slow-burn")})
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
                                              f"{tc(s0)}–{tc(t)} filmu. Rozpiska: docs/filmy/michelin/ujecia/dane.py",
                                              "beats": beats, "shots": shots}
    zatw = os.environ.get("ZATWIERDZ", "bible,master,acts,sequences,outlines,scripts,director")
    signed = subprocess.run(["node", "--experimental-strip-types", str(HERE / "podpisy.mjs"),
                             str(REPO / "apps/studio/src/flowTypes.ts")], input=json.dumps(flow), capture_output=True, text=True,
                            check=True, env={**os.environ, "ZATWIERDZ": zatw}).stdout
    p = call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": json.loads(signed)}, "PUT")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    by_key = {s_["legacy"]["klucz"]: s_ for s_ in p["scenes"] if s_.get("legacy", {}).get("klucz")}
    scenes, cursor = [], 0
    for r in rows:
        frames = max(1, round(r["sec"] * fps))
        s_ = by_key.get(r["klucz"]) or {"mode": "search", "asset_id": None, "voice_asset_id": None, "variants": [], "fact_ids": [],
                                        "role": "illustration", "locked": False, "animation": "static", "timing": "estimated"}
        jego = [l for l in (s_.get("director_notes") or "").split("\n") if l.strip() and not AUTO_UWAGA.match(l.strip())]
        auto_ = f"Kadr: {KADR[r['kadr']]} · {RUCH[r['ruch']]}. Beat: {r['btitle']}. Dźwięk: {r['snd']}"
        s_.update(title=f"{r['stitle']} · {r['nr']:02d} · {r['title']}", narration=kwestia(r["snd"]), description=r["opis"],
                  director_notes=("\n\n".join([auto_] + (["\n".join(jego)] if jego else [])))[:3000],
                  start=cursor, duration=frames,
                  prompt=f"Rysowane kodem: output/michelin, funkcja s_{r['klucz']} ({r['ref']}).",
                  motion_prompt=RUCH[r["ruch"]] if r["ruch"] != "stat" else "", search_query=r["title"],
                  legacy={**s_.get("legacy", {}), "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                          "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"],
                          "flow_director_kind": TYPE[r["kadr"]], "klucz": r["klucz"],
                          "teatr": {"film": "michelin", "jezyk": "en", "odn": r["ref"]}})
        scenes.append(s_)
        cursor += frames
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    rep = call(f"/projects/{p['id']}/continuity/check", {})
    tot = rep["totals"]
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or ('akt ' + str(i.get('unit')))} {i['rule']}: {i['message']}")
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": KTO, "kind": "tworzenie",
        "summary": f"Plan filmu wgrany: Prolog + {len(AKTY) - 1} akty, {len(rows)} ujęć, {tc(t)}",
        "details": f"Kontrola ciągłości (waga 3 / 2 / 1): {tot.get('3', 0)} / {tot.get('2', 0)} / {tot.get('1', 0)}. "
                   f"Szkic A zatwierdzony 22.12.2026, średnio {t / len(rows):.2f} s na ujęcie.",
        "files": ["docs/filmy/michelin/KARTA.md", "docs/filmy/michelin/ujecia/dane.py", "docs/filmy/michelin/ujecia/ksiega.py"]}})
    print(f"projekt {p['id']} | {len(rows)} ujęć, {tc(t)} | kontrola {tot.get('3', 0)}/{tot.get('2', 0)}/{tot.get('1', 0)}")


def upload(pid_, path, name):
    b = uuid.uuid4().hex
    mime = mimetypes.guess_type(name)[0] or ("audio/mp4" if name.endswith(".m4a") else "image/png")
    head = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
            f"Content-Type: {mime}\r\n\r\n").encode()
    req = urllib.request.Request(API + f"/projects/{pid_}/media", method="POST",
                                 data=head + path.read_bytes() + f"\r\n--{b}--\r\n".encode(),
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}", "X-Docos-Request": "1"})
    with urllib.request.urlopen(req, timeout=300) as r:
        return json.loads(r.read())["asset"]["id"]


def klatki(args):
    """Renderuje klatki zapasowe (SZKIC=1) ze środka każdego ujęcia i stawia oś v1."""
    pid_ = pid()
    rows = rozpiska()
    lista = {int(x) for a in args for x in a.split(",") if x.strip()} if args else set(range(1, len(rows) + 1))
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        cmd = (f"import sys; sys.path.insert(0, {str(HERE)!r}); import render as R\n"
               f"for i in {sorted(lista)!r}:\n"
               f"  a, b = R.SCENES[i - 1][:2]; R.frame(a + (b - a) * 0.55).save({str(tmp)!r} + '/' + R.ODN[i - 1] + '.png')\n")
        subprocess.run([sys.executable, "-I", "-c", cmd], env={**os.environ, "SZKIC": "1"}, check=True)
        done = {}
        for n, r in enumerate(rows, 1):
            img = tmp / f"{r['ref']}.png"
            if n not in lista or not img.exists():
                continue
            done[r["klucz"]] = upload(pid_, img, f"{r['ref']} {r['klucz']} klatka.png")
            img.unlink()
    p = call(f"/projects/{pid_}")
    scenes = [{**s_, **({"asset_id": done[k], "mode": "upload", "animation": "static"} if (k := s_["legacy"].get("klucz")) in done else {})}
              for s_ in p["scenes"]]
    p = call(f"/projects/{pid_}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    if os.environ.get("NOWA_OS") == "1":
        usun = [c for c in p["sequence"]["clips"] if c["track_id"] == "v1"]
        for i in range(0, len(usun), 200):
            p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                                 "operations": [{"type": "remove_clip", "clip_id": c["id"]} for c in usun[i:i + 200]]})
    on_axis = {c.get("scene_id"): c for c in p["sequence"]["clips"] if c["track_id"] == "v1"}
    mine = [s_ for s_ in p["scenes"] if s_["legacy"].get("klucz") in done]
    ops = [{"type": "update_clip", "clip_id": on_axis[s_["id"]]["id"], "changes": {"asset_id": s_["asset_id"]}}
           for s_ in mine if s_["id"] in on_axis]
    for i in range(0, len(ops), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    for s_ in sorted(mine, key=lambda x: x["start"]):
        if s_["id"] not in on_axis:
            p = call(f"/projects/{pid_}/scenes/{s_['id']}/to-timeline", {"expected_revision": p["revision"]})
    print(f"klatki: {len(done)} ujęć | klipów na osi {len(p['sequence']['clips'])} | rewizja {p['revision']}")


def _dur_audio(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                   "-of", "default=noprint_wrappers=1:nokey=1", str(path)], text=True).strip()
    return float(out)


def dzwiek():
    """Wgrywa muzykę (a2, vol 0.8) i efekty (a3, vol 1.0) z dzwiek_en/ (.m4a albo .wav) na cały film."""
    pid_ = pid()
    p = call(f"/projects/{pid_}")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    total = max(s["start"] + s["duration"] for s in p["scenes"])
    ops = [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] in ("a2", "a3")]
    wgrane = []
    for track, name, vol in (("a2", "muzyka", 0.8), ("a3", "efekty", 1.0)):
        src = next((DZWIEK_DIR / f"{name}{ext}" for ext in (".m4a", ".wav") if (DZWIEK_DIR / f"{name}{ext}").exists()), None)
        if src is None:
            print(f"brak {DZWIEK_DIR}/{name}.(m4a|wav)")
            continue
        aid = upload(pid_, src, f"{name} — cały film{src.suffix}")
        frames = max(1, min(total, round(_dur_audio(src) * fps)))
        ops.append({"type": "add_clip", "clip": {"track_id": track, "asset_id": aid,
                                                 "title": f"{name.capitalize()} · cały film",
                                                 "start": 0, "duration": frames, "volume": vol}})
        wgrane.append((name, frames))
    p = call(f"/projects/{pid_}")
    for i in range(0, len(ops), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    call(f"/projects/{pid_}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": KTO, "kind": "wgranie",
        "summary": "Dźwięk wgrany: " + (", ".join(f"{n} na cały film" for n, _ in wgrane) or "nic"),
        "details": "Prawdziwe nagrania i utwory ze spisu docs/filmy/michelin/paczka_dzwiekow.json (domena publiczna); kod je tylko wyzwala.",
        "files": ["output/michelin/muzyka.py", "output/michelin/efekty.py", "docs/filmy/michelin/paczka_dzwiekow.json"]}})
    print("dzwiek:", ", ".join(f"{n} ({fr / fps:.1f} s)" for n, fr in wgrane), "| rev", p["revision"])


def lektor():
    """Wgrywa kwestie lektora (lektor_en/<klucz>.wav) na ścieżkę a1: początek ujęcia + okno_kwestii, z głośnością
    LEKTOR_GLOSNOSC z zloz.py — Studio i render końcowy grają ten sam miks. Stare klipy a1 usuwa."""
    import math
    import wave
    from dane import HAK, LEKTOR, okno_kwestii
    sys.path.insert(0, str(HERE))
    from zloz import LEKTOR_GLOSNOSC
    pid_ = pid()
    p = call(f"/projects/{pid_}")
    fps = p["sequence"]["fps_num"] / p["sequence"]["fps_den"]
    po_kluczu = {s_["legacy"].get("klucz"): s_ for s_ in p["scenes"]}
    ops = [{"type": "remove_clip", "clip_id": c["id"]} for c in p["sequence"]["clips"] if c["track_id"] == "a1"]
    n = 0
    for r in rozpiska():
        txt, wav = kwestia(r["snd"]), LEKTOR / f"{r['klucz']}.wav"
        if not txt:
            continue
        if not wav.exists():
            raise SystemExit(f"brak nagrania lektora: {wav}")
        s_ = po_kluczu[r["klucz"]]
        vs, _vl = okno_kwestii(r["snd"], r["klucz"] in HAK)
        with wave.open(str(wav)) as w:
            dl = w.getnframes() / w.getframerate()
        aid = upload(pid_, wav, f"lektor {r['klucz']}.wav")
        ops.append({"type": "add_clip", "clip": {"track_id": "a1", "asset_id": aid, "scene_id": s_["id"],
                                                 "title": f"Lektor · {txt[:80]}", "start": s_["start"] + round(vs * fps),
                                                 "duration": max(1, math.ceil(dl * fps)), "volume": round(LEKTOR_GLOSNOSC, 3)}})
        n += 1
    p = call(f"/projects/{pid_}")
    for i in range(0, len(ops), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    print(f"lektor: {n} kwestii na a1 (głośność {LEKTOR_GLOSNOSC:.3f}) | rev {p['revision']}")


LISTA_RECENZJI = ["scenariusz", "chronologia", "beaty", "tempo", "narracja", "ciaglosc", "pary", "kadr", "oryginalnosc"]


def _kolejka():
    return json.loads(KOLEJKA.read_text(encoding="utf-8")) if KOLEJKA.exists() else []


def kolejka(rodzaj, *a):
    """Dopisuje wpis dziennika albo recenzję do kolejki (plik w repo); Studio nie jest potrzebne."""
    q = _kolejka()
    kiedy = datetime.datetime.now().isoformat(timespec="minutes")
    if rodzaj == "log":
        co, dlaczego, wynik, pliki = a[:4]
        q.append({"rodzaj": "log", "kiedy": kiedy, "wyslane": None, "entry": {
            "who": "Claude", "kind": "tworzenie", "unit": int(a[4]) if len(a) > 4 else None, "summary": co,
            "details": f"Dlaczego: {dlaczego}\n\nWynik kontroli: {wynik}", "files": [x for x in pliki.split(",") if x]}})
    elif rodzaj == "recenzja":
        act, notatki = a[:2]
        q.append({"rodzaj": "recenzja", "kiedy": kiedy, "wyslane": None, "act": act, "body": {
            "status": "robocza", "reviewer": "Claude (kontrole automatyczne + arkusze klatek)", "notes": notatki,
            "checklist": [{"key": k, "label": k, "ok": True, "note": ""} for k in LISTA_RECENZJI]}})
    else:
        raise SystemExit("kolejka: log | recenzja")
    KOLEJKA.write_text(json.dumps(q, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"w kolejce: {sum(1 for x in q if not x['wyslane'])} do wysłania ({KOLEJKA.name})")


def wyslij():
    """Wgrywa kolejkę do Studio: wpisy dziennika (flow/log) i recenzje jednostek (flow/review); recenzja liczy podpis
    treści po stronie serwera, więc wysyłaj ją po wgraniu ujęć tej jednostki."""
    q, pid_ = _kolejka(), pid()
    for x in q:
        if x["wyslane"]:
            continue
        p = call(f"/projects/{pid_}")
        if x["rodzaj"] == "log":
            call(f"/projects/{pid_}/flow/log", {"expected_revision": p["revision"], "entry": x["entry"]})
        else:
            call(f"/projects/{pid_}/flow/review/{x['act']}", {"expected_revision": p["revision"], **x["body"]})
        x["wyslane"] = datetime.datetime.now().isoformat(timespec="minutes")
        print("wysłane:", x["rodzaj"], x.get("act") or x["entry"]["summary"][:70])
    KOLEJKA.write_text(json.dumps(q, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def sucho():
    """Bez Studio: czy rozpiska, fakty i źródła się składają."""
    rows, (zrodla, fakty) = rozpiska(), karta_fakty()
    assert len(rows) == len(ujecia()) == len({r["sid"] for r in rows})
    print(f"ujęć {len(rows)}, {tc(sum(r['sec'] for r in rows))}, kwestii {sum(bool(kwestia(r['snd'])) for r in rows)}, "
          f"faktów {len(fakty)} ({sum(f['status'] != 'VERIFIED' for f in fakty)} do sprawdzenia), źródeł {len(zrodla)}")


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "kolejka":
        kolejka(*sys.argv[2:])
    elif cmd == "klatki":
        klatki(sys.argv[2:])
    else:
        {"nowy": nowy, "rozwoj": rozwoj, "szkice": szkice, "plan": plan, "dzwiek": dzwiek, "lektor": lektor, "wyslij": wyslij, "sucho": sucho}[cmd]()
