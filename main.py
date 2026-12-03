
import sys

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from security import get_api_key, APIKeyError
from exceptions import (
    ModelInitializationError,
    ModelRequestError
)


def main():
    load_dotenv()

    try:
        api_key = get_api_key()
    except APIKeyError as error:
        print(f"Configuration Error: {error}")
        return 1

    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-3.5-flash-lite",
            google_api_key=api_key,
            timeout=60,
            max_retries=2
        )
    except Exception as error:
        raise ModelInitializationError(
            "Unable to initialize Gemini model."
        ) from error

    try:
        response = llm.invoke(
            "Hello Gemini! Introduce yourself in one sentence."
        )

        content = response.content

        if isinstance(content, list):
            text_parts = []

            for block in content:
                if isinstance(block, dict) and block.get("type") == "text":
                    text_parts.append(block.get("text", ""))

            content = "\n".join(text_parts)

        print("\nGemini Response:")
        print(content)

    except Exception as error:
        raise ModelRequestError(
            "Gemini request failed. Check your connection and API configuration."
        ) from error

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())

    except ModelInitializationError as error:
        print(f"Initialization Error: {error}")
        sys.exit(1)

    except ModelRequestError as error:
        print(f"Request Error: {error}")
        sys.exit(1)
