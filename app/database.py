
from sqlalchemy import text
from sqlalchemy.engine import Engine

from app.config.database import get_engine


engine: Engine = get_engine()


def check_database_connection() -> bool:
    """Check whether PostgreSQL is reachable."""

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            return result.scalar() == 1

    except Exception as error:
        print(f"Database connection failed: {error}")
        return False


def close_database_connection():
    """Dispose of the SQLAlchemy connection pool."""

    engine.dispose()
