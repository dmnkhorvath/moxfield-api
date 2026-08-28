"""Runtime configuration helpers."""

from __future__ import annotations

import os
from dataclasses import dataclass
from functools import lru_cache


@dataclass(frozen=True)
class Settings:
    """Application settings sourced from environment variables."""

    mongo_uri: str
    mongo_db: str
    mongo_users_collection: str
    mongo_decks_collection: str
    mongo_deck_summaries_collection: str
    moxfield_user_agent: str
    moxfield_referer: str
    request_min_interval: float

    @classmethod
    def from_env(cls) -> "Settings":
        """Construct settings using environment variables with sane defaults."""
        return cls(
            mongo_uri=os.getenv("MONGO_URI", "mongodb://localhost:27017"),
            mongo_db=os.getenv("MONGO_DB_NAME", "moxfield"),
            mongo_users_collection=os.getenv("MONGO_USERS_COLLECTION", "users"),
            mongo_decks_collection=os.getenv("MONGO_DECKS_COLLECTION", "decks"),
            mongo_deck_summaries_collection=os.getenv(
                "MONGO_DECK_SUMMARIES_COLLECTION", "deck_summaries"
            ),
            # Whitelisted Moxfield User-Agent. Treated as a secret credential:
            # supplied via environment / .env only, never committed to the repo.
            # Falls back to a generic browser UA so the app still boots without it.
            moxfield_user_agent=os.getenv(
                "MOXFIELD_USER_AGENT",
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/118.0.0.0 Safari/537.36",
            ),
            moxfield_referer=os.getenv(
                "MOXFIELD_REFERER", "https://www.moxfield.com/"
            ),
            # Moxfield asks for <= 1 request/second. Enforced client-side.
            request_min_interval=float(os.getenv("MOXFIELD_MIN_INTERVAL", "1.0")),
        )


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings.from_env()

