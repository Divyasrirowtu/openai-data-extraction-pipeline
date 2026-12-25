
from unittest.mock import patch

import pytest

from app.pipeline import process_text


@patch("app.pipeline.load_record")
@patch("app.pipeline.transform_data")
@patch("app.pipeline.OpenAIExtractor")
def test_complete_pipeline_success(
    mock_extractor_class,
    mock_transform,
    mock_loader
):
    mock_extractor = mock_extractor_class.return_value
    mock_extractor.extract.return_value = {
        "Customer Name": "Ravi"
    }

    mock_transform.return_value = {
        "customer_name": "Ravi"
    }

    mock_loader.return_value = 10

    result = process_text("Customer Name: Ravi")

    assert result["status"] == "success"
    assert result["record_id"] == 10
    assert result["extracted_data"] == {
        "customer_name": "Ravi"
    }

    mock_extractor.extract.assert_called_once()
    mock_transform.assert_called_once()
    mock_loader.assert_called_once()


def test_pipeline_rejects_empty_input():
    with pytest.raises(ValueError, match="Input text cannot be empty"):
        process_text("   ")


@patch("app.pipeline.load_record")
@patch("app.pipeline.transform_data")
@patch("app.pipeline.OpenAIExtractor")
def test_pipeline_stops_if_extraction_fails(
    mock_extractor_class,
    mock_transform,
    mock_loader
):
    mock_extractor = mock_extractor_class.return_value
    mock_extractor.extract.side_effect = RuntimeError(
        "Extraction failed"
    )

    with pytest.raises(RuntimeError, match="Extraction failed"):
        process_text("Customer Name: Ravi")

    mock_transform.assert_not_called()
    mock_loader.assert_not_called()


@patch("app.pipeline.load_record")
@patch("app.pipeline.transform_data")
@patch("app.pipeline.OpenAIExtractor")
def test_pipeline_stops_if_transformation_fails(
    mock_extractor_class,
    mock_transform,
    mock_loader
):
    mock_extractor = mock_extractor_class.return_value
    mock_extractor.extract.return_value = {"Customer Name": "Ravi"}

    mock_transform.side_effect = ValueError("Invalid data")

    with pytest.raises(ValueError, match="Invalid data"):
        process_text("Customer Name: Ravi")

    mock_loader.assert_not_called()
