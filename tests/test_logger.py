
from app.config.logger import get_logger


def test_logger_creation():
    logger = get_logger("test_pipeline_logger")

    assert logger.name == "test_pipeline_logger"
    assert logger.level > 0


def test_logger_writes_to_file():
    logger = get_logger("test_file_logger")

    logger.info("Test log message")

    from app.config.logger import LOG_FILE

    assert LOG_FILE.exists()
    assert "Test log message" in LOG_FILE.read_text(encoding="utf-8")
