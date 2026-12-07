"""De filmadviseur als API, zodat een frontend of Postman hem kan gebruiken.

Gebruik: klik met rechts op dit bestand en kies Run (of: python stappen/api.py).
Daarna: POST http://127.0.0.1:8001/advies met body {"vraag": "..."}.
"""
import sys
from pathlib import Path

# Zorgt dat Python config.py en netflix_api.py in de hoofdmap kan vinden.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import uvicorn  # noqa: E402
from fastapi import FastAPI  # noqa: E402
from pydantic import BaseModel  # noqa: E402

from adviseur import adviseer  # noqa: E402


# Wat er binnenkomt
class AdviesVraag(BaseModel):
    vraag: str
    # Optionele filters: zonder waarde wordt er niet op gefilterd
    max_minuten: int | None = None
    leeftijd: int | None = None
    jaar: int | None = None


# Wat er teruggaat
class AdviesAntwoord(BaseModel):
    antwoord: str
    films: list[str]


app = FastAPI(title="Filmadviseur")


@app.post("/advies", response_model=AdviesAntwoord) #gebruik template om dit makkelijker te maken
def advies(body: AdviesVraag):
    return adviseer(body.vraag, body.max_minuten, body.leeftijd, body.jaar)


if __name__ == "__main__":
    # Poort 8001, want de backend draait al op 8000
    uvicorn.run(app, host="127.0.0.1", port=8001)
