"""Długość filmu o Brasie po nagraniu lektora i co zrobić, gdy wyjdzie poniżej 8:02 (karta, sekcja 6–8).

  python3 -I dlugosc.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "docs/filmy/michelin/ujecia"))
import dane  # noqa: E402

UJ = dane.ujecia()
z_glosem = [u for u in UJ if dane.kwestia(u[7])]
nagrane = [u for u in z_glosem if dane.nagranie(u[7])]
razem = sum(u[5] for u in UJ)
glos = sum(dane.okno_kwestii(u[7], u[2] in dane.HAK)[1] for u in z_glosem)
slowa = sum(dane.liczba_slow(dane.kwestia(u[7])) for u in z_glosem)
print(f"Film: {int(razem // 60)}:{razem % 60:04.1f} · nagranych kwestii {len(nagrane)} z {len(z_glosem)} · {slowa / glos:.2f} słowa/s")
if len(nagrane) < len(z_glosem):
    print("Brakuje nagrań:", ", ".join(u[2] for u in z_glosem if u not in nagrane))
if razem < 482:
    print(f"Do 8:02 brakuje {482 - razem:.1f} s. Kolejność reżysera: cisza między zdaniami w ujęciach 49 i 80, potem 52, na końcu 83 (najwyżej 9,5 s).")
