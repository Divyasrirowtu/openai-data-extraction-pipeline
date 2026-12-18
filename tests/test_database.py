
from app.database import check_database_connection


def test_database_connection():
    """Verify PostgreSQL database connection."""

    assert check_database_connection() is True
