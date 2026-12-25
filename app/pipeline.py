
from app.extractors.openai_extractor import OpenAIExtractor
from app.transformers.data_transformer import transform_data
from app.loaders.database_loader import load_record
from app.config.logger import logger


def process_text(raw_text: str) -> dict:
    if not isinstance(raw_text, str) or not raw_text.strip():
        raise ValueError("Input text cannot be empty.")

    try:
        logger.info("Pipeline started")

        logger.info("Starting OpenAI extraction")
        extractor = OpenAIExtractor()
        extracted_data = extractor.extract(raw_text)

        logger.info("Starting data transformation")
        transformed_data = transform_data(extracted_data)

        logger.info("Starting database loading")
        record_id = load_record(raw_text, transformed_data)

        logger.info("Pipeline completed successfully. Record ID: %s", record_id)

        return {
            "status": "success",
            "record_id": record_id,
            "extracted_data": transformed_data
        }

    except Exception:
        logger.exception("Pipeline execution failed")
        raise
