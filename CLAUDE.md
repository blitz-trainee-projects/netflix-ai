# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Wat dit project is

Een leertraject (Blitz, stap 1–10). De cursist bouwt AI-features bovenop een bestaande Netflix-backend die in een **andere repo** (`netflix-backend`) draait. Deze repo bevat de opdrachten, een kleine client naar die backend, en de plek voor de eigen scripts per stap. Teksten, commentaar en opdrachten zijn in het Nederlands; houd dat aan.

## Commando's

Er is geen test-suite, linter of build-stap geconfigureerd. Python 3.13 is de bedoelde versie.

```powershell
pip install -r requirements.txt       # of via PyCharm: Install requirements
python netflix_api.py                 # test de verbinding met de backend (print de films)
python scripts/films_laden.py         # zet data/films.json in de backend (slaat bestaande titels over)
```

- De backend moet eerst draaien (`run.py` in de backend-repo, standaard `http://127.0.0.1:8000`).
- Scripts in `stappen/` draaien vanuit PyCharm, die de projectroot op het pad zet. Vanuit de terminal moet de projectroot op `PYTHONPATH` staan, anders vindt `from config import settings` het module niet.
- Vanaf stap 7 wordt Claude Code in de terminal gebruikt (`claude` in de projectroot).

## Configuratie

`config.py` leest `.env` uit de projectroot via `pydantic-settings` (`settings.anthropic_api_key`, `settings.voyage_api_key`, `settings.netflix_api_url`). Keys horen alleen daar vandaan te komen, nooit hard in code. `.env` is gitignored; `env.example` is de sjabloon. De Voyage-key is alleen nodig vanaf stap 4.

## Afspraken

- Beantwoordt vragen en schrijf commentaar altijd in het Nederlands.
- Importeer geen nieuwe libraries zonder om toestemming te vragen.
- Mijn backend is een andere repo; `netflix-backend`. Het heeft de volgende endpoints:
`GET /movies`, `GET /movies/{movie_id}`, `POST /movies` , `PUT /movies/{movie_id}`, `DELETE /movies/{movie_id}` \
`GET /plans`, `GET /plans/cheapest`, `GET /plans/{plan_id}`.

## Architectuur

- **`config.py`** — het enige punt waar instellingen en secrets binnenkomen. Alle andere modules importeren `settings` van hier.
- **`netflix_api.py`** — de enige plek die HTTP met de backend praat (`get_movies()` → `GET /movies`, `add_movie()` → `POST /movies`). Nieuwe code die films nodig heeft, hergebruikt deze functies in plaats van zelf `requests` te gebruiken.
- **`scripts/films_laden.py`** — eenmalige seed-script. Het voegt de Python-root toe aan `sys.path` zodat het `netflix_api` kan importeren; dat is het patroon dat de scripts in `scripts/` volgen.
- **`data/films.json`** — de 37 films voor de seed. `data/embeddings.json` (gegenereerd in stap 4) staat in `.gitignore`.
- **`stappen/`** — de eigen scripts van de cursist, per stap (bv. `stap2_eerste_call.py`, `stap4_rag.py`). 
- **`antwoorden/`** — de uitgewerkte antwoorden, tabellen en reflecties per stap (markdown).
- **`docs/opdrachten/`** — de opdrachten per stap. Lees de betreffende stap-opdracht voordat je aan een stap-script werkt; die beschrijft het gewenste resultaat. Read only.


