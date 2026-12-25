
from app.extractors.openai_extractor import OpenAIExtractor
from app.transformers.data_transformer import transform_data
from app.loaders.database_loader import load_record


def process_text(raw_text: str) -> dict:
    """
    Execute the complete ETL pipeline:
    Extract -> Transform -> Load.
    """

    if not isinstance(raw_text, str) or not raw_text.strip():
        raise ValueError("Input text cannot be empty.")

    # Step 1: Extract structured data using OpenAI
    extractor = OpenAIExtractor()
    extracted_data = extractor.extract(raw_text)

    # Step 2: Clean and validate extracted data
    transformed_data = transform_data(extracted_data)

    # Step 3: Load transformed data into PostgreSQL
    record_id = load_record(raw_text, transformed_data)

    return {
        "status": "success",
        "record_id": record_id,
        "extracted_data": transformed_data
    }
