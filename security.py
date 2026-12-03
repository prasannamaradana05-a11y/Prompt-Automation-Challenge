
import os
import re


class APIKeyError(ValueError):
    """Raised when the Gemini API key is missing or invalid."""


PLACEHOLDER_VALUES = {
    "your_gemini_api_key_here",
    "your_api_key",
    "your_api_key_here",
    "placeholder",
    "changeme",
    "change_me",
    "replace_me",
    "insert_api_key",
    "api_key_here",
    "xxx",
    "xxxx",
}


def is_placeholder(api_key):
    """Check whether an API key contains a common placeholder value."""

    normalized = api_key.strip().lower()

    if normalized in PLACEHOLDER_VALUES:
        return True

    placeholder_patterns = [
        r"^your[_-].*",
        r"^replace[_-].*",
        r"^insert[_-].*",
        r"^<.*>$",
        r"^placeholder.*",
        r"^example[_-].*",
    ]

    return any(
        re.fullmatch(pattern, normalized)
        for pattern in placeholder_patterns
    )


def get_api_key(environ=None):
    """Retrieve and validate the Gemini API key securely."""

    environment = os.environ if environ is None else environ
    api_key = environment.get("GOOGLE_API_KEY", "")

    if not isinstance(api_key, str) or not api_key.strip():
        raise APIKeyError(
            "Gemini API key is missing. Configure GOOGLE_API_KEY."
        )

    api_key = api_key.strip()

    if is_placeholder(api_key):
        raise APIKeyError(
            "Gemini API key contains a placeholder value. "
            "Configure a valid API key."
        )

    return api_key
