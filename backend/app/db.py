"""Database connection settings and engine factory.

Reads DATABASE_URL from the environment. Defaults to the Compose service
hostname (`db`) so the API reaches PostgreSQL inside the Docker network,
never `localhost`.
"""

from __future__ import annotations

import os
from functools import lru_cache

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine

DEFAULT_DATABASE_URL = "postgresql+psycopg2://kuttaba:kuttaba@db:5432/kuttaba"


@lru_cache(maxsize=1)
def get_database_url() -> str:
    return os.getenv("DATABASE_URL", DEFAULT_DATABASE_URL)


@lru_cache(maxsize=1)
def get_engine() -> Engine:
    return create_engine(
        get_database_url(),
        pool_pre_ping=True,
        pool_recycle=1800,
    )
