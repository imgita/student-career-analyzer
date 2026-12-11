
class CareerAnalyzerError(Exception):
    """Base exception for Student Career Analyzer."""
    pass


class StudentInputError(CareerAnalyzerError, ValueError):
    """Raised when student input is invalid."""
    pass


class LLMServiceError(CareerAnalyzerError):
    """Raised when the LLM service fails."""
    pass


class LLMAuthenticationError(LLMServiceError):
    """Raised when API authentication fails."""
    pass


class LLMRateLimitError(LLMServiceError):
    """Raised when API usage limits are exceeded."""
    pass


class LLMConnectionError(LLMServiceError):
    """Raised when the LLM connection fails."""
    pass


class LLMTimeoutError(LLMServiceError):
    """Raised when the LLM request times out."""
    pass


class OutputValidationError(CareerAnalyzerError, ValueError):
    """Raised when generated assessment data is invalid."""
    pass


class ReportGenerationError(CareerAnalyzerError):
    """Raised when report generation fails."""
    pass
