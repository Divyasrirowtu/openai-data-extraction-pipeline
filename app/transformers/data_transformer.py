
import re
from collections.abc import Mapping
from typing import Any

def normalize_key(key: str) -> str:
    """Convert a field name into lowercase snake_case."""
    key = key.strip()
    key = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", key)
    key = re.sub(r"[^a-zA-Z0-9]+", "_", key)
    return key.strip("_").lower()

def clean_value(value: Any) -> Any:
    """Clean values recursively without changing their data types."""
    if isinstance(value, str):
        cleaned = value.strip()
        return cleaned if cleaned else None

    if isinstance(value, dict):
        return {
            normalize_key(str(key)): clean_value(item)
            for key, item in value.items()
        }

    if isinstance(value, list):
        return [clean_value(item) for item in value]

    return value

def transform_data(data: dict) -> dict:
    """Clean extracted data and standardize its field names."""
    if not isinstance(data, Mapping):
        raise ValueError("Input data must be a dictionary or mapping.")

    transformed = {}

    for key, value in data.items():
        if not isinstance(key, str) or not key.strip():
            raise ValueError("Every field must have a non-empty string key.")

        normalized = normalize_key(key)

        if not normalized:
            raise ValueError(f"Invalid field name: {key!r}")

        if normalized in transformed:
            raise ValueError(
                f"Duplicate field after normalization: {normalized}"
            )

        transformed[normalized] = clean_value(value)

    validate_data(transformed)
    return transformed

def validate_data(data: dict) -> bool:
    """Check that the transformed record has a valid structure."""
    if not isinstance(data, dict):
        raise ValueError("Transformed data must be a dictionary.")

    if not data:
        raise ValueError("Transformed data cannot be empty.")

    for key in data:
        if not isinstance(key, str) or not key:
            raise ValueError("Every field must have a valid string key.")

    return True