"""Praat met je eigen Netflix-backend.

Dit bestand is het werkende voorbeeld van dit traject. Je backend moet hiervoor draaien
op het adres uit NETFLIX_API_URL in je .env (standaard http://127.0.0.1:8000).
"""
import requests

from config import settings


def get_movies() -> list[dict]:
    """Haalt alle films op met GET /movies. Elke film is een dict met dezelfde velden als MovieResponse."""
    response = requests.get(f"{settings.netflix_api_url}/movies", timeout=10)
    response.raise_for_status()
    return response.json()


def add_movie(movie: dict) -> dict:
    """Voegt een film toe met POST /movies en geeft de opgeslagen film terug, met id."""
    response = requests.post(f"{settings.netflix_api_url}/movies", json=movie, timeout=10)
    response.raise_for_status()
    return response.json()

def delete_movie(movie_id: int) -> None:
    """Verwijdert een film met DELETE /movies/{movie_id}. Geeft niets terug als het gelukt is."""
    response = requests.delete(f"{settings.netflix_api_url}/movies/{movie_id}", timeout=10)
    response.raise_for_status()

if __name__ == "__main__":
    # Klik met rechts op dit bestand en kies Run om te testen of je backend bereikbaar is.
    movies = get_movies()
    print(f"Je backend heeft {len(movies)} films:")
    for movie in movies:
        print(f"- {movie['title']} ({movie['release_year']})")
