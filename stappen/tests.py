"""Tests voor de filters in adviseur.py.

Draaien vanuit de projectroot:  python -m pytest stappen/tests.py -v

Er worden geen echte API-calls gedaan: Voyage, Anthropic en de Netflix-backend
worden in de tests vervangen door nepobjecten (monkeypatch).
"""
import os
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

# Zorgt dat Python config.py, netflix_api.py en adviseur.py kan vinden.
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "stappen"))

# adviseur maakt bij het importeren Voyage- en Anthropic-clients aan. Die hebben een key nodig,
# maar er wordt in deze tests nooit echt mee gebeld. Zonder .env vullen we daarom een placeholder in.
os.environ.setdefault("VOYAGE_API_KEY", "test-geen-echte-key")
os.environ.setdefault("ANTHROPIC_API_KEY", "test-geen-echte-key")

import adviseur  # noqa: E402
from adviseur import adviseer, filter_films, zoek_films  # noqa: E402


# Vaste testfilms. De embeddings zijn kleine vectoren zodat we de uitkomst met de hand kunnen narekenen.
FILMS = [
    {"title": "Lang Oud Drama", "description": "Een drama.", "release_year": 1990, "duration_minutes": 200, "minimum_age": 16, "embedding": [1.0, 0.0, 0.0]},
    {"title": "Kort Kinderfilm", "description": "Een tekenfilm.", "release_year": 2015, "duration_minutes": 80, "minimum_age": 0, "embedding": [0.9, 0.1, 0.0]},
    {"title": "Actiefilm", "description": "Een actiefilm.", "release_year": 2020, "duration_minutes": 120, "minimum_age": 12, "embedding": [0.0, 1.0, 0.0]},
    {"title": "Nieuwe Thriller", "description": "Een thriller.", "release_year": 2024, "duration_minutes": 100, "minimum_age": 16, "embedding": [0.0, 0.9, 0.1]},
    {"title": "Sciencefiction", "description": "Een SF-film.", "release_year": 2010, "duration_minutes": 150, "minimum_age": 12, "embedding": [0.0, 0.0, 1.0]},
]


def titels(films):
    return [film["title"] for film in films]


# ---------- filter_films ----------

def test_geen_filters_laat_alle_films_door():
    assert titels(filter_films(FILMS)) == titels(FILMS)


def test_max_minuten_grens_is_inclusief():
    # 120 minuten blijft over bij max 120 (en de kortere films), 150 en 200 vallen af
    resultaat = filter_films(FILMS, max_minuten=120)
    assert titels(resultaat) == ["Kort Kinderfilm", "Actiefilm", "Nieuwe Thriller"]


def test_max_minuten_net_te_lang_valt_af():
    assert "Actiefilm" not in titels(filter_films(FILMS, max_minuten=119))


def test_leeftijd_grens_is_inclusief():
    # Kijker van 12: minimum_age 12 mag, 16 mag niet
    resultaat = filter_films(FILMS, leeftijd=12)
    assert titels(resultaat) == ["Kort Kinderfilm", "Actiefilm", "Sciencefiction"]


def test_leeftijd_onder_minimum_valt_af():
    assert "Nieuwe Thriller" not in titels(filter_films(FILMS, leeftijd=15))


def test_jaar_grens_is_inclusief():
    # Vanaf 2015: 2015, 2020 en 2024 blijven over
    resultaat = filter_films(FILMS, jaar=2015)
    assert titels(resultaat) == ["Kort Kinderfilm", "Actiefilm", "Nieuwe Thriller"]


def test_jaar_een_jaar_eerder_valt_af():
    assert "Sciencefiction" not in titels(filter_films(FILMS, jaar=2011))


def test_alle_filters_samen():
    # Kort Kinderfilm en Actiefilm voldoen aan alle drie; Nieuwe Thriller is te oud voor een kijker van 12
    resultaat = filter_films(FILMS, max_minuten=130, leeftijd=12, jaar=2015)
    assert titels(resultaat) == ["Kort Kinderfilm", "Actiefilm"]


def test_niets_past_geeft_lege_lijst():
    assert filter_films(FILMS, max_minuten=10) == []


def test_filter_wijzigt_originele_lijst_niet():
    kopie = list(FILMS)
    filter_films(FILMS, max_minuten=90)
    assert FILMS == kopie


# ---------- zoek_films (met nepbestanden en nep-Voyage) ----------

class FakeVoyage:
    """Doet alsof het Voyage-client is en houdt bij hoe vaak embed() is aangeroepen."""

    def __init__(self, query_vector):
        self.query_vector = query_vector
        self.aantal_calls = 0

    def embed(self, texts, model, input_type):
        self.aantal_calls += 1
        return SimpleNamespace(embeddings=[self.query_vector])


@pytest.fixture
def nep_voyage(monkeypatch):
    """Vervangt de Voyage-client door een nepobject. De query-vector wijst naar de eerste film."""
    fake = FakeVoyage(query_vector=[1.0, 0.0, 0.0])
    monkeypatch.setattr(adviseur, "client", fake)
    monkeypatch.setattr(adviseur, "load_or_create_embeddings", lambda: FILMS)
    return fake


def test_zoek_films_zonder_resultaat_roept_voyage_niet_aan(nep_voyage):
    assert zoek_films("iets", max_minuten=10) == []
    assert nep_voyage.aantal_calls == 0


def test_zoek_films_geeft_hoogste_gelijkenis_eerst(nep_voyage):
    resultaat = zoek_films("iets", aantal=2)
    assert titels_uit_zoekresultaat(resultaat) == ["Lang Oud Drama", "Kort Kinderfilm"]


def test_zoek_films_kiest_nooit_een_gefilterde_film(nep_voyage):
    # "Lang Oud Drama" past het beste bij de query, maar valt af bij max_minuten=150
    resultaat = zoek_films("iets", aantal=3, max_minuten=150)
    gevonden = titels_uit_zoekresultaat(resultaat)
    assert "Lang Oud Drama" not in gevonden
    assert gevonden[0] == "Kort Kinderfilm"


def test_zoek_films_geeft_maximaal_aantal_terug(nep_voyage):
    assert len(zoek_films("iets", aantal=3)) == 3


def titels_uit_zoekresultaat(resultaat):
    return [match["movie"] for match in resultaat]


# ---------- adviseer (met nep-Voyage en nep-Anthropic) ----------

class FakeAnthropicMessages:
    """Houdt de aanroepen bij en geeft een vast JSON-antwoord terug, zoals Claude dat zou doen."""

    def __init__(self):
        self.aanroepen = []

    def create(self, **kwargs):
        self.aanroepen.append(kwargs)
        tekst = '{"antwoord": "Probeer deze film.", "films": []}'
        return SimpleNamespace(content=[SimpleNamespace(type="text", text=tekst)])


@pytest.fixture
def nep_anthropic(monkeypatch):
    fake = SimpleNamespace(messages=FakeAnthropicMessages())
    monkeypatch.setattr(adviseur, "anthropic_client", fake)
    return fake


def test_adviseer_zonder_passende_films_roept_claude_niet_aan(nep_voyage, nep_anthropic):
    resultaat = adviseer("iets", max_minuten=10)
    assert resultaat == {"antwoord": "Geen films gevonden die aan de filters voldoen.", "films": []}
    assert nep_anthropic.messages.aanroepen == []


def test_adviseer_stuurt_alleen_gefilterde_films_naar_claude(nep_voyage, nep_anthropic):
    adviseer("iets", max_minuten=150)
    verzonden = nep_anthropic.messages.aanroepen[0]["messages"][0]["content"]
    assert "Lang Oud Drama" not in verzonden
    assert "Kort Kinderfilm" in verzonden


def test_adviseer_geeft_antwoord_van_claude_terug(nep_voyage, nep_anthropic):
    resultaat = adviseer("iets")
    assert resultaat == {"antwoord": "Probeer deze film.", "films": []}
