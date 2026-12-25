
from unittest.mock import MagicMock, patch

import pytest

from app.loaders.database_loader import load_record


@patch("app.loaders.database_loader.get_engine")
def test_load_record_success(mock_get_engine):
    mock_engine = MagicMock()
    mock_get_engine.return_value = mock_engine

    mock_connection = MagicMock()
    mock_engine.begin.return_value.__enter__.return_value = mock_connection

    mock_result = MagicMock()
    mock_result.scalar_one.return_value = 1
    mock_connection.execute.return_value = mock_result

    record_id = load_record(
        "Customer name: Ravi",
        {"customer_name": "Ravi"}
    )

    assert record_id == 1
    mock_connection.execute.assert_called_once()
    mock_engine.dispose.assert_called_once()


def test_load_record_rejects_empty_text():
    with pytest.raises(ValueError, match="Source text cannot be empty"):
        load_record(" ", {"customer_name": "Ravi"})


def test_load_record_rejects_empty_data():
    with pytest.raises(ValueError, match="non-empty dictionary"):
        load_record("Customer name: Ravi", {})


def test_load_record_rejects_non_dictionary():
    with pytest.raises(ValueError, match="non-empty dictionary"):
        load_record("Customer name: Ravi", ["Ravi"])
