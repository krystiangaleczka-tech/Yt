"""Zakłada albo odświeża projekt filmu o Jobsie i Gatesie w DocOS Studio: źródła, fakty, idea.

  python3 docs/filmy/jobs-gates/studio_projekt.py                        — projekt, źródła, fakty
  python3 docs/filmy/jobs-gates/studio_projekt.py log "co" "dlaczego" "wynik kontroli"   — wpis w dzienniku pracy

Studio musi działać (port 8876 albo DOCOS_API_PORT). Skrypt niczego nie zatwierdza: robi to reżyser. Uruchomiony drugi raz
odświeża ten sam projekt (szuka go po tytule), więc można go puścić i w chmurze, i na komputerze reżysera.
"""
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE / "ujecia")]
from fakty import FAKTY, ZRODLA  # noqa: E402
from dane import RETENCJA  # noqa: E402

API = f"http://127.0.0.1:{os.environ.get('DOCOS_API_PORT', '8876')}/api"
TYTUL = "Why Steve Jobs and Bill Gates Couldn't Talk"
KANAL = "Paper Theatre"
DATA = "2026-12-24"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def call(metoda, sciezka, body=None):
    req = urllib.request.Request(API + sciezka, method=metoda, data=None if body is None else json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json", "X-Docos-Request": "1"})
    try:
        return json.loads(OPENER.open(req, timeout=60).read())
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{metoda} {sciezka}: {e.code} {e.read().decode()[:600]}")


def projekt():
    for p in call("GET", "/projects"):
        if p["title"] == TYTUL and not p.get("archived"):
            return p["id"]
    kanal = next((k for k in call("GET", "/channels") if k["name"] == KANAL), None) or call("POST", "/channels", {"name": KANAL})
    return call("POST", "/projects", {"title": TYTUL, "language": "en", "channel_id": kanal["id"],
                                      "production_mode": "animation_2d"})["id"]


def main():
    pid = projekt()
    if len(sys.argv) > 1 and sys.argv[1] == "log":
        co, dlaczego, wynik = (sys.argv[2:] + ["", "", ""])[:3]
        r = call("POST", f"/projects/{pid}/flow/log", {"entry": {
            "who": "Claude", "kind": "tworzenie", "unit": 0, "summary": co,
            "details": f"Dlaczego: {dlaczego}\nWynik kontroli: {wynik}", "files": ["docs/filmy/jobs-gates/"]}})
        print("dziennik:", "zapisane" if r else r)
        return
    p = call("GET", f"/projects/{pid}")
    zmiany = {
        "sources": [{"id": i, "provider": "web", "title": t, "author": f"{a} ({r})", "url": u, "accessed_at": DATA}
                    for i, (t, a, r, u) in ZRODLA.items()],
        "facts": [{"id": f"fact_{i}", "claim": tw, "source": "; ".join(ZRODLA[z][0] for z in zr), "source_id": zr[0], "url": ZRODLA[zr[0]][3],
                   "status": st, "note": f"{uw} Ujęcia: {uj}".strip(), "checked_at": DATA} for i, uj, tw, zr, st, uw in FAKTY],
        "development": {**(p.get("development") or {}), "topic_area": "Steve Jobs i Bill Gates: trzydzieści lat kłótni i telefonów",
                        "viewer_promise": RETENCJA["idea"]["zdanie"], "target_minutes": 8,
                        "constraints": "Bez logo Apple, Microsoft i Windows w kadrze. Scenariusz v2 czeka na reżysera. Lektor w podglądzie jest zastępczy."},
    }
    p = call("PATCH", f"/projects/{pid}", {"expected_revision": p["revision"], "changes": zmiany})
    print("projekt:", pid, "| źródeł", len(zmiany["sources"]), "| faktów", len(zmiany["facts"]))


if __name__ == "__main__":
    main()
