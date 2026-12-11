
import time
import groq

from pydantic import ValidationError
from langchain_core.exceptions import OutputParserException

from config.settings import (
    MAX_LLM_ATTEMPTS,
    LLM_RETRY_DELAY
)

from utils.logger import setup_logger

from utils.exceptions import (
    LLMServiceError,
    LLMAuthenticationError,
    LLMRateLimitError,
    LLMConnectionError,
    LLMTimeoutError,
    OutputValidationError
)


logger = setup_logger()


def invoke_with_retry(
    chain,
    inputs,
    operation_name,
    max_attempts=MAX_LLM_ATTEMPTS,
    base_delay=LLM_RETRY_DELAY
):

    if max_attempts < 1:
        raise ValueError(
            "Maximum attempts must be at least 1."
        )

    if base_delay < 0:
        raise ValueError(
            "Retry delay cannot be negative."
        )

    for attempt in range(1, max_attempts + 1):

        try:

            logger.info(
                "%s started | Attempt %s/%s",
                operation_name,
                attempt,
                max_attempts
            )

            response = chain.invoke(inputs)

            logger.info(
                "%s completed successfully",
                operation_name
            )

            return response

        except groq.AuthenticationError as e:

            logger.error(
                "%s authentication failed",
                operation_name
            )

            raise LLMAuthenticationError(
                "AI service authentication failed."
            ) from e

        except groq.RateLimitError as e:

            error = LLMRateLimitError(
                "AI service usage limit reached."
            )

            original_error = e

        except groq.APITimeoutError as e:

            error = LLMTimeoutError(
                "AI service response timed out."
            )

            original_error = e

        except groq.APIConnectionError as e:

            error = LLMConnectionError(
                "Unable to connect to the AI service."
            )

            original_error = e

        except (
            ValidationError,
            OutputParserException
        ) as e:

            error = OutputValidationError(
                "AI generated an invalid response."
            )

            original_error = e

        except groq.BadRequestError as e:

            if "tool_use_failed" in str(e):

                error = OutputValidationError(
                    "AI generated invalid structured output."
                )

                original_error = e

            else:

                logger.error(
                    "%s invalid API request",
                    operation_name
                )

                raise LLMServiceError(
                    "Invalid AI service request."
                ) from e

        except groq.InternalServerError as e:

            error = LLMServiceError(
                "AI service temporarily unavailable."
            )

            original_error = e

        except groq.APIError as e:

            logger.error(
                "%s API request failed",
                operation_name
            )

            raise LLMServiceError(
                "AI service request failed."
            ) from e

        # Retry handling

        logger.warning(
            "%s failed | Attempt %s/%s | %s",
            operation_name,
            attempt,
            max_attempts,
            type(error).__name__
        )

        if attempt == max_attempts:

            logger.error(
                "%s failed after %s attempts",
                operation_name,
                max_attempts
            )

            raise error from original_error

        delay = base_delay * (2 ** (attempt - 1))

        logger.info(
            "Retrying %s after %s seconds",
            operation_name,
            delay
        )

        time.sleep(delay)
