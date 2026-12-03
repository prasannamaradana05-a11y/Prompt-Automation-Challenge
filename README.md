# AI-Powered Task Automation Challenge

A Gemini-powered Streamlit application that evaluates the feasibility, benefits, limitations, risks, and safeguards of AI-driven task automation across different criticality levels.

The project demonstrates structured prompt engineering, response validation, secure API key management, exception handling, and automated testing.

## Features

- **E-commerce Automation:** Evaluates AI automation for medium-criticality tasks, including benefits, disadvantages, risks, mitigation strategies, and practical examples.
- **Medical Automation:** Examines AI applications in healthcare, including exactly five advantages, five disadvantages, risks, patient privacy, and human oversight.
- **AI vs Quantum Computing:** Compares AI and Quantum Computing across low, medium, and high-criticality tasks.
- **Structured Prompt Engineering:** Uses task-specific prompts to generate organized and consistent AI responses.
- **Response Validation:** Checks required sections, numbered points, risk mitigations, examples, and task-specific response requirements.
- **Edge-Case Validation:** Detects missing sections, incorrect numbering, incomplete risk mitigations, invalid inputs, and unsupported tasks.
- **Download Reports:** Allows users to download generated analysis as Markdown files.
- **Secure API Key Handling:** Validates API key configuration and rejects missing, empty, or placeholder API keys.
- **Exception Handling:** Uses custom exceptions for API key errors, model initialization failures, request failures, and response validation failures.
- **Automated Testing:** Includes unit tests for prompts, security, exceptions, and response validation.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive user interface |
| LangChain | AI model integration |
| Google Gemini API | AI-powered response generation |
| python-dotenv | Environment variable management |
| unittest | Unit test framework |
| pytest | Automated test execution |

## Project Structure

```text
Prompt-Automation-Challenge/
|
|-- app.py
|-- main.py
|-- prompts.py
|-- security.py
|-- exceptions.py
|-- response_validator.py
|-- requirements.txt
|-- README.md
|-- .gitignore
|-- .env.example
|
|-- tests/
    |-- test_prompts.py
    |-- test_security.py
    |-- test_exceptions.py
    |-- test_response_validator.py
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/prasannamaradana05-a11y/Prompt-Automation-Challenge.git
```

### 2. Navigate to the project directory

```bash
cd Prompt-Automation-Challenge
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it using Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## API Key Configuration

The application uses the Google Gemini API for AI-powered response generation.

1. Obtain an API key from Google AI Studio.
2. Create a `.env` file in the project root directory.
3. Add your API key using the following format:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

4. Replace the example value with your actual API key.

### Security Precautions

- Never commit your actual API key to GitHub.
- Keep `.env` excluded through `.gitignore`.
- Use `.env.example` only as a configuration template.
- Configure environment variables securely when deploying.
- Never expose API keys in application output or logs.

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the application.

The application uses the `gemini-3.5-flash-lite` model through LangChain.

## Automated Testing

Run all automated tests using pytest:

```bash
python -m pytest -v
```

Alternatively, use Python's built-in unittest framework:

```bash
python -m unittest discover -s tests -v
```

### Testing Coverage

The test suite checks:

- Task-specific prompt configurations.
- Required response sections and numbered items.
- Exact advantage and disadvantage counts.
- Risk-specific mitigation requirements.
- Missing sections and incomplete responses.
- Incorrect or duplicate numbering.
- Invalid input and unsupported task handling.
- API key validation and placeholder rejection.
- Custom exception behavior.

**Latest recorded pytest result:** 43 tests passed, with 20 subtests passed and 0 failures.

## Response Validation and Reliability

Generated AI responses are checked before being accepted.

Validation includes:

- Required section detection.
- Sequential numbering checks.
- Exact count validation for task-specific requirements.
- Individual risk mitigation checks for e-commerce responses.
- Missing section and missing example detection.
- Invalid input and unsupported task rejection.

These checks improve response consistency and structural correctness but do not guarantee factual accuracy. AI-generated information should still be reviewed.

## Responsible AI and Safety

- AI-generated content should be reviewed by humans before use.
- Medical outputs are intended for informational and analytical purposes only.
- The application does not replace professional medical advice or clinical judgment.
- Sensitive personal information should not be entered into the application.
- Generated responses may contain inaccuracies and must be independently verified.
- High-impact decisions require appropriate qualified human oversight.

## Future Improvements

- Add more comprehensive integration and end-to-end testing.
- Improve semantic and factual quality checks for generated responses.
- Explore deployment and further performance optimization.
- Improve monitoring and diagnostics for API failures.

## Author

**Prasanna Maradana**

GitHub: https://github.com/prasannamaradana05-a11y