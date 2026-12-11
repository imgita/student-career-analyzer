
import pytest

from utils.exceptions import (
    CareerAnalyzerError,
    StudentInputError,
    LLMServiceError,
    LLMAuthenticationError,
    LLMRateLimitError,
    LLMConnectionError,
    LLMTimeoutError,
    OutputValidationError,
    ReportGenerationError
)


# Test 1: Base exception

def test_base_exception():

    with pytest.raises(CareerAnalyzerError):

        raise CareerAnalyzerError(
            "Application error"
        )


# Test 2: Student input exception

def test_student_input_error():

    with pytest.raises(StudentInputError):

        raise StudentInputError(
            "Invalid student profile"
        )


# Test 3: LLM service exception

def test_llm_service_error():

    with pytest.raises(LLMServiceError):

        raise LLMServiceError(
            "LLM service unavailable"
        )


# Test 4: LLM exception inheritance

@pytest.mark.parametrize(
    "error_class",
    [
        LLMAuthenticationError,
        LLMRateLimitError,
        LLMConnectionError,
        LLMTimeoutError
    ]
)
def test_llm_exception_inheritance(error_class):

    with pytest.raises(LLMServiceError):

        raise error_class("Sample LLM error")


# Test 5: Output validation exception

def test_output_validation_error():

    with pytest.raises(OutputValidationError):

        raise OutputValidationError(
            "Invalid structured output"
        )


# Test 6: Report generation exception

def test_report_generation_error():

    with pytest.raises(ReportGenerationError):

        raise ReportGenerationError(
            "Unable to generate report"
        )


# Test 7: Parent exception handling

def test_parent_exception_handling():

    with pytest.raises(CareerAnalyzerError):

        raise LLMRateLimitError(
            "API limit exceeded"
        )


# Test 8: Exception message

def test_exception_message():

    error = StudentInputError(
        "Student profile is empty"
    )

    assert str(error) == "Student profile is empty"


# Test 9: Existing ValueError compatibility

@pytest.mark.parametrize(
    "error_class",
    [
        StudentInputError,
        OutputValidationError
    ]
)
def test_value_error_compatibility(error_class):

    with pytest.raises(ValueError):

        raise error_class("Validation error")
