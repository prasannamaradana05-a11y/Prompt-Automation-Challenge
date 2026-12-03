
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import TASK_PROMPTS, TASK_REQUIREMENTS
from security import get_api_key, APIKeyError
from response_validator import validate_response
from exceptions import ResponseValidationError

load_dotenv()

st.set_page_config(
    page_title="AI Task Automation Challenge",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI-Powered Task Automation")
st.write(
    "Explore AI automation across low, medium and high-risk domains."
)

# API Key Validation
try:
    api_key = get_api_key()

except APIKeyError as error:
    st.error(str(error))
    st.stop()


# Initialize Gemini Model
@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        timeout=60,
        max_retries=2
    )


try:
    llm = get_model()

except Exception as error:
    st.error("Unable to initialize Gemini.")
    st.caption(type(error).__name__)
    st.stop()


# Cache the reusable analysis prompt chain
@st.cache_resource
def get_analysis_chain():
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert technology analyst. "
            "Provide accurate, balanced and structured answers. "
            "Follow all requested numerical requirements exactly. "
            "Avoid unsupported claims and exaggerated statements. "
            "Use clear Markdown headings. "
            "For medical automation, use the exact headings "
            "'## Advantages' and '## Disadvantages'. "
            "For AI vs Quantum Computing, use the exact headings "
            "'## Low-criticality', '## Medium-criticality', "
            "and '## High-criticality'. "
            "Follow the required numbered-point counts exactly."
        ),
        ("human", "{question}")
    ])

    return prompt | llm


# Task Selection
task = st.selectbox(
    "Choose a challenge task:",
    list(TASK_PROMPTS.keys())
)

st.subheader(task)

st.write("**Evaluation requirements:**")
st.write(TASK_REQUIREMENTS[task])


# Initialize Session State
if "analysis" not in st.session_state:
    st.session_state.analysis = ""

if "analysis_task" not in st.session_state:
    st.session_state.analysis_task = ""


# Generate Analysis
if st.button("Generate Analysis", type="primary"):

    chain = get_analysis_chain()

    try:
        with st.spinner("Gemini is generating your analysis..."):

            response = chain.invoke({
                "question": TASK_PROMPTS[task]
            })

        content = response.content

        if isinstance(content, list):
            content = "\n".join(
                block.get("text", "")
                for block in content
                if isinstance(block, dict)
                and block.get("type") == "text"
            )

        # Validate AI Response
        validate_response(task, content)

        st.session_state.analysis = content
        st.session_state.analysis_task = task

        st.success("Analysis generated and validated successfully!")

    except ResponseValidationError as error:
        st.session_state.analysis = ""
        st.error("The generated response did not meet the required format.")
        st.caption(str(error))

    except Exception as error:
        st.session_state.analysis = ""
        st.error("Unable to generate analysis.")
        st.caption(f"Error: {type(error).__name__}")


# Display and Download Validated Analysis
if st.session_state.analysis:

    st.divider()
    st.subheader(st.session_state.analysis_task)

    st.markdown(st.session_state.analysis)

    st.download_button(
        "Download Analysis",
        data=st.session_state.analysis,
        file_name="automation_analysis.md",
        mime="text/markdown"
    )

    st.info(
        "Review generated content before relying on it. "
        "Medical and other high-impact decisions require "
        "qualified human oversight."
    )
