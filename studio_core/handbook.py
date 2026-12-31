"""Podręcznik pracowni: zasady wspólne dla całej aplikacji, trzymane jako pliki Markdown w repozytorium.

Pliki leżą w ``docs/``, więc są w historii gita i każdy, kto przejmie pracę, ma te same zasady. Aplikacja je
pokazuje i pozwala edytować (zapis wprost do pliku). Zasady konkretnego filmu siedzą w planie filmu (``book``).
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = [
    ("metoda", "Metoda filmu od A do Z: od pomysłu do wniosków z wyników", "docs/podrecznik/00_METODA.md"),
    ("karta-filmu", "Szablon: karta filmu (do skopiowania)", "docs/podrecznik/szablony/karta_filmu.md"),
    ("oryginalnosc", "Oryginalność i bezpieczeństwo kanału: każdy film inny", "docs/podrecznik/14_ORYGINALNOSC.md"),
    ("praca", "Jak pracujemy: od scenariusza do ujęcia", "docs/podrecznik/01_PRACA.md"),
    ("sekwencja", "Sekwencja, świat i ciągłość", "docs/podrecznik/02_SEKWENCJA_I_SWIAT.md"),
    ("rytm", "Rytm i tempo ujęć", "docs/podrecznik/03_RYTM.md"),
    ("retencja", "Retencja: scenariusz jako łańcuch napięcia", "docs/podrecznik/16_RETENCJA.md"),
    ("mechanika", "Mechanika filmu: od zdania do ujęcia i łączenia", "docs/podrecznik/17_MECHANIKA_FILMU.md"),
    ("mechanika-szablon", "Szablon: mechanika filmu (do skopiowania)", "docs/podrecznik/szablony/mechanika_filmu.md"),
    ("kadr", "Wytyczne ujęć: jak budujemy kadr i czego nie wolno", "docs/WYTYCZNE_UJEC.md"),
    ("animacja", "Animacja rysowana kodem", "docs/podrecznik/04_ANIMACJA_KODEM.md"),
    ("szybka-pracownia", "Szybka pracownia: ta sama jakość w połowie czasu", "docs/podrecznik/15_SZYBKA_PRACOWNIA.md"),
    ("lektor", "Lektor: głos jak z wyciszonego studia", "docs/podrecznik/07_LEKTOR.md"),
    ("dzwiek", "Dźwięk: muzyka, efekty i głosy", "docs/podrecznik/08_DZWIEK.md"),
    ("humor", "Humor i gagi: groteska w teatrze papierowym", "docs/podrecznik/09_HUMOR.md"),
    ("publikacja", "Publikacja: miniaturka, tytuł, napisy i Shortsy", "docs/podrecznik/10_PUBLIKACJA.md"),
    ("shortsy", "Shortsy: szukanie tematów z szansą na zasięg", "docs/podrecznik/11_SHORTSY_TEMATY.md"),
    ("short", "Shorts od A do Z: szablon pracy i karta odcinka", "docs/podrecznik/12_SHORTS_OD_A_DO_Z.md"),
    ("karta-shortsa", "Szablon: karta Shortsa (do skopiowania)", "docs/podrecznik/szablony/karta_shortsa.md"),
    ("recenzja", "Recenzja jednostki (dnia)", "docs/podrecznik/05_RECENZJA.md"),
    ("dziennik", "Dziennik pracy i zmiany w locie", "docs/podrecznik/06_DZIENNIK_I_ZMIANY.md"),
    ("poprawki", "Dziennik poprawek: czego nauczył nas każdy film", "docs/podrecznik/13_DZIENNIK_POPRAWEK.md"),
]


def _path(key: str) -> Path:
    found = next((p for k, _, p in MANIFEST if k == key), None)
    if not found:
        raise ValueError("Nie ma takiego rozdziału podręcznika")
    return ROOT / found


def chapters() -> list[dict]:
    out = []
    for key, title, rel in MANIFEST:
        path = ROOT / rel
        out.append({"key": key, "title": title, "path": rel,
                    "text": path.read_text(encoding="utf-8") if path.exists() else ""})
    return out


def save(key: str, text: str) -> dict:
    if not isinstance(text, str) or len(text) > 400_000:
        raise ValueError("Rozdział musi być tekstem do 400 tys. znaków")
    path = _path(key)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return next(c for c in chapters() if c["key"] == key)
