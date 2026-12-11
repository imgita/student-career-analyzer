
import pytest
import groq
import httpx

from unittest.mock import Mock, patch

from utils.llm_handler import invoke_with_retry

from utils.exceptions import (
    LLMAuthenticationError,
    LLMConnectionError,
    LLMTimeoutError,
    LLMRateLimitError,
    OutputValidationError
)

from langchain_core.exceptions import OutputParserException


# Test 1: Successful LLM response

def test_successful_invocation():

    chain = Mock()

    chain.invoke.return_value = "Successful response"

    result = invoke_with_retry(
        chain,
        {"input": "Sample input"},
        "Test Operation"
    )

    assert result == "Successful response"

    assert chain.invoke.call_count == 1


# Test 2: Retry after temporary failure

def test_retry_success():

    chain = Mock()

    chain.invoke.side_effect = [
        OutputParserException("Invalid output"),
        "Successful response"
    ]

    with patch("utils.llm_handler.time.sleep"):

        result = invoke_with_retry(
            chain,
            {},
            "Test Operation"
        )

    assert result == "Successful response"

    assert chain.invoke.call_count == 2


# Test 3: All attempts fail

def test_retry_exhausted():

    chain = Mock()

    chain.invoke.side_effect = OutputParserException(
        "Invalid output"
    )

    with patch("utils.llm_handler.time.sleep"):

        with pytest.raises(OutputValidationError):

            invoke_with_retry(
                chain,
                {},
                "Test Operation"
            )

    assert chain.invoke.call_count == 3


# Test 4: Authentication failure

def test_authentication_error():

    chain = Mock()

    response = httpx.Response(
        status_code=401,
        request=httpx.Request(
            "POST",
            "https://example.com"
        )
    )

    chain.invoke.side_effect = groq.AuthenticationError(
        "Invalid API key",
        response=response,
        body=None
    )

    with pytest.raises(LLMAuthenticationError):

        invoke_with_retry(
            chain,
            {},
            "Test Operation"
        )

    assert chain.invoke.call_count == 1


# Test 5: Connection failure

def test_connection_error():

    chain = Mock()

    chain.invoke.side_effect = groq.APIConnectionError(
        request=httpx.Request(
            "POST",
            "https://example.com"
        )
    )

    with patch("utils.llm_handler.time.sleep"):

        with pytest.raises(LLMConnectionError):

            invoke_with_retry(
                chain,
                {},
                "Test Operation"
            )

    assert chain.invoke.call_count == 3


# Test 6: Timeout failure

def test_timeout_error():

    chain = Mock()

    chain.invoke.side_effect = groq.APITimeoutError(
        request=httpx.Request(
            "POST",
            "https://example.com"
        )
    )

    with patch("utils.llm_handler.time.sleep"):

        with pytest.raises(LLMTimeoutError):

            invoke_with_retry(
                chain,
                {},
                "Test Operation"
            )

    assert chain.invoke.call_count == 3


# Test 7: Rate limit failure

def test_rate_limit_error():

    chain = Mock()

    response = httpx.Response(
        status_code=429,
        request=httpx.Request(
            "POST",
            "https://example.com"
        )
    )

    chain.invoke.side_effect = groq.RateLimitError(
        "Rate limit exceeded",
        response=response,
        body=None
    )

    with patch("utils.llm_handler.time.sleep"):

        with pytest.raises(LLMRateLimitError):

            invoke_with_retry(
                chain,
                {},
                "Test Operation"
            )

    assert chain.invoke.call_count == 3


# Test 8: Exponential backoff

def test_exponential_backoff():

    chain = Mock()

    chain.invoke.side_effect = OutputParserException(
        "Invalid output"
    )

    with patch(
        "utils.llm_handler.time.sleep"
    ) as mock_sleep:

        with pytest.raises(OutputValidationError):

            invoke_with_retry(
                chain,
                {},
                "Test Operation",
                max_attempts=3,
                base_delay=1
            )

    delays = [
        call.args[0]
        for call in mock_sleep.call_args_list
    ]

    assert delays == [1, 2]
