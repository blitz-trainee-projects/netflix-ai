"""Zet de films uit data/films.json in je backend. Films die er al zijn (zelfde titel) slaat het over.

Gebruik: start eerst je backend. Klik dan met rechts op dit bestand en kies Run.
"""
import json
import sys
from pathlib import Path

# Zorgt dat Python config.py en netflix_api.py in de hoofdmap kan vinden.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from netflix_api import add_movie, get_movies  # noqa: E402

films = json.loads((ROOT / "data" / "films.json").read_text(encoding="utf-8"))
bestaand = {movie["title"] for movie in get_movies()}

toegevoegd = 0
for film in films:
    if film["title"] in bestaand:
        print(f"Overgeslagen, bestaat al: {film['title']}")
        continue
    add_movie(film)
    toegevoegd += 1
    print(f"Toegevoegd: {film['title']}")

print(f"\nKlaar: {toegevoegd} films toegevoegd, {len(films) - toegevoegd} overgeslagen.")
