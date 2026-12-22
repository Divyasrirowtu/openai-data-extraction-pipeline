
import pytest

from app.transformers.data_transformer import (
    transform_data,
    validate_data,
)

def test_transform_data_cleans_values_and_keys():
    raw_data = {
        "Customer Name": "  Ravi Kumar  ",
        "Email Address": " ravi@example.com ",
        "PhoneNumber": " 9876543210 ",
        "City": " Hyderabad "
    }

    result = transform_data(raw_data)

    assert result["customer_name"] == "Ravi Kumar"
    assert result["email_address"] == "ravi@example.com"
    assert result["phone_number"] == "9876543210"
    assert result["city"] == "Hyderabad"

def test_transform_data_converts_empty_strings_to_none():
    result = transform_data({"Customer Name": "   "})

    assert result["customer_name"] is None

def test_transform_data_cleans_nested_data():
    raw_data = {
        "Customer": {
            "FirstName": " Ravi ",
            "City": " Hyderabad "
        }
    }

    result = transform_data(raw_data)

    assert result["customer"]["first_name"] == "Ravi"
    assert result["customer"]["city"] == "Hyderabad"

def test_transform_data_rejects_non_dictionary():
    with pytest.raises(ValueError):
        transform_data(["Ravi", "Hyderabad"])

def test_transform_data_rejects_empty_data():
    with pytest.raises(ValueError):
        transform_data({})

def test_transform_data_rejects_duplicate_normalized_keys():
    raw_data = {
        "Customer Name": "Ravi",
        "customer_name": "Kumar"
    }

    with pytest.raises(ValueError, match="Duplicate field"):
        transform_data(raw_data)

def test_validate_data_accepts_valid_record():
    assert validate_data({"customer_name": "Ravi"}) is True