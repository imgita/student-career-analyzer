
import pytest
import logging

from uuid import uuid4

from utils.logger import setup_logger


# Fixture

@pytest.fixture
def sample_logger(tmp_path):

    logger = setup_logger(
        name=f"test_logger_{uuid4().hex}",
        log_dir=tmp_path
    )

    yield logger

    # Close handlers after testing

    for handler in logger.handlers[:]:

        handler.close()

        logger.removeHandler(handler)


# Test 1: Logger object

def test_logger_creation(sample_logger):

    assert isinstance(
        sample_logger,
        logging.Logger
    )


# Test 2: Logging level

def test_logging_level(sample_logger):

    assert sample_logger.level == logging.INFO


# Test 3: Log file creation

def test_log_file_creation(
    sample_logger,
    tmp_path
):

    assert (tmp_path / "app.log").exists()


# Test 4: Log message written to file

def test_log_message(
    sample_logger,
    tmp_path
):

    sample_logger.info("Test application message")

    content = (tmp_path / "app.log").read_text(
        encoding="utf-8"
    )

    assert "Test application message" in content


# Test 5: Debug message ignored

def test_debug_message(
    sample_logger,
    tmp_path
):

    sample_logger.debug("Hidden debug message")

    content = (tmp_path / "app.log").read_text(
        encoding="utf-8"
    )

    assert "Hidden debug message" not in content


# Test 6: Duplicate handler prevention

def test_duplicate_handlers(
    sample_logger,
    tmp_path
):

    initial_count = len(sample_logger.handlers)

    logger = setup_logger(
        name=sample_logger.name,
        log_dir=tmp_path
    )

    assert len(logger.handlers) == initial_count

    assert logger is sample_logger


# Test 7: Error message logging

def test_error_logging(
    sample_logger,
    tmp_path
):

    sample_logger.error("Sample application error")

    content = (tmp_path / "app.log").read_text(
        encoding="utf-8"
    )

    assert "ERROR" in content

    assert "Sample application error" in content
