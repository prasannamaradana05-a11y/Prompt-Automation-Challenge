import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite",
    google_api_key=api_key,
    timeout=60,
    max_retries=2
)

try:
    response = llm.invoke(
        "Hello Gemini! Introduce yourself in one sentence."
    )
    print("Gemini Response:")
    print(response.content)

except Exception as error:
    print("Gemini request failed.")
    print(f"Error type: {type(error).__name__}")
