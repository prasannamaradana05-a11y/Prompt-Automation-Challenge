
class PromptAutomationError(Exception):
    """Base exception for the application."""


class ModelInitializationError(PromptAutomationError):
    """Raised when the Gemini model cannot be initialized."""


class ModelRequestError(PromptAutomationError):
    """Raised when a Gemini model request fails."""


class ResponseValidationError(PromptAutomationError):
    """Raised when the AI response is invalid or empty."""
