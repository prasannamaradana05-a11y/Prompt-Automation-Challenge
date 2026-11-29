
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

# Load API key
load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found. Check your .env file.")

# Connect to Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash",
    google_api_key=api_key,
    temperature=0,
    timeout=60,
    max_retries=2
)

# Send a test prompt
response = llm.invoke("Hello Gemini! Introduce yourself in one sentence.")

print("Gemini Response:")
print(response.content)
