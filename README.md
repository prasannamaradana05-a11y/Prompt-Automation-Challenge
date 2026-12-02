# AI-Powered Task Automation Challenge

A Gemini-powered Streamlit application that explores the feasibility, benefits, risks, limitations, and safeguards of automating tasks across different criticality levels.

## Features

- **E-commerce Automation:** Evaluates AI automation for medium-criticality tasks, including benefits, risks, mitigation strategies, and practical examples.
- **Medical Automation:** Examines AI applications in healthcare, including advantages, disadvantages, patient privacy, and clinician supervision.
- **AI vs Quantum Computing:** Compares AI and Quantum Computing across low, medium, and high-criticality tasks.
- **Structured AI Responses:** Uses task-specific prompts to generate organized and consistent analysis.
- **Response Validation:** Checks generated responses against task-specific formatting and content requirements.
- **Download Reports:** Allows users to download generated analysis as Markdown files.
- **Secure API Key Handling:** Validates API key configuration and prevents placeholder keys from being used.
- **Error Handling:** Handles API key errors, model initialization failures, and response validation errors.
- **Automated Testing:** Includes unit tests for prompts, security, exceptions, and response validation.

## Technology Stack

- Python
- Streamlit
- LangChain
- Google Gemini API
- python-dotenv
- unittest

## Project Structure

```text
Prompt-Automation-Challenge/
│
├── app.py
├── main.py
├── prompts.py
├── security.py
├── exceptions.py
├── response_validator.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
└── tests/
    ├── test_prom