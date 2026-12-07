"""MCP-server voor de Netflix-backend.

Biedt drie tools aan die Claude Code (of een andere MCP-client) kan gebruiken:
- lijst_films: alle films uit de backend
- adviseer: een filmadvies op basis van de adviseur uit stap 4
- film_toevoegen: een nieuwe film toevoegen aan de backend

Starten (vanuit de projectroot):
    python mcp_server.py
"""
import sys
from pathlib import Path

from stappen import adviseur

ROOT = Path(__file__).resolve().parent
# De adviseur staat in stappen/, net als in api.py
sys.path.insert(0, str(ROOT / "stappen"))
sys.path.insert(0, str(ROOT))

from mcp.server.mcpserver import MCPServer  # noqa: E402

#from adviseur import adviseur  # noqa: E402
from netflix_api import add_movie, get_movies  # noqa: E402

mcp = MCPServer("netflix")


@mcp.tool()
def lijst_films() -> list[dict]:
    """Geeft alle films uit de Netflix-database terug, met titel, beschrijving, jaar, duur en minimumleeftijd."""
    return get_movies()


@mcp.tool()
def adviseer(vraag: str) -> dict:
    """Beantwoordt een vraag over films met de filmadviseur.

    Geeft {"antwoord": tekst, "films": [titels]} terug. Gebruik dit voor vragen als
    "Welke spannende ruimtefilm kan ik kijken?" of "Wat is een film voor kleine kinderen?".
    """
    return adviseur.adviseer(vraag)


@mcp.tool()
def film_toevoegen(
    titel: str,
    beschrijving: str,
    jaar: int,
    duur_minuten: int,
    minimumleeftijd: int,
) -> dict:
    """Voegt een nieuwe film toe aan de Netflix-database en geeft de opgeslagen film terug, met id.

    Gebruik dit alleen als de gebruiker expliciet vraagt om een film toe te voegen.
    """
    film = {
        "title": titel,
        "description": beschrijving,
        "release_year": jaar,
        "duration_minutes": duur_minuten,
        "minimum_age": minimumleeftijd,
    }
    return add_movie(film)


if __name__ == "__main__":
    mcp.run()
