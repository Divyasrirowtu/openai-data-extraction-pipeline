
import json
from unittest.mock import MagicMock, patch

import pytest

from app.extractors.openai_extractor import OpenAIExtractor


def test_extract_returns_json():
    with patch("app.extractors.openai_extractor.OpenAI") as mock_openai:
        mock_client = MagicMock()
        mock_openai.return_value = mock_client

        mock_response = MagicMock()
        mock_response.choices[0].message.content = (
            '{"name": "Ravi", "email": "ravi@example.com"}'
        )
        mock_client.chat.completions.create.return_value = mock_response

        extractor = OpenAIExtractor.__new__(OpenAIExtractor)
        extractor.client = mock_client
        extractor.model = "gpt-4o-mini"

        result = extractor.extract("Name: Ravi, Email: ravi@example.com")

        assert result["name"] == "Ravi"
        assert result["email"] == "ravi@example.com"


def test_extract_rejects_empty_text():
    extractor = OpenAIExtractor.__new__(OpenAIExtractor)

    with pytest.raises(ValueError, match="Input text cannot be empty"):
        extractor.extract("   ")
