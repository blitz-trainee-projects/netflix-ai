import json
import voyageai

from config import ROOT, settings
from netflix_api import get_movies

embeddings_path = ROOT / "data" / "embeddings.json"
client = voyageai.Client(api_key=settings.voyage_api_key)


def film_to_text(movie):
    """One text per film, e.g. 'Interstellar (2014, 169 min, 12+): ...'"""
    return f"{movie['title']} ({movie['release_year']}, {movie['duration_minutes']} min, {movie['minimum_age']}): {movie['description']}"


def load_or_create_embeddings():
    # Bestaat het bestand al, lees het in en sla de Voyage-call over
    if embeddings_path.exists():
        return json.loads(embeddings_path.read_text(encoding="utf-8"))

    # De films dienen als de chunks
    movies = get_movies()
    texts = [film_to_text(movie) for movie in movies]

    # Alle films in één call
    result = client.embed(texts, model="voyage-4-lite", input_type="document")
    # link alle films aan hun embedding in een dictionary
    films = [{**movie, "embedding": vector} for movie, vector in zip(movies, result.embeddings)]

    embeddings_path.parent.mkdir(parents=True, exist_ok=True)
    embeddings_path.write_text(json.dumps(films, ensure_ascii=False), encoding="utf-8")
    return films

films = load_or_create_embeddings()
print(f"Aantal films: {len(films)}")
print(f"Lengte van één embedding: {len(films[0]['embedding'])}")
