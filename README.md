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
    ├── test_prompts.py
    ├── test_security.py
    ├── test_exceptions.py
    └── test_response_validator.py
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/prasannamaradana05-a11y/Prompt-Automation-Challenge.git
```

2. Navigate to the project directory:

```bash
cd Prompt-Automation-Challenge
```

3. Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## API Key Configuration

1. Obtain a Google Gemini API key.
2. Create a `.env` file in the project root directory.
3. Add your API key:

```env
GOOGLE_API_KEY=your_gemini_api_key_here
```

**Important:** Never upload your actual API key or `.env` file to GitHub. The `.env.example` file is provided as a configuration template.

## Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal to access the application.

## Run Automated Tests

Run the test suite using Python's built-in unittest framework:

```bash
python -m unittest discover -s tests -v
```

Alternatively, if pytest is installed:

```bash
python -m pytest -v
```

The tests cover:
- Prompt configurations for all three tasks.
- API key validation and security.
- Custom exception handling.
- AI response structure and validation.

## Responsible AI

- AI-generated content should be reviewed by humans before use.
- Medical outputs are intended for informational and analytical purposes only.
- The application does not replace professional medical advice or clinical judgment.
- Sensitive information should not be entered into the application.
- Generated responses may contain inaccuracies and should be independently verified.

## Author

**Prasanna Maradana**

GitHub: [prasannamaradana05-a11y](https://github.com/prasannamaradana05-a11y)