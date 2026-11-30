
# AI Task Automation Challenge Lab

A Gemini-powered Streamlit application that explores the feasibility, benefits, risks, and safeguards of automating tasks across different criticality levels.

## Features

- **E-commerce Automation:** Evaluates AI automation for medium-criticality tasks.
- **Medical Automation:** Examines the benefits, limitations, risks, and safety requirements of AI in healthcare.
- **AI vs Quantum Computing:** Compares both technologies across low, medium, and high-criticality tasks.
- **Structured AI Responses:** Uses task-specific prompts to guide consistent analysis.
- **Download Reports:** Export generated analysis as Markdown files.
- **Error Handling:** Handles missing API keys, model initialization failures, and generation errors.
- **Automated Tests:** Includes unit tests for prompt configuration.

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
├── requirements.txt
├── README.md
├── .gitignore
│
└── tests/
    └── test_prompts.py
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/prasannamaradana05-a11y/Prompt-Automation-Challenge.git
cd Prompt-Automation-Challenge
```

### 2. Create and activate a virtual environment

Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Never upload your actual API key to GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

## Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

## Responsible AI Considerations

- Human oversight for high-impact decisions.
- Data privacy and secure API-key management.
- Monitoring and validation of AI-generated outputs.
- Appropriate safeguards for medical and financial applications.
- Clear limitations on autonomous decision-making.

## Disclaimer

This project is an educational demonstration. AI-generated outputs should be reviewed by qualified humans, particularly in medical and other high-impact domains.

## Author

**Prasanna Maradana**

GitHub: [prasannamaradana05-a11y](https://github.com/prasannamaradana05-a11y)
