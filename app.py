import streamlit as st
from pypdf import PdfReader
from groq import Groq
from dotenv import load_dotenv
import os


load_dotenv()

# Configure page
st.set_page_config(
    page_title="CareerMatcher AI",
    page_icon="🎯",
    layout="centered"
)


client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Header
st.title("🎯 CareerMatcher AI")

st.caption(
    "AI-Powered Resume Analysis & Job Matching"
)

st.divider()

st.markdown("""
Upload your resume and compare it with any job description.

### You'll get:
- Match Score
- Strengths Analysis
- Missing Skills
- Improvement Suggestions
""")


uploaded_file = st.file_uploader(
    "📄 Upload Resume (PDF)",
    type=["pdf"]
)


job_description = st.text_area(
    "💼 Paste Job Description",
    height=200
)


if st.button("🚀 Analyze Resume"):

    if uploaded_file is None:
        st.error("Please upload your resume.")
        st.stop()

    if not job_description.strip():
        st.error("Please paste a job description.")
        st.stop()

    # Read PDF
    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text + "\n"

    # AI Prompt
    prompt = f"""
You are a professional AI career advisor.

Analyze the resume against the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Return your answer in the following format:

# Match Score
Give a percentage from 0 to 100.

# Strengths
List the strongest matching qualifications.

# Missing Skills
List important missing skills.

# Recommendations
Provide specific suggestions to improve the resume.

Keep the response professional and easy to read.
"""

    with st.spinner("Analyzing Resume..."):

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

    result = response.choices[0].message.content

    st.success("Analysis Complete!")

    st.subheader("📊 Results")

    st.markdown(result)

st.divider()

