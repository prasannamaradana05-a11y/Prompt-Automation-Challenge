
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

st.set_page_config(
    page_title="AI Task Automation Challenge",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Powered Task Automation")
st.write(
    "Explore the feasibility, benefits, risks and future of "
    "AI automation across different criticality levels."
)

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()

try:
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0,
        timeout=60,
        max_retries=2
    )
except Exception as e:
    st.error("Model initialization failed.")
    st.caption(f"Error: {type(e).__name__}")
    st.stop()

prompts = {
    "Task 1 - E-commerce Automation": """
    Analyze whether AI can automate medium-criticality e-commerce tasks.

    Include:
    1. Introduction and feasibility assessment.
    2. Benefits of AI automation.
    3. Major risks and challenges.
    4. Practical risk mitigation strategies.
    5. At least three real-world examples.
    6. A clear conclusion.

    Discuss customer support, inventory management, dynamic pricing
    and personalized recommendations.

    Explain human oversight, data privacy, security and reliability.
    Use realistic examples. Avoid unsupported statistics.
    Present the answer using clear headings and bullet points.
    """,

    "Task 2 - Medical Automation": """
    Analyze whether AI can safely automate high-criticality medical tasks.

    Structure your answer as follows:

    1. Introduction and feasibility.
    2. Exactly FIVE advantages of AI in healthcare.
    3. Exactly FIVE disadvantages of AI in healthcare.
    4. Major risks and their mitigation strategies.
    5. Practical medical examples.
    6. Conclusion.

    Discuss diagnostic assistance, patient monitoring, medical imaging,
    medication safety and administrative automation.

    Emphasize patient privacy, cybersecurity, algorithmic bias,
    reliability and accountability.

    AI must support qualified medical professionals, not independently
    make critical diagnoses, prescribe treatments or perform high-risk
    procedures without appropriate human authorization.

    Clearly explain clinician supervision and human approval.
    Use accurate information and clear bullet points.
    """,

    "Task 3 - AI vs Quantum Computing": """
    Compare Artificial Intelligence (AI) and Quantum Computing (QC)
    for low, medium and high-criticality tasks.

    Divide the answer into THREE sections:

    A. Low-criticality tasks
    B. Medium-criticality tasks
    C. High-criticality tasks

    For EACH section, provide EXACTLY FIVE comparison points
    comparing AI and Quantum Computing.

    Also explain for each criticality level:
    1. Current capabilities.
    2. Limitations.
    3. Risks.
    4. Future scope.

    Discuss practical examples such as chatbots, recommendations,
    logistics optimization, financial modelling, medical research
    and cybersecurity.

    IMPORTANT TECHNICAL REQUIREMENTS:
    - Do not claim quantum computers test every possible answer
      simultaneously or always provide faster solutions.
    - Explain that current quantum computers have hardware and
      error-correction limitations.
    - Distinguish established AI applications from experimental
      quantum computing applications.
    - Explain that quantum computing is not a replacement for AI.
    - Discuss hybrid classical-quantum computing where relevant.

    End with a clear comparison and conclusion.
    Use technically accurate language and structured headings.
    """
}

task = st.selectbox(
    "Choose a challenge task:",
    list(prompts.keys())
)

if "analysis" not in st.session_state:
    st.session_state.analysis = ""

if "analysis_task" not in st.session_state:
    st.session_state.analysis_task = ""

if st.button("Generate Analysis", type="primary"):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert technology analyst. "
            "Provide accurate, balanced, well-structured "
            "and easy-to-understand answers."
        ),
        ("human", "{question}")
    ])

    chain = prompt | llm

    try:
        with st.spinner("Gemini is generating your analysis..."):
            response = chain.invoke({
                "question": prompts[task]
            })

        content = response.content

        if isinstance(content, list):
            content = "\n".join(
                block.get("text", "")
                for block in content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )

        if not isinstance(content, str) or not content.strip():
            raise ValueError("The model returned an empty response.")

        st.session_state.analysis = content
        st.session_state.analysis_task = task

        st.success("Analysis generated successfully!")

    except Exception as e:
        st.error("Unable to generate the analysis.")
        st.warning("Please try again after some time.")
        st.caption(f"Error: {type(e).__name__}")

if st.session_state.analysis:

    st.divider()
    st.subheader(st.session_state.analysis_task)

    st.markdown(st.session_state.analysis)

    st.download_button(
        label="Download Analysis",
        data=st.session_state.analysis,
        file_name="automation_analysis.md",
        mime="text/markdown"
    )
