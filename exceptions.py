
class PromptAutomationError(Exception):
    """Base exception for the application."""


class ModelInitializationError(PromptAutomationError):
    """Raised when the Gemini model cannot be initialized."""


class ResponseValidationError(PromptAutomationError):
    """Raised when the AI response is invalid or empty."""
