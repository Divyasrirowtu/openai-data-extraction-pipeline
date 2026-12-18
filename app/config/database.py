
from sqlalchemy import URL, create_engine
from sqlalchemy.engine import Engine

from app.config.settings import settings


def get_database_url():
    """Build a PostgreSQL connection URL safely."""

    return URL.create(
        drivername="postgresql+psycopg2",
        username=settings.DB_USER,
        password=settings.DB_PASSWORD,
        host=settings.DB_HOST,
        port=settings.DB_PORT,
        database=settings.DB_NAME,
    )


def get_engine() -> Engine:
    """Create SQLAlchemy database engine."""

    return create_engine(
        get_database_url(),
        pool_pre_ping=True,
        pool_size=5,
        max_overflow=10,
        echo=False,
    )
