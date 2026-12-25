
import json
from sqlalchemy import text

from app.config.database import get_engine


def load_record(source_text: str, extracted_data: dict) -> int:
    """Insert one validated record into PostgreSQL."""

    if not isinstance(source_text, str) or not source_text.strip():
        raise ValueError("Source text cannot be empty.")

    if not isinstance(extracted_data, dict) or not extracted_data:
        raise ValueError("Extracted data must be a non-empty dictionary.")

    engine = get_engine()

    query = text("""
        INSERT INTO extracted_records (source_text, extracted_data)
        VALUES (:source_text, CAST(:extracted_data AS JSONB))
        RETURNING id
    """)

    try:
        with engine.begin() as connection:
            result = connection.execute(
                query,
                {
                    "source_text": source_text.strip(),
                    "extracted_data": json.dumps(extracted_data),
                }
            )
            record_id = result.scalar_one()

        return record_id

    finally:
        engine.dispose()
