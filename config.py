from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

# De hoofdmap van het project. Zo vindt Python .env ook als je een script in stappen/ start.
ROOT = Path(__file__).resolve().parent


class Settings(BaseSettings):
    """Leest de instellingen uit .env, net als in je backend."""

    # hide_input_in_errors zorgt dat je API-keys niet in een foutmelding terechtkomen.
    model_config = SettingsConfigDict(env_file=ROOT / ".env", extra="ignore", hide_input_in_errors=True)

    # De keys zijn optioneel, want je hebt ze niet allemaal vanaf stap 1 nodig.
    # De Voyage-key heb je pas nodig vanaf stap 4 (RAG).
    anthropic_api_key: str | None = None
    voyage_api_key: str | None = None

    # Waar je eigen Netflix-backend draait.
    netflix_api_url: str = "http://127.0.0.1:8000"


settings = Settings()
