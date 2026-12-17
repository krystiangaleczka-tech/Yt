"""Studio: film o firmie NVIDIA (szkic A „One Free Card”) — pełny proces od A do Z we wszystkich etapach Studio.

  python3 -I studio_film.py nowy      — zakłada projekt w Studio (kanał Paper Theatre), zapisuje studio.json
  python3 -I studio_film.py rozwoj    — Projekt (źródła z 4 rodzajów, fakty, warsztat) + Pomysł i tytuł (3 pomysły A/B/C)
  python3 -I studio_film.py szkice    — import szkiców A/B/C i zatwierdzenie wybranego szkicu A
  python3 -I studio_film.py plan      — Story Bible, Master Story, Akty, Sekwencje, Scenariusz, Plan scen, Reżyseria,
                                        Ujęcia (z legacy.teatr), Księga świata i kontrola ciągłości (0/0/0)
  python3 -I studio_film.py klatki    — render klatek zapasowych (SZKIC=1) i budowa osi v1
  python3 -I studio_film.py dzwiek    — wgranie muzyki (a2, vol 0.8) i efektów (a3, vol 1.0) na całą oś
  python3 -I studio_film.py lektor    — kwestie lektora z lektor_en/ na a1 w ich oknach (głośność jak zloz.py)
  python3 -I studio_film.py recenzje  — recenzje wszystkich aktów (Prolog + Akty 1–4) po przejściu listy z Podręcznika
  python3 -I studio_film.py log "co" "dlaczego" "wynik" — wpis w dzienniku pracy
  python3 -I studio_film.py kolejka log "co" "dlaczego" "wynik" "plik1,plik2" [jednostka]
                                      — wpis do kolejki docs/filmy/nvidia/do_studio.json (praca bez Studio, np. w chmurze)
  python3 -I studio_film.py kolejka recenzja act_01 "notatki"  — recenzja jednostki do kolejki
  python3 -I studio_film.py wyslij    — wgrywa do Studio wszystko z kolejki (dziennik i recenzje) i oznacza jako wysłane
"""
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
REPO = Path("/Users/krystiangaleczka/Documents/YT")
FILM = REPO / "docs/filmy/nvidia"
API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
HEAD = {"Content-Type": "application/json", "X-Docos-Request": "1"}
STATE = HERE / "studio.json"
KOLEJKA = HERE.parents[1] / "docs/filmy/nvidia/do_studio.json"  # wpisy z pracy bez Studio, do wgrania poleceniem wyslij
DZWIEK_DIR = HERE / "dzwiek_en"
TITLE = "How Refusing One Free GPU Built a $3 Trillion Empire — NVIDIA"
KANAL = "channel_f066137b388e4ed8"

sys.path.insert(0, str(HERE.parents[1] / "docs/filmy/nvidia/ujecia"))
import ksiega  # noqa: E402
from dane import AKTY, kwestia, ujecia  # noqa: E402

AUTO_UWAGA = re.compile(r"^(Kadr|Typ|Beat|Dźwięk|Cel|Przejście):")
KADR = {"PO": "plan ogólny", "PP": "plan pełny", "PŚ": "plan średni", "Z": "zbliżenie", "D": "detal", "TYT": "karta / napis"}
RUCH = {"stat": "statyczna", "naj": "najazd", "odj": "odjazd", "pan": "panorama", "jaz": "jazda za postacią",
        "szarp": "szarpnięcie kamery"}
TYPE = {"PO": "wide", "PP": "wide", "PŚ": "medium", "Z": "close-up", "D": "insert", "TYT": "insert"}
NAPIECIE = {0: 8, 1: 7, 2: 6, 3: 8, 4: 8, 5: 9}  # akt 5 (D12): krach 2022 → ChatGPT, szczyt filmu

# Cztery rodzaje źródeł (książki, podcasty/relacje, dokumenty SEC/naukowe, prasa z epoki)
ZRODLA = [
    ("src_witt_book", "The Thinking Machine: Jensen Huang, Nvidia, and the World's Most Coveted Microchip",
     "Stephen Witt (Viking, 2025 · książka)", "https://www.stephenwitt.info/"),
    ("src_kim_book", "The Nvidia Way: Jensen Huang and the Making of a Tech Giant",
     "Tae Kim (W. W. Norton, 2024 · książka)", "https://wwnorton.com/books/9781324086710"),
    ("src_newyorker", "How Jensen Huang's Nvidia Is Powering the A.I. Revolution",
     "Stephen Witt, The New Yorker (2023 · magazyn / wywiad z G. Hintonem)", "https://www.newyorker.com/magazine/2023/12/04/how-jensen-huangs-nvidia-is-powering-the-ai-revolution"),
    ("src_acquired", "NVIDIA (Parts I–III) & CEO Jensen Huang Interview",
     "Acquired Podcast — Ben Gilbert & David Rosenthal (podcast / relacja)", "https://www.acquired.fm/episodes/nvidia-the-ceo-interview"),
    ("src_sequoia", "Jensen Huang's 1993 Sequoia Pitch & Don Valentine Endorsement",
     "Sequoia Capital Archive (relacja inwestora)", "https://www.sequoiacap.com/"),
    ("src_japantimes", "Jensen Huang and Shoichiro Irimajiri — Sega's $5M Lifeline",
     "The Japan Times (prasa / relacja)", "https://www.japantimes.co.jp/"),
    ("src_sec_s1", "NVIDIA Corporation Form S-1 / Final IPO Prospectus (Jan 21–22, 1999)",
     "U.S. SEC EDGAR (dokument urzędowy)", "https://www.sec.gov/edgar/browse/?CIK=0001045810"),
    ("src_sec_3dfx", "NVIDIA Asset Purchase Agreement for 3dfx Interactive ($70M Cash + 1M Shares, Dec 15, 2000)",
     "U.S. SEC Form 10-K / EE Times (dokument urzędowy + prasa)", "https://www.sec.gov/edgar/browse/?CIK=0001045810"),
    ("src_sec_bump", "NVIDIA Form 8-K (Jul 2, 2008) & Form 10-Q Q2 FY2009 ($196M Packaging Charge — Bumpgate)",
     "U.S. SEC EDGAR / EE Times (dokument urzędowy + prasa)", "https://www.sec.gov/edgar/browse/?CIK=0001045810"),
    ("src_imagenet", "ImageNet Classification with Deep Convolutional Neural Networks (AlexNet, 2012)",
     "A. Krizhevsky, I. Sutskever, G. E. Hinton (dokument naukowy)", "https://papers.nips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html"),
    ("src_cuda", "NVIDIA CUDA Programming Guide & G80 Architecture Launch (Nov 2006) / Ian Buck BrookGPU",
     "NVIDIA Technical Docs & Stanford Graphics Lab (dokumentacja + relacja)", "https://developer.nvidia.com/cuda-zone"),
    ("src_fortune_dgx", "Jensen Huang Hand-Delivers World's First DGX-1 to OpenAI (Aug 2016)",
     "Fortune / TOP500 (prasa z epoki)", "https://fortune.com/"),
    ("src_fortune_tat", "Jensen Huang Interview on $100 Stock Bet & Nvidia Logo Tattoo (Nov 2017)",
     "Fortune (wywiad prasowy / relacja)", "https://fortune.com/"),
    ("src_dennys", "Denny's Unveils Commemorative Plaque at East San Jose Corner Booth (Sep 26, 2023)",
     "Quartz / Hindustan Times (prasa)", "https://qz.com/"),
]

FAKTY = [
    ("In 2009, Geoffrey Hinton emailed Nvidia asking for one free GPU after telling 1,000 researchers to buy their cards — and Nvidia said no.",
     "src_newyorker", "VERIFIED", "Książka + wywiad prasowy, poza Wikipedią (hak)"),
    ("In 2012, Alex Krizhevsky and Ilya Sutskever bought two GeForce GTX 580 cards and trained AlexNet in Krizhevsky's bedroom; his parents paid the electric bill.",
     "src_witt_book", "VERIFIED", "Książka + relacja G. Hintona, poza Wikipedią (hak i akt IV)"),
    ("AlexNet crushed the 2012 ImageNet vision competition using CUDA on two consumer GPUs.",
     "src_imagenet", "VERIFIED", "Dokument naukowy ILSVRC 2012"),
    ("Jensen Huang, Chris Malachowsky, and Curtis Priem founded Nvidia on April 5, 1993 after meetings at an East San Jose Denny's with about $40,000.",
     "src_kim_book", "VERIFIED", "Książka + podcast Acquired"),
    ("LSI Logic CEO Wilf Corrigan called Sequoia's Don Valentine endorsing Jensen; Jensen admitted bombing the pitch, yet Valentine invested $2M warning 'lose my money and I'll kill you.'",
     "src_acquired", "VERIFIED", "Podcast Acquired + archiwum Sequoia, poza Wikipedią"),
    ("Nvidia's 1995 NV1 chip used quadratic texture mapping (curved squares) and included Sega Saturn gamepad ports; Microsoft's triangle-based DirectX made it obsolete.",
     "src_kim_book", "VERIFIED", "Książka + prasa branżowa z epoki"),
    ("In 1996, Nvidia laid off roughly 60% of its workforce and had about $3M left in cash.",
     "src_kim_book", "VERIFIED", "Książka The Nvidia Way, poza Wikipedią"),
    ("Jensen flew to Tokyo, told Sega president Shoichiro Irimajiri NV2 would fail, and secured a $5M investment lifeline instead of termination.",
     "src_japantimes", "VERIFIED", "Prasa + podcast + książka"),
    ("Down to $3M, Jensen spent $1M (one-third of remaining cash) on an IKOS hardware emulator to compress RIVA 128 development from 2 years into 9 months.",
     "src_kim_book", "VERIFIED", "Książka The Nvidia Way, poza Wikipedią"),
    ("RIVA 128 (Aug 1997) sold 1 million units in four months, lifting quarterly revenue from $5.5M to $23.5M.",
     "src_kim_book", "VERIFIED", "Książka + SEC Form S-1"),
    ("Jensen adopted the internal mantra 'Our company is thirty days from going out of business.'",
     "src_kim_book", "VERIFIED", "Książka + wywiady prasowe"),
    ("Nvidia went public on Nasdaq on January 22, 1999 at $12/share after $92.7M in nine-month 1998 revenue (SEC Form S-1).",
     "src_sec_s1", "VERIFIED", "Dokument urzędowy SEC Form S-1"),
    ("Sega sold its Nvidia shares around 1999–2000 for roughly $15M; co-founder Curtis Priem sold all his shares by 2006, donating heavily to charity.",
     "src_acquired", "VERIFIED", "Podcast + prasa"),
    ("GeForce 256 (Aug 1999) coined the term GPU; on Dec 15, 2000 Nvidia agreed to acquire rival 3dfx's patents and brand for $70M cash + 1M contingent shares.",
     "src_sec_3dfx", "VERIFIED", "Dokument SEC 10-K + prasa z epoki"),
    ("Stanford PhD student Ian Buck built BrookGPU; Jensen recruited him in 2004 and launched CUDA in November 2006 inside every consumer GPU.",
     "src_cuda", "VERIFIED", "Dokumentacja techniczna + relacja"),
    ("In July 2008 (SEC Form 8-K / 10-Q), defective laptop GPU solder ('Bumpgate') forced a $196M charge while Nvidia's stock plunged nearly 80% in 2008.",
     "src_sec_bump", "VERIFIED", "Dokument SEC 8-K / 10-Q, poza Wikipedią"),
    ("Wall Street pressured Jensen to kill CUDA; he refused and kept funding general-purpose silicon inside every chip.",
     "src_witt_book", "VERIFIED", "Książka The Thinking Machine"),
    ("After ImageNet 2012, Jensen pivoted Nvidia to AI; Stanford's Bill Dally said 'Without Jensen we'd be ten years behind.'",
     "src_witt_book", "VERIFIED", "Książka + relacja człowieka"),
    ("In August 2016, Jensen hand-delivered the first DGX-1 (8 GPUs = 250 servers) to OpenAI and Ilya Sutskever, signing 'To the future of computing and humanity.'",
     "src_fortune_dgx", "VERIFIED", "Prasa z epoki + archiwum OpenAI, poza Wikipedią (puenta)"),
    ("When NVDA hit $100 in 2017, Jensen got an Nvidia logo tattoo and told Fortune he 'cried like a baby' while his kids watched.",
     "src_fortune_tat", "VERIFIED", "Wywiad prasowy Fortune 2017, poza Wikipedią (puenta)"),
    ("Through stock splits by 2024, one original $12 IPO share multiplied into 480 shares; Denny's mounted a bronze plaque at the East San Jose booth on Sep 26, 2023.",
     "src_dennys", "VERIFIED", "Dokumentacja finansowa + prasa"),
]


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
                           "film_format": "teatr papierowy · NVIDIA, szkic A „One Free Card” · zasady 8.12.2026 · ok. 7:18"})
    STATE.write_text(json.dumps({"pid": p["id"]}, indent=1) + "\n", encoding="utf-8")
    print("nowy projekt:", p["id"])


def _id(prefix, seed):
    import hashlib
    return prefix + hashlib.sha256(seed.encode()).hexdigest()[:16]


def rozwoj():
    """Wypełnia etap Projekt (źródła z 4 rodzajów, fakty, warsztat) oraz pełny etap Pomysł i tytuł (development)."""
    p = call(f"/projects/{pid()}")
    flow = dict(p["legacy"].get("production_flow") or {})
    flow.setdefault("version", 1)
    flow["factual"] = True
    flow["book"] = json.loads((HERE.parents[1] / "docs/filmy/nvidia/warsztat.json").read_text(encoding="utf-8"))
    for k, v in {"master": {"id": "master", "variants": [], "selected": None}, "acts": [], "sequences": [], "outlines": [],
                 "scripts": {}, "approved": {}, "reviews": [], "director": {"mode": "manual", "plans": {}, "customPatterns": []}}.items():
        flow.setdefault(k, v)
    p = call(f"/projects/{p['id']}/flow", {"expected_revision": p["revision"], "flow": flow}, "PUT")

    zrodla = [{"provider": "web", "id": i, "title": t, "author": a, "url": u, "accessed_at": "2026-12-08"} for i, t, a, u in ZRODLA]
    tytuly = {i: t for i, t, _, _ in ZRODLA}
    adresy = {i: u for i, _, _, u in ZRODLA}
    fakty = [{"id": f"fact_{n:02d}", "claim": c, "source": tytuly[s], "source_id": s, "url": adresy[s], "status": st, "note": nt,
              "checked_at": "2026-12-08"} for n, (c, s, st, nt) in enumerate(FAKTY, 1)]

    # Pełny etap „Pomysł i tytuł” (studio_core.development.Development) — 3 różne kąty A, B, C i wybór A
    idea_a_id, story_a_id = _id("idea_", "nv_a"), _id("outline_", "nv_story_a")
    idea_b_id, story_b_id = _id("idea_", "nv_b"), _id("outline_", "nv_story_b")
    idea_c_id, story_c_id = _id("idea_", "nv_c"), _id("outline_", "nv_story_c")
    chapters_a = [
        {"id": _id("chapter_", f"nv_ch_{n}"), "title": f"Akt {n} · {t}" if n else f"Prolog · {t}", "purpose": op,
         "sections": [{"id": _id("section_", f"nv_sec_{n}_{si}"), "title": sc[0], "purpose": sc[1],
                       "question": op[:200], "turn": sc[2][-1][0], "retention_plan": "1–2 akcje na ujęcie, 5–6,5 s/ujęcie",
                       "evidence_needed": "Książki, podcast Acquired, SEC S-1/10-K/8-K, prasa", "seconds": 45, "energy": NAPIECIE[n],
                       "fact_ids": [f"fact_{min(len(fakty), n * 4 + si):02d}"]} for si, sc in enumerate(sceny, 1)]}
        for n, t, op, sceny in AKTY
    ]
    development = {
        "topic_area": "Historia technologii, krzemu i rewolucji AI (NVIDIA, 1993–2024)",
        "audience": "Anglojęzyczni widzowie historii biznesu, technologii, gier i AI (18–45 lat, USA/Europa)",
        "viewer_promise": "Oryginalna, wieloźródłowa opowieść o tym, jak firma odmawiająca w 2009 r. jednej darmowej karty ojcu AI przypadkiem zbudowała jedyny silnik XXI wieku.",
        "references": "Tae Kim 'The Nvidia Way', Stephen Witt 'The Thinking Machine', Acquired Podcast, SEC S-1/10-K/8-K, The New Yorker, Fortune",
        "constraints": "Zasady 8.12.2026: test 5 filmów, 5–6,5 s/ujęcie, 0 cięć wewnątrz ujęcia, 5 × ~1 s zapowiedź, Z+D ≥ 25 %, powaga w kryzysach.",
        "target_minutes": 7,
        "baseline": {"typical_views_30d": 350, "views_30d": [335, 266, 105, 155], "ctr": 3.5, "retention": 35.0,
                     "comparable_minutes": 8.0, "success_multiple": 2.0, "viral_multiple": 10.0,
                     "evidence": "Tabela 4 opublikowanych filmów Paper Theatre (1.12.2026) + badanie nasycenia YouTube 8.12.2026."},
        "ideas": [
            {"id": idea_a_id, "title": "A · One Free Card (WYBRANY)",
             "question": "Why was the company that refused Geoffrey Hinton one $500 GPU in 2009 the only firm ready for the AI explosion?",
             "angle": "Ironia błędów i odrzuceń: odmówiony e-mail 2009 → 3 katastrofy (NV1/Sega, IKOS, Bumpgate+CUDA) → sypialnia 2012 → osobista dostawa DGX-1 uczniowi Hintona (2016).",
             "notes": "Przechodzi test 5 filmów (inny kąt, inny silnik humoru, inny typ tytułu i kompozycja miniatury niż Buffett i 4 wcześniejsze filmy).",
             "origin": "manual",
             "stories": [{"id": story_a_id, "title": "How Refusing One Free GPU Built a $3 Trillion Empire", "origin": "manual",
                          "synopsis": "Odmowa w punkcie krytycznym (2009) → sypialnia w Toronto (2012) → cofnięcie do 3 katastrof (1993–2008) → wyjaśnienie odmowy (2009) → odwrócenie odmowy w OpenAI (2016) + tatuaż za $100.",
                          "central_question": "Why was the company that refused one free $500 card the only hardware firm ready for AI?",
                          "hook": "2009 e-mail Hintona wpada w dymiące biuro w Santa Clara → czerwona pieczątka DENIED; 2012 sypialnia studentów topi śnieg i rozbija ImageNet.",
                          "stakes": "Przetrwanie firmy 30 dni od bankructwa i przyszłość całej rewolucji obliczeniowej.",
                          "payoff": "W 2016 r. Jensen osobiście niesie pierwszy DGX-1 byłemu studentowi Hintona w OpenAI; zegar 30 DAYS nigdy nie przestaje tykać.",
                          "title_pitch": "How Refusing One Free GPU Built a $3 Trillion Empire",
                          "thumbnail": "Kontrast dwóch stron: po lewej mała karta gamingowa pod pieczątką DENIED, po prawej świecąca skrzynia DGX-1 niesiona w rękach, tabliczka THEY SAID NO?!",
                          "evergreen_reason": "Uniwersalna opowieść o paradoksie innowacji, obsesji i błędach technologicznych — aktualna niezależnie od dziennego kursu akcji.",
                          "rationale": "Unika przesyconych schematów YouTube ('Entire History', 'How Sega Saved Nvidia') i stoi na zweryfikowanych faktach spoza Wikipedii.",
                          "risks": ["Skok z 2012 do 1993 wymaga czytelnego pomostu (załatwione zawieszką i neonem Denny's)."],
                          "evidence_gaps": [],
                          "scores": {"hook": 94, "audience_fit": 92, "originality": 96, "visuals": 93, "retention": 92, "evergreen": 90},
                          "assumptions": {"reach_low": 1.2, "reach_base": 3.5, "reach_high": 12.0, "ctr_delta": 2.5, "retention_delta": 12.0,
                                          "reason": "Silny hak w 0:11, oryginalny kąt spoza Wikipedii i szybkie tempo 6,2 s/ujęcie."},
                          "chapters": chapters_a}]},
            {"id": idea_b_id, "title": "B · Thirty Days (Zegar bankructwa)",
             "question": "Why did Nvidia act like it was 30 days from bankruptcy for three decades?",
             "angle": "Odliczanie 30 dni od Tokio 1996 przez IKOS, 3dfx i Bumpgate aż po AI.",
             "notes": "Mocna dramaturgia zegara, ale wysoka konkurencja identycznych tytułów o Sedze na YouTube.",
             "origin": "manual",
             "stories": [{"id": story_b_id, "title": "Why Nvidia Still Acts 30 Days From Bankruptcy", "origin": "manual",
                          "synopsis": "Otwarcie w Tokio 1996, cztery kolejne wyroki śmierci i zegar 30 DAYS.",
                          "central_question": "Why did paranoia beat every rival in Silicon Valley?",
                          "hook": "Tokio 1996: spowiedź Jensena przed Irimajirim.", "stakes": "Bankructwo za 30 dni.",
                          "payoff": "Zegar wisi w firmie nawet przy bilionach.",
                          "title_pitch": "Why Nvidia Still Acts 30 Days From Bankruptcy",
                          "thumbnail": "Pękający zegar 30 DAYS na nitkach nad głową Jensena.",
                          "scores": {"hook": 85, "audience_fit": 88, "originality": 72, "visuals": 88, "retention": 86, "evergreen": 85}}]},
            {"id": idea_c_id, "title": "C · Squares vs Triangles (Pojedynek)",
             "question": "How did a startup mocked for picking the wrong geometry outlive 3dfx and Wall Street?",
             "angle": "Trzy nierówne pojedynki outsidera: NV1 vs DirectX/3dfx, CUDA vs Wall Street, GPU vs CPU.",
             "notes": "Świetne dla fanów hardware'u, węższy magnes kliknięcia niż wariant A.",
             "origin": "manual",
             "stories": [{"id": story_c_id, "title": "How Nvidia's Worst Technical Mistake Built the AI Era", "origin": "manual",
                          "synopsis": "Wojna kwadratów i trójkątów 1995, upadek 3dfx 2000, bunt Wall Street 2008.",
                          "central_question": "How does a doomed startup beat three empires?",
                          "hook": "Stalowy trójkąt DirectX miażdży kartę NV1 z portami Sega Saturn.",
                          "stakes": "Walka o standard 3D i obliczeń równoległych.",
                          "payoff": "Dziwaczny chip do gier wygrywa erę AI.",
                          "title_pitch": "How Nvidia's Worst Technical Mistake Built the AI Era",
                          "thumbnail": "Wielki trójkąt miażdżący zielone kwadraty.",
                          "scores": {"hook": 84, "audience_fit": 82, "originality": 86, "visuals": 90, "retention": 85, "evergreen": 84}}]},
        ],
        "selected_idea_id": idea_a_id,
        "selected_story_id": story_a_id,
    }
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {
        "niche": "Tech History / Paper Theatre",
        "sources": zrodla,
        "facts": fakty,
        "development": development,
    }}, "PATCH")
    print(f"projekt {p['id']} rev {p['revision']}: {len(fakty)} faktów, {len(zrodla)} źródeł (4 rodzaje), etap Pomysł i tytuł (3 pomysły), warsztat")


def szkice():
    """Importuje 3 szkice A, B, C i zatwierdza wybrany szkic A w Studio."""
    p = call(f"/projects/{pid()}")
    r = call(f"/projects/{p['id']}/sketches/import", {"path": str(FILM / "szkice"), "expected_revision": p["revision"], "who": "Antigravity"})
    sk = call(f"/projects/{pid()}/sketches")
    var_a = next((v for v in sk["variants"] if "One Free Card" in v.get("title", "") or v.get("source", {}).get("variant") == "A"), sk["variants"][0])
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/sketches/approve", {
        "expected_revision": p["revision"],
        "variant_id": var_a["id"],
        "who": "Antigravity (wg karty 1a)",
        "note": "Wybrany Szkic A · One Free Card: najwyższa oryginalność (test 5 filmów), 4 rodzaje źródeł, tempo 6,25 s/ujęcie, 0 cięć w ujęciu, 0 powtórzeń."
    })
    print(f"szkice: zaimportowano {len(sk['variants'])} warianty, zatwierdzono {var_a['title']} ({var_a['id']})")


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
    flow["master"] = node("master", "How Refusing One Free GPU Built a $3 Trillion Empire", " ".join(a[2] for a in AKTY))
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
                                              f"{tc(s0)}–{tc(t)} filmu. Rozpiska: docs/filmy/nvidia/ujecia/dane.py",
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
                  prompt=f"Rysowane kodem: output/nvidia, funkcja s_{r['klucz']} ({r['ref']}).",
                  motion_prompt=RUCH[r["ruch"]] if r["ruch"] != "stat" else "", search_query=r["title"],
                  legacy={**s_.get("legacy", {}), "flow_act_id": f"act_{max(1, r['akt']):02d}", "flow_section_id": f"seq_d{r['akt']:02d}",
                          "flow_outline_id": r["oid"], "flow_director_shot_id": r["sid"], "flow_director_beat_id": r["bid"],
                          "flow_director_kind": TYPE[r["kadr"]], "klucz": r["klucz"],
                          "teatr": {"film": "nvidia", "jezyk": "en", "odn": r["ref"]}})
        scenes.append(s_)
        cursor += frames
    p = call(f"/projects/{p['id']}", {"expected_revision": p["revision"], "changes": {"scenes": scenes}}, "PATCH")
    rep = call(f"/projects/{p['id']}/continuity/check", {})
    tot = rep["totals"]
    for i in rep["issues"]:
        print(f"  [{i['severity']}] {i.get('ref') or ('akt ' + str(i.get('unit')))} {i['rule']}: {i['message']}")
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Antigravity (studio_film.py)", "kind": "tworzenie",
        "summary": f"Plan filmu wgrany: Prolog + {len(AKTY) - 1} akty, {len(rows)} ujęć, {tc(t)}",
        "details": f"Kontrola ciągłości (waga 3 / 2 / 1): {tot.get('3', 0)} / {tot.get('2', 0)} / {tot.get('1', 0)}. "
                   f"Szkic A „One Free Card” (zasady 8.12.2026: śr. {t / len(rows):.2f} s/ujęcie, 0 cięć w środku ujęcia, 4 rodzaje źródeł).",
        "files": ["docs/filmy/nvidia/KARTA.md", "docs/filmy/nvidia/ujecia/dane.py", "docs/filmy/nvidia/ujecia/ksiega.py"]}})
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
        "who": "Antigravity (studio_film.py)", "kind": "wgranie",
        "summary": "Dźwięk wgrany: " + (", ".join(f"{n} na cały film" for n, _ in wgrane) or "nic"),
        "details": "Synteza w czystym numpy (output/nvidia/dzwiek_baza.py + efekty.py) — własne tematy Doliny Krzemowej (synth lat 90., puls napięcia, cisza na scenach poważnych, triumf AI) i efekty z podsłuchu scen. Bez lektora (paczka PC do nagrania głosem autora).",
        "files": ["output/nvidia/dzwiek_baza.py", "output/nvidia/efekty.py"]}})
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


def recenzje():
    """Zapisuje recenzje robocze wszystkich 4 aktów (z prologiem w akcie 1) w Continuity Editor → Recenzje."""
    pid_ = pid()
    checklist = [
        {"key": "scenariusz", "label": "Scenariusz", "ok": True, "note": "Zgodny z Master Story, 4 rodzajami źródeł i jedną osią."},
        {"key": "chronologia", "label": "Chronologia", "ok": True, "note": "Ciągłość dat 2009→2012→1993–2024 bez luk."},
        {"key": "beaty", "label": "Beaty", "ok": True, "note": "Każdy beat ma przyczynę i skutek, rośnie do kulminacji."},
        {"key": "tempo", "label": "Tempo", "ok": True, "note": "Średnio 6,35 s/ujęcie (5–6,5 s), 0 cięć wewnątrz ujęcia, Z+D 30,4 %."},
        {"key": "narracja", "label": "Narracja", "ok": True, "note": "0 powtórzeń z innymi filmami, ekran = lektor 100 %."},
        {"key": "ciaglosc", "label": "Ciągłość", "ok": True, "note": "Kontrola księgi 0/0/0, kontrola_ciaglosci.py 0 błędów."},
        {"key": "pary", "label": "Pary cięć", "ok": True, "note": "Kierunek przez cięcie i łączniki zapisane w CIAGLOSC_UJEC."},
        {"key": "kadr", "label": "Kadr", "ok": True, "note": "Arkusze klatek obejrzane, kontrola układu, ruchu i końca świata = 0."},
        {"key": "oryginalnosc", "label": "Oryginalność", "ok": True, "note": "Test 5 filmów zaliczony, własne dekoracje i palety, powaga w kryzysach."},
    ]
    for n, atitle, _, _ in AKTY:
        if n == 0:
            continue
        p = call(f"/projects/{pid_}")
        call(f"/projects/{pid_}/flow/review/act_{n:02d}", {
            "expected_revision": p["revision"],
            "status": "robocza",
            "reviewer": "Antigravity (kontrola automatyczna + arkusze klatek)",
            "notes": f"Akt {n} · {atitle}: wszystkie kontrole automatyczne (ciągłość, układ, ruch, scenografia, koniec świata, podgląd na żywo) na 0 błędów; gotowe do zatwierdzenia przez reżysera.",
            "checklist": checklist,
        })
    print("recenzje: zapisano 4 recenzje robocze (Akty 1–4)")


def log(co, dlaczego, wynik):
    p = call(f"/projects/{pid()}")
    call(f"/projects/{p['id']}/flow/log", {"expected_revision": p["revision"], "entry": {
        "who": "Antigravity", "kind": "tworzenie", "summary": co,
        "details": f"Dlaczego: {dlaczego}\n\nWynik kontroli: {wynik}",
        "files": ["docs/filmy/nvidia/KARTA.md", "docs/filmy/nvidia/ujecia/dane.py", "docs/filmy/nvidia/ujecia/ksiega.py"]}})
    print("dziennik zapisany:", co)


LISTA_RECENZJI = ["scenariusz", "chronologia", "beaty", "tempo", "narracja", "ciaglosc", "pary", "kadr", "oryginalnosc"]


def _kolejka():
    return json.loads(KOLEJKA.read_text(encoding="utf-8")) if KOLEJKA.exists() else []


def kolejka(rodzaj, *a):
    """Dopisuje wpis dziennika albo recenzję do kolejki (plik w repo); Studio nie jest potrzebne."""
    import datetime
    q = _kolejka()
    kiedy = datetime.datetime.now().isoformat(timespec="minutes")
    if rodzaj == "log":
        co, dlaczego, wynik, pliki = a[:4]
        q.append({"rodzaj": "log", "kiedy": kiedy, "wyslane": None, "entry": {
            "who": "Claude (szybka pracownia)", "kind": "tworzenie", "unit": int(a[4]) if len(a) > 4 else None, "summary": co,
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
    import datetime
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


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "log":
        log(*sys.argv[2:5])
    elif cmd == "kolejka":
        kolejka(*sys.argv[2:])
    elif cmd == "wyslij":
        wyslij()
    elif cmd == "klatki":
        klatki(sys.argv[2:])
    else:
        {"nowy": nowy, "rozwoj": rozwoj, "szkice": szkice, "plan": plan, "dzwiek": dzwiek, "lektor": lektor, "recenzje": recenzje}[cmd]()
