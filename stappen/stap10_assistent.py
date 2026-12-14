"""Stap 10: de tools van de Netflix-assistent, met per tool een JSON-schema voor de Messages API.

Importeren voert niets uit. De agent loop (stap 10.3) gebruikt TOOLS en TOOL_FUNCTIES.
"""
from adviseur import adviseer
from netflix_api import add_movie, delete_movie, get_movies


# ---------------------------------------------------------------------------
# Tool-functies
# ---------------------------------------------------------------------------

def zoek_films(vraag: str) -> dict:
    """Beantwoordt een vraag op betekenis met de adviseur uit stap 4 (embeddings + Claude)."""
    return adviseer(vraag)


def lijst_films() -> list[dict]:
    """Haalt alle films op uit de backend met GET /movies."""
    return get_movies()


def film_toevoegen(titel: str, beschrijving: str, jaar: int, duur: int, leeftijd: int) -> dict:
    """Voegt een film toe met POST /movies en geeft de opgeslagen film terug, met id."""
    return add_movie({
        "title": titel,
        "description": beschrijving,
        "release_year": jaar,
        "duration_minutes": duur,
        "minimum_age": leeftijd,
    })


def film_verwijderen(movie_id: int) -> dict:
    """Verwijdert een film met DELETE /movies/{movie_id}."""
    delete_movie(movie_id)
    # delete_movie geeft niets terug, maar een tool_result heeft wel inhoud nodig
    return {"verwijderd": movie_id}


# ---------------------------------------------------------------------------
# Schema's (formaat van de Messages API)
# ---------------------------------------------------------------------------

zoek_films_schema = {
    "name": "zoek_films",
    "description": (
        "Zoekt films op betekenis (sfeer, thema, onderwerp) en geeft een advies terug met de "
        "titels die passen. Gebruik dit als gevraagd wordt om aanbevelingen, zoals 'iets met ruimte' of "
        "'een romantische film'. Niet geschikt om alle films of films op jaartal op te sommen: "
        "gebruik daarvoor lijst_films."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "vraag": {
                "type": "string",
                "description": "De vraag of wens van de kijker, in gewone taal.",
            },
        },
        "required": ["vraag"],
    },
}

lijst_films_schema = {
    "name": "lijst_films",
    "description": (
        "Haalt alle films uit de backend op, elk met id, titel, beschrijving, jaar, duur in "
        "minuten en minimumleeftijd. Gebruik dit om te tellen, te filteren (bv. op jaar of "
        "speelduur) of om het id van een film te vinden."
    ),
    "input_schema": {
        "type": "object",
        "properties": {},
        "required": [],
    },
}

film_toevoegen_schema = {
    "name": "film_toevoegen",
    "description": (
        "Voegt een nieuwe film toe aan de Netflix-backend en geeft de opgeslagen film terug, "
        "met het id dat de backend heeft toegekend. Wijzigt de database. Gebruik alleen als gebruiker vraagt een film toe te voegen"
        "Vraag voor deze tool gebruikt wordt aan de gebruiker of hij zeker weet dat hij een film wil toevoegen. Als de gebruiker 'ja' antwoord voeg de film toe, bij elke andere reactie niet"
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "titel": {"type": "string", "description": "De titel van de film."},
            "beschrijving": {"type": "string", "description": "Korte beschrijving van de film."},
            "jaar": {"type": "integer", "description": "Jaar van uitkomst, bv. 2014."},
            "duur": {"type": "integer", "description": "Speelduur in minuten."},
            "leeftijd": {"type": "integer", "description": "Minimumleeftijd van de kijker, bv. 12."},
        },
        "required": ["titel", "beschrijving", "jaar", "duur", "leeftijd"],
    },
}

film_verwijderen_schema = {
    "name": "film_verwijderen",
    "description": (
        "Verwijdert één film definitief uit de Netflix-backend, op basis van zijn id. "
        "Zoek het id eerst op met lijst_films. Wijzigt de database. Gebruik alleen als de gebruiker vraagt een film te verwijderen."
        "Vraag voor deze tool gebruikt wordt aan de gebruiker of hij zeker weet iets te willen verwijderen. Als de gebruiker 'ja' antwoord verwijder de film, bij elke andere reactie niet"
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "movie_id": {"type": "integer", "description": "Het id van de film die verwijderd moet worden."},
        },
        "required": ["movie_id"],
    },
}


# Alles op één plek voor de agent loop
TOOLS = [zoek_films_schema, lijst_films_schema, film_toevoegen_schema, film_verwijderen_schema]

TOOL_FUNCTIES = {
    "zoek_films": zoek_films,
    "lijst_films": lijst_films,
    "film_toevoegen": film_toevoegen,
    "film_verwijderen": film_verwijderen,
}
