
import os
import streamlit as st
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

from prompts import TASK_PROMPTS, TASK_REQUIREMENTS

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

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Gemini API key not found. Check your .env file.")
    st.stop()


@st.cache_resource
def get_model():
    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key,
        temperature=0,
        timeout=60,
        max_retries=2
    )


try:
    llm = get_model()
except Exception as e:
    st.error("Unable to initialize Gemini.")
    st.caption(type(e).__name__)
    st.stop()


task = st.selectbox(
    "Choose a challenge task:",
    list(TASK_PROMPTS.keys())
)

st.subheader(task)

st.write("**Evaluation requirements:**")
st.write(TASK_REQUIREMENTS[task])

if "analysis" not in st.session_state:
    st.session_state.analysis = ""

if st.button("Generate Analysis", type="primary"):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "You are an expert technology analyst. "
            "Provide accurate, balanced and structured answers. "
            "Follow all requested numerical requirements exactly. "
            "Avoid unsupported claims and exaggerated statements."
        ),
        ("human", "{question}")
    ])

    chain = prompt | llm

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

        if not isinstance(content, str) or not content.strip():
            raise ValueError("Empty response received.")

        st.session_state.analysis = content
        st.session_state.analysis_task = task

        st.success("Analysis generated successfully!")

    except Exception as e:
        st.error("Unable to generate analysis.")
        st.caption(f"Error: {type(e).__name__}")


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
