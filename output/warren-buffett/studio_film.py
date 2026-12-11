"""Studio: film o Warrenie Buffetcie (szkic B „Dom”) — projekt, źródła, fakty, warsztat i szkice, bez eksportu.

Wzór: output/szamil-diuna/studio_film.py (gałąź dune). Rozpiska, plan, klatki, lektor i dźwięk dojdą po wyborze szkicu.

  python3 -I studio_film.py nowy     — zakłada projekt w Studio (kanał jak „Imam / Diuna”), zapisuje studio.json
  python3 -I studio_film.py rozwoj   — źródła i fakty (karta filmu), warsztat (docs/filmy/warren-buffett/warsztat.json)
  python3 -I studio_film.py szkice   — import szkiców A/B/C z docs/filmy/warren-buffett/szkice/
  python3 -I studio_film.py plan     — Story Bible, księga, Master Story, akty, sekwencje, scenariusz, plan scen, reżyseria
                                       i ujęcia z rozpiski (dane.py); ujęcia dopasowane po legacy.klucz; kontrola ciągłości
                                       i wpis w dzienniku (ZATWIERDZ=master,acts,… odnawia podpisy zatwierdzonych etapów)
  python3 -I studio_film.py log "co" "dlaczego" "wynik"  — wpis w dzienniku pracy (POST /flow/log)
  python3 -I studio_film.py pc <kopia_projektu_PC.json>  — lektor, muzyka, efekty, uwagi i markery reżysera z PC (po plan
                                       i NOWA_OS=1 klatki)
Studio musi działać (port 8876). Identyfikator projektu pamięta studio.json obok skryptu.
"""
import json
import mimetypes
import os
import re
import subprocess
import sys
import tempfile
import uuid
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = Path("/Users/krystiangaleczka/Documents/YT")  # Studio żyje w głównym katalogu (worktree filmu ma dowiązania)
# Rozpiska z tego samego katalogu roboczego co skrypt; FILM_ID = nazwa filmu w Studio (podgląd na żywo: output/<FILM_ID>/na_zywo.py).
# Na Macu ta wersja (szkic B z gałęzi w chmurze) jest podpięta jako „warren-buffett-b”, bo „warren-buffett” to wersja lokalna.
FILM_ID = os.environ.get("FILM_ID", "warren-buffett")
FILM = HERE.parents[1] / "docs/filmy/warren-buffett"
API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
HEAD = {"Content-Type": "application/json", "X-Docos-Request": "1"}
STATE = HERE / "studio.json"
TITLE = os.environ.get("TYTUL", "Warren Buffett — The Richest Man on Earth Lived in a $31,500 House (robocze)")
KANAL = "channel_f066137b388e4ed8"
sys.path.insert(0, str(FILM / "ujecia"))
import ksiega  # noqa: E402
from dane import AKTY, kwestia, ujecia  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {0: 7, 1: 7, 2: 6, 3: 6, 4: 7}  # krzywa filmu: napięcie aktu 0–10  # ten sam kanał co „Imam / Diuna” (prj_738d7663d85e4b2d)

ZRODLA = [  # karta filmu, sekcja 2 (źródła sprawdzone 7.12.2026)
    ("src_brk89", "Chairman's letter 1989", "Berkshire Hathaway", "https://www.berkshirehathaway.com/letters/1989.html"),
    ("src_brk14", "Chairman's letter 2014 (Berkshire — Past, Present and Future)", "Berkshire Hathaway",
     "https://www.berkshirehathaway.com/letters/2014ltr.pdf"),
    ("src_brk10", "Chairman's letter 2010", "Berkshire Hathaway", "https://www.berkshirehathaway.com/letters/2010ltr.pdf"),
    ("src_brk95", "Chairman's letter 1995", "Berkshire Hathaway", "https://www.berkshirehathaway.com/letters/1995.html"),
    ("src_brk83", "Chairman's letter 1983", "Berkshire Hathaway", "https://www.berkshirehathaway.com/letters/1983.html"),
    ("src_brk23", "Chairman's letter 2023", "Berkshire Hathaway", "https://www.berkshirehathaway.com/letters/2023ltr.pdf"),
    ("src_brk26", "Statement of 1 December 2026 with Greg Abel's tribute", "Berkshire Hathaway",
     "https://www.berkshirehathaway.com/dec0126.pdf"),
    ("src_cnbc10", "Buying Berkshire Hathaway was a $200 billion blunder", "CNBC, 18.10.2010",
     "https://www.cnbc.com/2010/10/18/warren-buffett-buying-berkshire-hathaway-was-200-billion-blunder.html"),
    ("src_gp", "Warren Buffett's pledge letter", "The Giving Pledge", "https://givingpledge.org/pledge/warren-buffett"),
    ("src_ap", "For Warren Buffett, 55th and Farnam Street was home sweet home", "AP, 2.12.2026",
     "https://www.wsbtv.com/news/national/warren-buffett-55th/J4ZG5EN2I4ZLRIVYVBVV5EMVDU/"),
    ("src_pbs_tax", "Warren Buffett's first tax return, filed at age 14", "PBS NewsHour",
     "https://www.pbs.org/newshour/economy/warren-buffetts-first-tax-return-filed-age-14"),
    ("src_cnbc_pinball", "Warren Buffett bought a $25 pinball machine in 1946 and made money", "CNBC, 19.06.2018",
     "https://www.cnbc.com/2018/06/19/warren-buffett-bought-a-25-pinball-machine-in-1946-and-made-money.html"),
    ("src_fortune_hbs", "Warren Buffett's Harvard Business School rejection", "Fortune, 4.12.2026",
     "https://fortune.com/2026/12/04/warren-buffett-harvard-business-school-rejection/"),
    ("src_gs08", "2008: Buffett investment", "Goldman Sachs", "https://www.goldmansachs.com/our-firm/history/moments/2008-buffett-investment"),
    ("src_money", "Here's what Warren Buffett eats for breakfast every day", "Money",
     "https://money.com/heres-what-warren-buffett-eats-for-breakfast-every-day"),
    ("src_npr08", "Buffett rises to top of richest roster", "NPR, 6.03.2008",
     "https://www.npr.org/2008/03/06/87938042/buffett-rises-to-top-of-richest-roster"),
    ("src_time", "Warren Buffett", "Time", "https://time.com/3935235/warren-buffett"),
    ("src_bi15", "Lessons from How to Win Friends and Influence People", "Business Insider, 2015",
     "https://www.businessinsider.nl/lessons-from-how-to-win-friends-and-influence-people-2015-4"),
    ("src_pbs_inv", "Some of Warren Buffett's best and worst investments", "PBS NewsHour",
     "https://www.pbs.org/newshour/economy/some-of-warren-buffetts-best-and-worst-investments-in-his-60-years-at-berkshire-hathaway"),
    ("src_fortune14", "Post-Bezos, Buffett looking to exit Washington Post's former owner", "Fortune, 12.02.2014",
     "https://fortune.com/2014/02/12/post-bezos-buffett-looking-to-exit-washington-posts-former-owner/"),
    ("src_blumkin", "Rose Blumkin", "Wikipedia", "https://en.wikipedia.org/wiki/Rose_Blumkin"),
    ("src_ko26", "Warren Buffett, 1930–2026", "The Coca-Cola Company",
     "https://www.coca-colacompany.com/media-center/Warren-Buffett-1930-2026"),
    ("src_fortune15", "Warren Buffett's diet", "Fortune, 25.02.2015", "https://fortune.com/2015/02/25/warren-buffett-diet-coke/"),
    ("src_fool22", "This is Warren Buffett's greatest acquisition ever", "Motley Fool, 2022",
     "https://www.fool.com/investing/2022/03/11/this-is-warren-buffetts-greatest-acquisition-ever"),
    ("src_superinv", "The Superinvestors of Graham-and-Doddsville (speech, 1984)", "Warren Buffett", ""),
    ("src_snowball", "The Snowball (readers guide)", "Penguin Random House",
     "https://www.penguinrandomhouse.com/books/162310/the-snowball-by-alice-schroeder/9780553384611/readers-guide/"),
    ("src_nbc24", "Berkshire Hathaway hits $1 trillion market value", "NBC News, 28.08.2024",
     "https://www.nbcnews.com/business/business-news/buffetts-berkshire-hathaway-hits-1-trillion-market-value-first-us-comp-rcna168601"),
]

FAKTY = [  # (twierdzenie tak, jak mówi je lektor, źródło, status, uwaga) — karta filmu, sekcja 2
    ("At six, in 1936, he bought Cokes six for 25 cents at the family grocery and sold them one bottle at a time.", "src_brk89", "VERIFIED", ""),
    ("At eleven he bought three shares, sold too soon at a small profit, and the stock rose: a lesson in patience.", "src_brk26", "VERIFIED",
     "Abel: 'bought three shares of Cities Service and sold them too soon'."),
    ("His father was elected to Congress; the family moved to Washington, where Warren delivered newspapers.", "src_pbs_tax", "VERIFIED", ""),
    ("At fourteen he filed his first tax return and deducted his bicycle.", "src_pbs_tax", "VERIFIED", "$35 for the bicycle."),
    ("With a friend he put a $25 pinball machine in a barbershop.", "src_cnbc_pinball", "VERIFIED", "The friend was Don Danly."),
    ("At nineteen Harvard Business School rejected him after a ten-minute interview in Chicago.", "src_fortune_hbs", "VERIFIED", ""),
    ("He learned that Benjamin Graham, author of his favorite book, taught at Columbia, and got in.", "src_fortune_hbs", "VERIFIED",
     "BRK-95: 'I wanted to study under Ben Graham'."),
    ("Graham's idea: buy a dollar for forty cents and keep a margin of safety.", "src_superinv", "VERIFIED",
     "Buffett 1984: 'buying dollar bills for 40 cents'; Graham, The Intelligent Investor, ch. 20 'Margin of Safety'."),
    ("On a Saturday in 1951 he went to GEICO in Washington; a janitor let him in and an executive talked to him for hours.",
     "src_brk95", "VERIFIED", ""),
    ("Fear of public speaking: he paid $100 for a speaking course; the only diploma on his office wall.", "src_bi15", "VERIFIED", ""),
    ("In 1958 he bought his house in Omaha for $31,500 and never moved out.", "src_ap", "VERIFIED", "BRK-10: 'For the $31,500 I paid for our house'."),
    ("He called the house his third best investment; the two best were wedding rings.", "src_brk10", "VERIFIED", ""),
    ("From December 1962 he bought shares of a sinking textile mill, Berkshire Hathaway.", "src_brk14", "VERIFIED", ""),
    ("Cheap stocks were cigar butts: one free last puff.", "src_brk14", "VERIFIED", ""),
    ("In 1964 Stanton agreed to $11.50 a share, then the written offer came at $11 3/8.", "src_brk14", "VERIFIED", "'Stanton's chiseling'."),
    ("Angry, he bought control and fired the chairman; he later called it a $200 billion mistake.", "src_cnbc10", "VERIFIED", ""),
    ("In 1967 he used the mill's cash to buy an Omaha insurer; insurance float could be invested.", "src_brk14", "VERIFIED", ""),
    ("Charlie Munger pushed him to buy wonderful businesses at fair prices.", "src_brk14", "VERIFIED", ""),
    ("In 1972 he paid $25 million for See's Candies.", "src_pbs_inv", "VERIFIED", ""),
    ("In 1973 he bought a large stake in The Washington Post.", "src_fortune14", "VERIFIED", ""),
    ("In 1983 he bought most of Rose Blumkin's furniture store on a handshake; he would rather wrestle grizzlies than compete with her.",
     "src_blumkin", "VERIFIED", "BRK-83 for the grizzly line."),
    ("In 1985 he closed the textile mills.", "src_brk14", "VERIFIED", ""),
    ("In 1988 he began buying Coca-Cola stock.", "src_ko26", "VERIFIED", ""),
    ("He said he was one quarter Coca-Cola.", "src_fortune15", "VERIFIED", ""),
    ("At 95 Mrs. B opened a rival store across the street; he bought that one too.", "src_blumkin", "VERIFIED", ""),
    ("In 1996 Berkshire bought all of GEICO.", "src_fool22", "VERIFIED", "BRK-95."),
    ("Fall 2008: banks collapsing; he invested $5 billion in Goldman Sachs and $3 billion in General Electric.", "src_gs08", "VERIFIED", ""),
    ("Every morning the market picked his breakfast: $2.61 on a bad day, $3.17 on a good one.", "src_money", "VERIFIED",
     "From HBO 'Becoming Warren Buffett' (2017)."),
    ("In 2008 Forbes named him the richest man in the world.", "src_npr08", "VERIFIED", ""),
    ("He pledged more than 99% of his wealth to philanthropy; more than 1% would not make his family happier.", "src_gp", "VERIFIED", ""),
    ("Charlie Munger died in 2023, 33 days before his 100th birthday; Buffett called him the architect of Berkshire.", "src_brk23", "VERIFIED", ""),
    ("On 1 January 2026 Greg Abel became CEO.", "src_brk26", "VERIFIED", ""),
    ("Warren Buffett died on 1 December 2026, aged 96.", "src_brk26", "VERIFIED", ""),
    ("Life is like a snowball: wet snow and a really long hill.", "src_snowball", "VERIFIED", ""),
    ("The mill became a company worth a trillion dollars.", "src_nbc24", "VERIFIED", ""),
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


def nowy():
    if STATE.exists():
        raise SystemExit(f"projekt już jest: {pid()}")
    p = call("/projects", {"title": TITLE, "language": "en", "channel_id": KANAL,
                           "film_format": "teatr papierowy · Warren Buffett, szkic B „Dom” · ok. 7:30"})
    STATE.write_text(json.dumps({"pid": p["id"]}, indent=1) + "\n")
    print("nowy projekt:", p["id"])


def rozwoj():
    p = call(f"/projects/{pid()}")
    flow = dict(p["legacy"].get("production_flow") or {})
    flow.setdefault("version", 1)
    flow["factual"] = True
    flow["book"] = json.loads((FILM / "warsztat.json").read_text())
    for k, v in {"master": {"id": "master", "variants": [], "selected": None}, "acts": [], "sequences": [], "outlines": [],
                 "scripts": {}, "approved": {}, "reviews": [], "director": {"mode": "manual", "plans": {}, "customPatterns": []}}.items():
        flow.setdefault(k, v)
    p = call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": flow}, "PUT")
    zrodla = [{"provider": "web", "id": i, "title": t, "author": a, "url": u, "accessed_at": "2026-12-07"} for i, t, a, u in ZRODLA]
    tytuly = {i: t for i, t, _, _ in ZRODLA}
    adresy = {i: u for i, _, _, u in ZRODLA}
    fakty = [{"id": f"fact_{n:02d}", "claim": c, "source": tytuly[s], "source_id": s, "url": adresy[s], "status": st, "note": nt,
              "checked_at": "2026-12-07"} for n, (c, s, st, nt) in enumerate(FAKTY, 1)]
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"sources": zrodla, "facts": fakty}}, "PATCH")
    print(f"projekt {p['id']} rev {p['revision']}: {len(fakty)} faktów, {len(zrodla)} źródeł, warsztat")


def szkice():
    p = call(f"/projects/{pid()}")
    r = call(f"/projects/{p['id']}/sketches/import", {"path": str(FILM / "szkice"), "expected_revision": p["revision"],
                                                     "who": "Claude"})
    print("szkice zaimportowane:", json.dumps(r, ensure_ascii=False)[:300])


def tc(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


def node(nid, title, description):
    return {"id": nid, "variants": [{"id": nid + "_v1", "title": title, "description": description}], "selected": nid + "_v1"}


def tytul(opis):
    head = re.sub(r"^\d+(,\d+)? s ", "", opis.split(" · ")[0]).split(";")[0].split(":")[0].strip()
    head = head[0].upper() + head[1:]
    return head if len(head) <= 70 else head[:67].rsplit(" ", 1)[0] + "…"


def _na_osi():
    """render.opis_na_osi: sekundy wydarzeń z rozpiski (czas akcji) przeliczone na oś ujęcia w Studio, tak jak reżyser stawia
    markery (3.12); bez silnika rysunku opis zostaje bez zmian."""
    try:
        os.environ.setdefault("JEZYK", "en")
        sys.path.insert(0, str(HERE))
        import render
        return render.opis_na_osi
    except Exception as e:  # noqa: BLE001
        print(f"opisy bez przeliczenia sekund na oś Studio: {e}", flush=True)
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
    """Wzór: output/szamil-diuna/studio_film.py plan; ujęcia z legacy.teatr (podgląd na żywo)."""
    p = call(f"/projects/{pid()}")
    rows = rozpiska()
    old = p["legacy"].get("production_flow") or {}
    flow = {**old, "version": 1, "factual": True, "bible": ksiega.BIBLIA, "world": dict(ksiega.SWIAT), "book": ksiega.WARSZTAT,
            "acts": [], "sequences": [], "outlines": [], "scripts": {},
            "director": {"mode": "manual", "plans": {}, "customPatterns": []}}
    flow["master"] = node("master", "The Richest Man on Earth Lived in a $31,500 House", " ".join(a[2] for a in AKTY))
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
                                              f"{tc(s0)}–{tc(t)} filmu. Rozpiska: docs/filmy/warren-buffett/ujecia/dane.py",
                                              "beats": beats, "shots": shots}
    signed = subprocess.run(["node", "--experimental-strip-types", str(HERE / "podpisy.mjs"),
                             str(REPO / "apps/studio/src/flowTypes.ts")], input=json.dumps(flow), capture_output=True, text=True,
                            check=True, env={**os.environ, "ZATWIERDZ": os.environ.get("ZATWIERDZ", "")}).stdout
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
                  prompt=f"Rysowane kodem: output/warren-buffett, funkcja s_{r['klucz']} ({r['ref']}).",
                  motion_prompt=RUCH[r["ruch"]] if r["ruch"] != "stat" else "", search_query=r["title"],
                  legacy={**s_.get("legacy", {}), "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                          "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"],
                          "flow_director_kind": TYPE[r["kadr"]], "klucz": r["klucz"],
                          # podgląd na żywo: Studio rysuje ujęcie z kodu (output/warren-buffett/na_zywo.py), bez klipów mp4;
                          # ujęcie jeszcze nienarysowane pokazuje kartę „do narysowania”
                          "teatr": {"film": FILM_ID, "jezyk": "en", "odn": r["ref"]}})
        scenes.append(s_)
        cursor += frames
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    rep = call(f"/projects/{p['id']}/continuity/check", {})
    tot = rep["totals"]
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or ('akt ' + str(i.get('unit')))} {i['rule']}: {i['message']}")
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Claude (studio_film.py)", "kind": "tworzenie",
        "summary": f"Plan filmu wgrany z rozpiski: {len(AKTY)} jednostek (prolog + {len(AKTY) - 1} akty), {len(rows)} ujęć, {tc(t)}",
        "details": f"Kontrola ciągłości (waga 3 / 2 / 1): {tot.get('3', 0)} / {tot.get('2', 0)} / {tot.get('1', 0)}. Źródło: szkic B "
                   "„Dom” (wybór 7.12.2026, karta filmu).",
        "files": ["docs/filmy/warren-buffett/ujecia/dane.py", "docs/filmy/warren-buffett/ujecia/ksiega.py"]}})
    print(f"projekt {p['id']} | {len(rows)} ujęć, {tc(t)} | kontrola {tot.get('3', 0)}/{tot.get('2', 0)}/{tot.get('1', 0)}")


def upload(pid_, path, name):
    b = uuid.uuid4().hex
    head = (f"--{b}\r\nContent-Disposition: form-data; name=\"file\"; filename=\"{name}\"\r\n"
            f"Content-Type: {mimetypes.guess_type(name)[0] or 'image/png'}\r\n\r\n").encode()
    req = urllib.request.Request(API + f"/projects/{pid_}/media", method="POST", data=head + path.read_bytes() + f"\r\n--{b}--\r\n".encode(),
                                 headers={"Content-Type": f"multipart/form-data; boundary={b}", "X-Docos-Request": "1"})
    with urllib.request.urlopen(req) as r:
        return json.load(r)["asset"]["id"]


def klatki(args):
    """Na oś montażu po jednej klatce ze środka ujęcia (szkic 640 × 360) — wzór: output/szamil-diuna/studio_film.klatki.
    Obraz ujęć rysuje podgląd na żywo; klatki są zapasem, gdy podgląd jest wyłączony (Montaż ma co odtwarzać)."""
    pid_ = pid()
    only = sorted({int(x) for a in args if a.startswith("tylko=") for x in a[6:].split(",")})
    rows = rozpiska()
    tmp = Path(tempfile.mkdtemp(prefix="warren-buffett-klatki-"))
    lista = [n for n in range(1, len(rows) + 1) if not only or n in only]
    kod = ("import sys; sys.argv=['x']; sys.path.insert(0, %r); import render as R\n"
           "for n in %r:\n    a, b = R.SCENES[n - 1][:2]\n    R.frame(a + (b - a) * 0.6).save(%r %% R.ODN[n - 1])\n") % (
        str(HERE), lista, str(tmp / "%s.png"))
    subprocess.run([sys.executable, "-c", kod], env={**os.environ, "SZKIC": "1"}, check=True)
    p = call(f"/projects/{pid_}")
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
    if os.environ.get("NOWA_OS") == "1":  # długości ujęć się zmieniły: stare klipy v1 schodzą, klatki kładą się od nowa w miejscach ujęć
        usun = [c for c in p["sequence"]["clips"] if c["track_id"] == "v1"]
        for i in range(0, len(usun), 200):
            p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                                  "operations": [{"type": "remove_clip", "clip_id": c["id"]} for c in usun[i:i + 200]]})
    on_axis = {c.get("scene_id"): c for c in p["sequence"]["clips"] if c["track_id"] == "v1"}
    mine = [s_ for s_ in p["scenes"] if s_["legacy"].get("klucz") in done]
    ops = [{"type": "update_clip", "clip_id": on_axis[s_["id"]]["id"], "changes": {"asset_id": s_["asset_id"]}} for s_ in mine
           if s_["id"] in on_axis]
    for i in range(0, len(ops), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"], "operations": ops[i:i + 200]})
    for s_ in sorted(mine, key=lambda x: x["start"]):
        if s_["id"] not in on_axis:
            p = call(f"/projects/{pid_}/scenes/{s_['id']}/to-timeline", {"expected_revision": p["revision"]})
    print(f"klatki: {len(done)} ujęć | klipów na osi {len(p['sequence']['clips'])} | rewizja {p['revision']}")


def z_pc(kopia):
    """Praca z PC (3.12.2026: lektor, dźwięk, markery i uwagi reżysera w projekcie prj_eb6b4307ef6443cd) w projekcie na
    Macu z podglądem na żywo. Najpierw `plan` i `NOWA_OS=1 klatki` (nowe długości ujęć z nagrań lektora), potem to:
    - ścieżki Lektor (a1), Muzyka (a2) i Efekty (a3) od nowa: kwestie z lektor_en/ w swoich oknach (+2 dB jak zloz.py),
      muzyka i efekty z dzwiek_en/ na cały film;
    - uwagi reżysera (jego linie w director_notes) i markery (frame_annotations) z kopii projektu PC; ujęcia łączy klucz
      (id ujęcia na PC: „scene_” + sha1 z „warren-buffett/dNN_NN”), markery zachowują id, więc ponowne uruchomienie ich nie dubluje.
    Klatka markera liczy się od początku ujęcia; jeśli ujęcie jest teraz krótsze, marker staje na ostatniej klatce."""
    import hashlib
    import math
    import wave
    from dane import HAK, LEKTOR, okno_kwestii
    fps, glosnosc = 30, round(10 ** (2 / 20), 3)
    q = json.loads(Path(kopia).read_text(encoding="utf-8"))
    pid_ = pid()
    rows = rozpiska()
    p = call(f"/projects/{pid_}")
    po_kluczu = {s_["legacy"].get("klucz"): s_ for s_ in p["scenes"]}
    stare = [c for c in p["sequence"]["clips"] if c["track_id"] in ("a1", "a2", "a3")]
    for i in range(0, len(stare), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                              "operations": [{"type": "remove_clip", "clip_id": c["id"]} for c in stare[i:i + 200]]})
    dl = lambda w: wave.open(str(w)).getnframes() / wave.open(str(w)).getframerate()  # noqa: E731
    clips, glos = [], {}
    for r in rows:
        txt, wav = kwestia(r["snd"]), LEKTOR / f"{r['klucz']}.wav"
        vs, vl = okno_kwestii(r["snd"], r["klucz"] in HAK)
        if not txt or not vl or not wav.exists():
            continue
        s_ = po_kluczu[r["klucz"]]
        glos[s_["id"]] = upload(pid_, wav, f"lektor {r['klucz']}.wav")
        clips.append({"track_id": "a1", "asset_id": glos[s_["id"]], "scene_id": s_["id"], "title": f"Lektor · {txt[:80]}",
                      "start": s_["start"] + round(vs * fps), "duration": max(1, math.ceil(dl(wav) * fps)), "volume": glosnosc})
    koniec = max(s_["start"] + s_["duration"] for s_ in p["scenes"])
    for track, name, vol in (("a2", "muzyka", 0.8), ("a3", "efekty", 1.0)):
        wav = HERE / "dzwiek_en" / f"{name}.wav"
        clips.append({"track_id": track, "asset_id": upload(pid_, wav, f"{name} — cały film.wav"), "title": f"{name.capitalize()} · cały film",
                      "start": 0, "duration": min(koniec, math.floor(dl(wav) * fps)), "volume": vol})
    p = call(f"/projects/{pid_}")
    for i in range(0, len(clips), 200):
        p = call(f"/projects/{pid_}/edits", {"expected_revision": p["revision"],
                                              "operations": [{"type": "add_clip", "clip": c} for c in clips[i:i + 200]]})
    # uwagi i markery reżysera z PC
    z_pc_id = {"scene_" + hashlib.sha1(f"warren-buffett/{r['ref']}".encode()).hexdigest()[:16]: r["klucz"] for r in rows}
    uwagi = {}
    for s_ in q["scenes"]:
        jego = [l for l in (s_.get("director_notes") or "").split("\n") if l.strip() and not AUTO_UWAGA.match(l.strip())]
        if jego and s_["id"] in z_pc_id:
            uwagi[z_pc_id[s_["id"]]] = jego
    p = call(f"/projects/{pid_}")
    scenes = []
    for s_ in p["scenes"]:
        k = s_["legacy"].get("klucz")
        dn = s_.get("director_notes") or ""
        nowe = [l for l in uwagi.get(k, []) if l.strip() not in dn]
        s_ = {**s_, "voice_asset_id": glos.get(s_["id"], s_.get("voice_asset_id")),
              "director_notes": (dn + ("\n\nReżyser (PC, 3.12): " + "\n".join(nowe) if nowe else ""))[:3000]}
        scenes.append(s_)
    p = call(f"/projects/{pid_}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    po_id = {s_["legacy"].get("klucz"): s_ for s_ in p["scenes"]}
    markery = 0
    for a_ in q.get("frame_annotations", []):
        s_ = po_id.get(z_pc_id.get(a_["scene_id"]))
        if s_ is None:
            print("marker bez ujęcia:", a_["id"], a_["scene_id"])
            continue
        p = call(f"/projects/{pid_}")
        call(f"/projects/{pid_}/frame-annotations", {"expected_revision": p["revision"], "id": a_["id"], "scene_id": s_["id"],
                                                     "frame": min(a_["frame"], s_["duration"] - 1), "fps_num": a_.get("fps_num", fps),
                                                     "fps_den": a_.get("fps_den", 1), "text": a_.get("text", ""),
                                                     "strokes": a_.get("strokes", [])})
        markery += 1
    p = call(f"/projects/{pid_}")
    print(f"z PC: {len(glos)} kwestii lektora, muzyka i efekty ({koniec / fps:.1f} s), uwagi w {len(uwagi)} ujęciach, "
          f"{markery} markerów | rewizja {p['revision']}")


def log(co, dlaczego, wynik):
    p = call(f"/projects/{pid()}")
    r = call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Claude", "kind": "szkic", "summary": co, "details": f"Dlaczego: {dlaczego}\n\nWynik kontroli: {wynik}",
        "files": ["docs/filmy/warren-buffett/KARTA.md", "docs/filmy/warren-buffett/szkice/SZKICE.md",
                  "docs/filmy/warren-buffett/szkice/buduj_szkice.py"]}})
    print("dziennik:", json.dumps(r, ensure_ascii=False)[:200])


if __name__ == "__main__":
    if sys.argv[1] == "log":
        log(*sys.argv[2:5])
    elif sys.argv[1] == "klatki":
        klatki(sys.argv[2:])
    elif sys.argv[1] == "pc":
        z_pc(sys.argv[2])
    else:
        {"nowy": nowy, "rozwoj": rozwoj, "szkice": szkice, "plan": plan}[sys.argv[1]]()
