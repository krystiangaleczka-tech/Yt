"""Paczka nagranych efektów do filmu „Kraj 1822”: pobiera pliki na wolnej licencji (CC0), tnie je na pojedyncze zdarzenia i robi spis.

python3 efekty_przygotuj.py pobierz   → /home/user/efekty_probki (albo $EFEKTY): paczki z OpenGameArt i nagrania z Freesound
python3 efekty_przygotuj.py potnij    → …/gotowe/<rodzaj>/NN.wav + gotowe/spis.json + docs/filmy/kraj-1822/SPIS_DZWIEKOW.md

Zasada Podręcznika (rozdział „Dźwięk”): dźwięki tylko z prawdziwych nagrań, paczka poza repozytorium, w repozytorium sam spis. Autor i licencja
każdego nagrania są czytane z jego strony; plik bez CC0 nie wchodzi. Zapis źródła: „paczka/plik”, „f123” (numer na Freesound), „v/…” (VSCO 2 CE),
po @ wycinek w sekundach: „f123@0.5-1.2”, kilka wycinków po przecinku.
"""
import html
import json
import os
import re
import subprocess
import sys
import wave
import zipfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

SR = 48000
BAZA = Path(os.environ.get("EFEKTY", "/home/user/efekty_probki"))
VSCO = Path(os.environ.get("VSCO", "/home/user/vsco"))
GOT = BAZA / "gotowe"
SPIS = Path(__file__).resolve().parents[2] / "docs/filmy/kraj-1822/SPIS_DZWIEKOW.md"
OGA = "https://opengameart.org/content/"
PACZKI = {  # skrót: (plik zip, strona, autor)
    "sfx": ("100-CC0-SFX_0", "100-cc0-sfx", "rubberduck"), "v2": ("sfx_100_v2", "100-cc0-sfx-2", "rubberduck"), "dm": ("100-CC0-wood-metal-SFX", "100-cc0-metal-and-wood-sfx", "rubberduck"),
    "rpg": ("80-CC0-RPG-SFX_0", "80-cc0-rpg-sfx", "rubberduck"), "bfh": ("sfx_breaking_and_falling", "75-cc0-breaking-falling-hit-sfx", "rubberduck"), "woda": ("water-splash-slime-sfx", "40-cc0-water-splash-slime-sfx", "rubberduck"),
    "ken": ("RPGsounds_Kenney", "50-rpg-sound-effects", "Kenney"), "kas": ("kenney_casino-audio", "54-casino-sound-effects-cards-dice-chips", "Kenney"), "swi": ("swishes", "swishes-sound-pack", "artisticdude"),
}
W = lambda p, s: [f"{p}/{x}" for x in s.split()]
# rodzaj: (filtr dolnozaporowy Hz, najdłuższe zdarzenie s, źródła)
KAT = {
    "krok_drewno": (70, 0.34, W("ken", "footstep00 footstep01 footstep02 footstep03 footstep04 footstep05 footstep06 footstep07 footstep08 footstep09") + W("v2", "sfx100v2_footstep_wood_01 sfx100v2_footstep_wood_03 sfx100v2_footstep_wood_04")
                    + ["f798870@3.40-3.75,4.25-4.6,5.09-5.45,6.0-6.35,6.98-7.3,13.46-13.8,15.18-15.5,16.02-16.4", "f798871@0.85-1.2,1.68-2.0,3.28-3.45"]),
    "krok_bruk": (110, 0.30, W("v2", "sfx100v2_footstep_01 sfx100v2_footstep_02") + ["f695945@auto8", "f784301@auto8", "f868548@auto6", "f757207@auto4"] + W("rpg", "item_stone_01") + W("bfh", "bfh1_rock_falling_02 bfh1_rock_falling_08")),
    "krok_piasek": (110, 0.36, ["f560950@auto10", "f655366@auto8", "f376797@auto8"]),
    "ciezkie": (35, 0.9, W("sfx", "slam_02 slam_03 slam_04 slam_06") + W("v2", "sfx100v2_wood_hit_01 sfx100v2_wood_hit_02 sfx100v2_hit_01 sfx100v2_door_03 sfx100v2_door_01") + W("bfh", "bfh1_hit_02 bfh1_hit_07") + W("dm", "wood_slam_04 misc_03")
                + ["f346694@0.47-1.2", "f447922", "f504626@0.41-1.3", "f683031"]),
    "stuk": (60, 0.5, W("sfx", "wooden_01 hit_03 hit_04 wooded_box_open") + W("dm", "wood_hit_04 wood_hit_07 wood_hit_08 wood_hit_09 wood_close_01 wood_close_02 wood_hammer_01 wood_hammer_02 misc_06 misc_15 wood_misc_03") + W("ken", "bookPlace1 bookPlace2 bookPlace3 bookClose")
             + W("v2", "sfx100v2_misc_08 sfx100v2_misc_30 sfx100v2_hit_02 sfx100v2_misc_01") + W("bfh", "bfh1_hit_06 bfh1_hit_08 bfh1_wood_hit_01 bfh1_wood_hit_03") + W("rpg", "wood_03 wood_05") + W("kas", "dice-throw-1 dice-throw-3")),
    "stuk_jasny": (120, 0.35, W("dm", "wood_hit_01 wood_hit_03 wood_hit_06 wood_misc_04 wood_misc_08") + W("sfx", "wooden_02 wooden_03") + W("ken", "chop") + W("rpg", "item_wood_02 wood_02") + W("kas", "die-throw-1 die-throw-4") + W("v2", "sfx100v2_wood_04 sfx100v2_wood_hit_03") + W("bfh", "bfh1_hit_03 bfh1_hit_12")),
    "tyk": (250, 0.12, W("kas", "chip-lay-1 chip-lay-2 chips-collide-1 chips-collide-2 chips-collide-3 chips-collide-4 chips-stack-1 chips-stack-2 chips-stack-4 chips-stack-5 chips-stack-6 chips-handle-2") + W("sfx", "switch_01 switch_02 hit_02") + W("v2", "sfx100v2_switch_01 sfx100v2_switch_02 sfx100v2_hit_03 sfx100v2_metal_hit_02") + W("rpg", "lock_02")),
    "papier_k": (220, 0.22, W("kas", "card-place-2 card-place-3 card-place-4 card-slide-4 card-slide-7 card-slide-8 cards-pack-open-1") + W("ken", "bookFlip1 bookFlip3") + W("v2", "sfx100v2_misc_07") + ["f699337", "f860360", "f667180@0.0-0.2", "f842183@0.22-0.5"]),
    "papier_s": (220, 0.5, W("kas", "card-shove-1 card-shove-2 card-shove-3 card-shove-4 cards-pack-take-out-1") + W("sfx", "paper_01 paper_04") + W("ken", "bookFlip2") + ["f783672@0.12-0.62", "f366513@0.22-0.75", "f540263", "f596553@0.0-0.45,0.48-1.0", "f152992@0.18-0.66,1.0-1.5", "f369490@0.14-0.6", "f431871@0.0-0.5"]),
    "papier_d": (220, 1.1, W("sfx", "paper_02 paper_03") + W("rpg", "book_02 book_03 book_04") + W("kas", "cards-pack-open-2 cards-pack-take-out-2") + ["f272015@0.07-1.1,1.44-2.5", "f745897@0.42-1.45,1.8-2.8", "f235617@0.48-1.5", "f461694@0.13-1.15", "f369490@0.8-1.8", "f152992@1.9-3.0", "f707328@0.16-1.2"]),
    "rozdarcie": (200, 0.9, ["f121200", "f140461", "f343098@0.2-0.8", "f568966", "f676626"]),
    "swist": (100, 1.2, ["f393811", "f547448", "f547449", "f563486", "f733890", "f786514", "f810065", "f830856"] + W("swi", "swish-1 swish-2 swish-3 swish-4 swish-5 swish-6 swish-7 swish-8 swish-9 swish-10 swish-11 swish-12 swish-13") + W("ken", "knifeSlice") + ["f841835@0.40-0.88", "f493505"]),
    "pop": (120, 0.3, ["f323738", "f527522", "f577800", "f618048@0.28-0.55", "f704168@0.31-0.5", "f704169@0.31-0.5", "f744144", "f784918", "f835784", "f846281@0.09-0.35"] + W("sfx", "plop_01 plop_02") + W("woda", "slime_16 splash_09 splash_10")),
    "moneta": (500, 0.9, W("rpg", "item_coins_01 item_coins_02 item_coins_03 item_gem_01") + ["f267412", "f533777@0.2-1.1", "f630018@0.1-1.1", "f692071", "f558992@0.24-0.7", "f552453@0.65-1.5", "f446519@0.18-0.8,0.8-1.6", "f400116"] + W("dm", "metal_hit_04") + W("bfh", "bfh1_metal_falling_03")),
    "monety": (300, 1.1, W("ken", "handleCoins handleCoins2") + W("rpg", "item_coins_04") + ["f336571", "f338260@0.3-1.2", "f485776@0.2-0.8", "f565699@0.7-1.3", "f565700@0.15-1.1", "f847350", "f334969@1.15-2.2,2.55-3.7", "f613312@0.58-1.45,1.9-2.9"]),
    "dzyn": (700, 0.5, W("dm", "metal_hit_02 metal_hit_05") + W("sfx", "glass_01 glass_05 metal_11") + W("v2", "sfx100v2_glass_04 sfx100v2_metal_06") + W("bfh", "bfh1_glass_hit_01 bfh1_metal_hit_01") + W("rpg", "item_gem_03")),
    "skrzyp": (160, 0.7, W("ken", "creak1 creak2 creak3") + W("dm", "wood_squeak_01 wood_squeak_02") + ["f547466@0.12-0.7,1.22-1.9", "f536785@0.0-0.75", "f588509@0.05-0.7", "f638608@0.0-0.7", "f676988@0.0-0.6", "f788015@0.40-1.1,1.3-2.0", "f802593@0.27-0.8,1.05-1.7", "f802598@0.03-0.6", "f802600", "f390123@0.2-0.9"]),
    "drzwi_otw": (60, 1.1, W("ken", "doorOpen_1 doorOpen_2") + W("dm", "door_open_01") + ["f760368@0.40-1.4", "f830452@0.0-0.9"]),
    "drzwi_zam": (40, 0.9, W("ken", "doorClose_1 doorClose_2 doorClose_3 doorClose_4") + W("sfx", "door_close_01 door_close_02") + ["f335763", "f335764", "f702169@0.24-0.95"]),
    "plusk": (70, 1.0, W("woda", "splash_01 splash_02 splash_03 splash_05 splash_06 splash_07 splash_08 splash_11 splash_13 splash_14 splash_15") + W("sfx", "splash_01 splash_02")),
    "pioro": (500, 0.7, ["f371026@0.50-1.25,1.28-2.0,2.10-2.9", "f466582@0.3-1.0,2.0-2.7,18.75-19.45", "f546367@0.5-1.05,1.4-2.0,2.28-2.95", "f553028", "f856167@0.3-1.0,1.5-2.2,3.0-3.7"]),
    "mlotek": (50, 0.9, ["f618138@0.0-0.9,1.12-2.0", "f703748@0.0-0.9", "f173941@0.22-1.0,1.19-2.0"]),
    "szewc": (120, 0.4, ["f568344@auto8"]),
    "lancuch": (300, 0.7, W("rpg", "chain_01 chain_02 chain_03")),
    "dzwoneczki": (500, 0.5, [f"v/Miscellania Raw/Misc 2/sleighbell{n}.wav" for n in ("1_hit_1", "1_hit_2", "1_hit_3", "2_hit_1", "2_hit_2", "1_hit_quiet")]),
    "stempel": (50, 0.6, ["f470710@0.47-1.1"] + W("ken", "bookPlace2") + W("sfx", "slam_04")),
    "pac": (90, 0.4, ["f369130", "f478657", "f794255@0.16-0.38", "f686320"]),
    "bonk": (150, 0.35, W("sfx", "wooden_02") + W("dm", "wood_hit_07")),
    "dmuch": (150, 0.8, ["f242867@0.22-0.8", "f803296", "f826338@1.2-1.9"]),
    "tkanina": (90, 0.8, W("ken", "cloth1 cloth2 cloth4") + ["f844390@0.0-0.7,1.35-2.0,2.48-3.2,3.9-4.6", "f428336", "f244982", "f789038", "f718668@0.18-0.8,1.55-2.2", "f701647@0.4-1.2"]),
    "gwizd": (200, 1.3, ["f497093", "f586529@0.94-1.6,2.56-3.6"]),
    "chrap": (70, 0.9, ["f684528@0.2-1.1", "f491961@1.8-2.7"]),
    "telefon": (250, 1.1, ["f700332", "f536748", "f777572"]),
    "westchnienie": (150, 2.2, ["f763875@0.5-2.6", "f764102@0.95-3.1", "f353924", "f333412@0.1-1.6"]),
    "wiwat": (150, 3.2, ["f863035@0.3-3.4", "f333421@0.1-2.0", "f878720", "f858309@0.25-3.2"]),
    "smiech": (150, 3.2, ["f337795@0.05-3.2", "f480806@0.5-3.6"]),
    "toczy": (50, 1.2, ["f512215@0.3-1.5", "f243688@0.5-1.7,2.5-3.7,4.5-5.7", "f583012@0.5-1.7"]),
    "okret": (150, 3.0, ["f353232", "f353233", "f498676@0.0-3.0"]),
    "koscielny": (90, 5.0, ["f120833", "f321628@0.19-5.2", "f378799", "f57070@1.05-6.0"]),
    "boja": (120, 3.0, ["f479983@0.55-3.2,5.1-8.0"]),
    "fala": (50, 6.0, ["f881589@1.8-8.0", "f517945@21.5-27.5"]),
    "mewa": (600, 1.6, ["f331685@3.0-4.4,9.0-10.4,15.0-16.4,21.0-22.4", "f479528@1.0-2.3,5.5-6.8,11.2-12.5,17.6-19.0", "f732700@2.7-4.1,9.8-11.2,14.4-15.8", "f512099@3.0-4.4,9.0-10.4"]),
    "papuga": (400, 1.4, ["f675964@0.2-1.5", "f699362", "f699367"]),
    "swierszcz": (1500, 3.0, ["o590659@0.5-3.5,5.0-8.0", "o829810@0.3-3.3"]),
    # tła: całe nagranie, kawałek wybiera chwila filmu
    "tlo_ulica": (120, 60, ["f867051", "f850562"]), "tlo_sala": (120, 60, ["f452484", "f480808"]), "tlo_powoz": (60, 60, ["f437092", "f438190", "f479797"]), "tlo_prasa": (60, 60, ["f675545"]),
    "tlo_morze": (50, 60, ["f475350", "f490340", "f517945", "f709210", "f714165"]), "tlo_deszcz": (150, 60, ["f484723", "f397916", "f816110", "f715698"]), "tlo_wiatr": (90, 60, ["f337692", "f697217"]), "tlo_statek": (60, 60, ["f438357"]),
    "tlo_miasto": (60, 20, W("v2", "sfx100v2_loop_highway")), "tlo_noc": (1200, 60, ["o590659", "o468097", "o467099"]),
    "tlo_dzungla": (300, 60, ["o333225", "o479575", "o332727", "o451635", "o272169", "o516157", "o574139", "o644989"]),
    # owady: każde wystąpienie w filmie ma swoje nagranie (reżyser 1.01.2027)
    "owad": (110, 90, ["o525122", "o512663", "o703589", "o856767", "o662970", "o481647", "o717891", "o650750", "o396333"]), "roj": (110, 60, ["o553728", "o324590", "o399244"]),
    "dzwonki": (150, 2.5, ["v/Percussion/Glock/glock_medium_G4.wav", "v/Percussion/Glock/glock_medium_C5.wav", "v/Percussion/Glock/glock_medium_G5.wav", "v/Percussion/Glock/glock_medium_C6.wav", "v/Percussion/Glock/glock_medium_G6.wav", "v/Percussion/Glock/glock_medium_C7.wav"]),
    "ksylofon": (150, 1.2, [f"v/Percussion/Xylo/Xylo_Medium_{n}_ff_01_far.wav" for n in "G3 C4 G4 C5 G5 C6 G6 C7".split()]),
    "marimba": (60, 2.0, [f"v/Percussion/Marimba/Marimba_hit_Outrigger_{n}_loud_01.wav" for n in "F3 C4 G4 B4 F5 C6".split()]),
    "trojkat": (600, 1.8, [f"v/VSCO 1 Percussion/varMetal/triangle/{n}" for n in ("1/triangle1_hit_mp.wav", "2/triangle2_hit_mp.wav", "3/triangle3_hit_mp.wav", "4/triangle4_hit_mp.wav", "2/triangle2_hit_p.wav", "3/triangle3_hit_mf.wav")]),
}


def fs(i):
    """Jedno nagranie z Freesound: strona (licencja, autor, tytuł), potem plik. Zwraca opis albo None, gdy licencja inna niż CC0."""
    kat = BAZA / ("fs2" if i[0] == "f" else "fs")
    js, mp = kat / f"{i[1:]}.json", kat / f"{i[1:]}.mp3"
    if js.exists() and mp.exists():
        return json.loads(js.read_text())
    s = subprocess.run(["curl", "-s", "-L", "-m", "25", "-A", "Mozilla/5.0", f"https://freesound.org/s/{i[1:]}/"], capture_output=True).stdout.decode("utf8", "replace")
    li, t = re.search(r'href="(https?://creativecommons\.org/[^"]*)"', s), re.search(r"<title>([^<]*)", s)
    u, a = re.search(r"https://cdn\.freesound\.org/previews/\d+/[\d_]+-(?:hq|lq)\.mp3", s), re.search(r'href="/people/([^/"]+)/"', s)
    if not (li and "zero" in li[1] and u):
        print("pomijam", i, li and li[1])
        return None
    r = dict(id=i[1:], lic=li[1], tytul=html.unescape(t[1]).replace("Freesound - ", "").strip(), autor=a and a[1], url=u[0].replace("-lq", "-hq"))
    kat.mkdir(parents=True, exist_ok=True)
    if not mp.exists():
        subprocess.run(["curl", "-s", "-L", "-m", "60", "-A", "Mozilla/5.0", "-r", "0-2600000", "-o", str(mp), r["url"]], check=True)
    js.write_text(json.dumps(r, ensure_ascii=False))
    return r


def pobierz():
    for k, (z, _, _) in PACZKI.items():
        d, p = BAZA / "paczki" / z, BAZA / "zip" / f"{z}.zip"
        if d.exists():
            continue
        p.parent.mkdir(parents=True, exist_ok=True)
        d.mkdir(parents=True)
        subprocess.run(["curl", "-s", "-L", "-m", "120", "-A", "Mozilla/5.0", "-o", str(p), f"https://opengameart.org/sites/default/files/{z}.zip"], check=True)
        for i in zipfile.ZipFile(p).infolist():
            b = os.path.basename(i.filename)
            if b.lower().endswith((".ogg", ".wav", ".mp3", ".flac", ".txt")) and not b.startswith("._") and i.file_size < 30e6:
                (d / b).write_bytes(zipfile.ZipFile(p).read(i))
    nr = sorted({s.split("@")[0] for _, _, z in KAT.values() for s in z if re.match(r"[fo]\d", s)})
    with ThreadPoolExecutor(3) as p:
        print("nagrania:", sum(r is not None for r in p.map(fs, nr)), "z", len(nr))


def wczytaj(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.float32).astype(np.float64)


def gora(x, f):
    """Odcina dudnienie i trzaski ręki poniżej f Hz."""
    F = np.fft.rfft(x)
    q = np.fft.rfftfreq(len(x), 1 / SR)
    return np.fft.irfft(F / (1 + (f / np.maximum(q, 0.1)) ** 6), len(x))


def obw(x, ms=5):
    k = int(SR * ms / 1000)
    return np.sqrt(np.convolve(x * x, np.ones(k) / k, "same") + 1e-14)


def auto(x, n):
    """Początki n najgłośniejszych osobnych uderzeń (kroki, monety)."""
    h = SR // 100
    e = np.sqrt((x[:len(x) // h * h].reshape(-1, h) ** 2).mean(1) + 1e-14)
    kand = []
    for i in range(3, len(e) - 30):
        if e[i] > 2.2 * e[max(0, i - 6):i - 1].mean() and e[i:i + 4].max() > np.percentile(e, 80) and (not kand or i - kand[-1] > 25):
            kand.append(i)
    kand = sorted(sorted(kand, key=lambda i: -e[i:i + 5].max())[:n])
    return [(max(0, i / 100 - 0.02), i / 100 + 0.34) for i in kand]


def przytnij(x, dl, tlo):
    """Od pierwszego dźwięku do wybrzmienia, z krótkim wejściem i wyjściem."""
    if not tlo:
        e = obw(x)
        pk = e.max()
        on = int(np.argmax(e > pk * 0.10))
        kon = len(e) - int(np.argmax(e[::-1] > pk * 0.012))
        x = x[max(0, on - 140):min(len(x), kon + 480, on + int(dl * SR))].copy()
    else:
        x = x[:int(dl * SR)].copy()
    a, b = min(96, len(x) // 4), min(1400 if not tlo else 4800, len(x) // 3)
    x[:a] *= np.linspace(0, 1, a)
    x[-b:] *= np.linspace(1, 0, b) ** 1.5
    return x / np.abs(x).max()


def zrodla(s):
    """Plik, opis do spisu i wycinki dla jednego zapisu źródła."""
    g, w = (s.split("@") + [""])[:2]
    if re.match(r"[fo]\d", g):
        kat = BAZA / ("fs2" if g[0] == "f" else "fs")
        if not (kat / f"{g[1:]}.json").exists():
            return None
        r = json.loads((kat / f"{g[1:]}.json").read_text())
        return kat / f"{g[1:]}.mp3", dict(zrodlo=f"https://freesound.org/s/{g[1:]}/", tytul=re.sub(r" by .*$", "", r["tytul"] or ""), autor=r["autor"]), w
    if g.startswith("v/"):
        return VSCO / g[2:], dict(zrodlo="https://github.com/sgossner/VSCO-2-CE", tytul=Path(g).stem, autor="Versilian Studios"), w
    sk, n = g.split("/")
    z, st, a = PACZKI[sk]
    return next(iter((BAZA / "paczki" / z).glob(f"{n}.*")), BAZA / "brak"), dict(zrodlo=OGA + st, tytul=n, autor=a), w


def _tnij(a):
    k, j, s = a
    hp, dl, _ = KAT[k]
    z = zrodla(s)
    if not z or not z[0].exists():
        return [(k, j, None, s)]
    x = wczytaj(z[0])
    tlo = k.startswith("tlo") or k in ("owad", "roj")
    cz = [(0, len(x) / SR)] if not z[2] else auto(gora(x, hp), int(z[2][4:])) if z[2].startswith("auto") else [tuple(map(float, q.split("-"))) for q in z[2].split(",")]
    wy = []
    for a_, b_ in cz:
        y = gora(x[int(a_ * SR):int(b_ * SR)], hp)
        if len(y) < 400 or np.abs(y).max() < 1e-5:
            continue
        wy.append((k, j, przytnij(y, dl, tlo), dict(z[1], od=round(a_, 2))))
    return wy


def potnij():
    spis, brak = {}, []
    zad = [(k, j, s) for k, (_, _, z) in KAT.items() for j, s in enumerate(z)]
    with ThreadPoolExecutor(3) as p:
        R = [r for q in p.map(_tnij, zad) for r in q]
    for k, j, y, op in R:
        if y is None:
            brak.append(op)
            continue
        d = GOT / k
        d.mkdir(parents=True, exist_ok=True)
        n = len(spis.setdefault(k, []))
        with wave.open(str(d / f"{n:02d}.wav"), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes((y * 32000).astype("<i2").tobytes())
        spis[k].append(dict(op, plik=f"{k}/{n:02d}.wav", dl=round(len(y) / SR, 3), nr=j))
    (GOT / "spis.json").write_text(json.dumps(spis, ensure_ascii=False, indent=0))
    L = ["# Spis nagranych efektów — „Kraj, który nie istnieje”", "", "Wszystkie nagrania są na licencji **CC0** (wolno użyć w filmie, który zarabia na YouTube, bez podpisu). Paczka leży poza repozytorium;",
         "odtwarza ją `output/kraj-1822/efekty_przygotuj.py pobierz` i `potnij`. Licencję i autora skrypt czyta ze strony każdego nagrania.", "", "| Rodzaj | Nagranie | Autor | Źródło |", "|---|---|---|---|"]
    for k, R_ in spis.items():
        for (ty, au, zr), _ in {(r["tytul"], r["autor"], r["zrodlo"]): 0 for r in R_}.items():
            L.append(f"| {k} | {ty.replace('|', '/')} | {au} | {zr} |")
    SPIS.write_text("\n".join(L) + "\n")
    print({k: len(v) for k, v in spis.items()}, "brak:", brak)


if __name__ == "__main__":
    dict(pobierz=pobierz, potnij=potnij)[sys.argv[1]]()
