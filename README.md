
# AI-Powered Task Automation

## Project Overview
This project explores how Artificial Intelligence (AI) can automate tasks across different criticality levels using Google's Gemini LLM and LangChain.

It provides an interactive Streamlit application that generates structured analysis for three challenges.

## Challenge Tasks

### Task 1: E-commerce Automation
Analyzes the feasibility of automating medium-criticality e-commerce tasks, including benefits, risks, mitigation strategies and practical examples.

### Task 2: Medical Automation
Examines the safety of AI in high-criticality medical tasks, including five advantages, five disadvantages, risks and mitigation strategies. It emphasizes clinician supervision and patient privacy.

### Task 3: AI vs Quantum Computing
Compares AI and Quantum Computing across low, medium and high-criticality tasks, including current capabilities, limitations, risks and future scope.

## Technologies Used
- Python
- Streamlit
- Google Gemini API
- LangChain
- Python Dotenv

## Features
- Interactive task selection
- Gemini-powered analysis generation
- Structured Markdown responses
- Error handling
- Downloadable analysis reports
- Secure API key configuration using environment variables

## Installation and Setup

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Navigate to the project directory:

   cd Prompt-Automation-Challenge

3. Create a virtual environment:

   python -m venv venv

4. Activate the environment on Windows:

   venv\Scripts\activate

5. Install dependencies:

   pip install -r requirements.txt

6. Create a `.env` file in the project directory and add:

   GOOGLE_API_KEY=your_gemini_api_key

7. Run the application:

   streamlit run app.py

## Security
- API keys are stored in environment variables.
- The `.env` file must not be committed to GitHub.
- Medical AI is treated as decision support, requiring qualified human oversight for critical decisions.

## Conclusion
This project demonstrates the potential of AI-powered automation while highlighting the importance of reliability, safety, privacy and human supervision.
