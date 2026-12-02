
import os


class APIKeyError(ValueError):
    """Raised when the Gemini API key is missing or invalid."""


def get_api_key(environ=None):
    """Retrieve and validate the Gemini API key."""

    environment = os.environ if environ is None else environ
    api_key = environment.get("GOOGLE_API_KEY", "")

    if not isinstance(api_key, str) or not api_key.strip():
        raise APIKeyError(
            "Gemini API key is missing. Configure GOOGLE_API_KEY."
        )

    api_key = api_key.strip()

    if api_key.lower() in {
        "your_gemini_api_key_here",
        "your_api_key",
        "your_api_key_here",
        "placeholder"
    }:
        raise APIKeyError(
            "Gemini API key contains a placeholder value."
        )

    return api_key
