import os
import streamlit as st
from google import genai

st.set_page_config(page_title="AI Career & Interview Assistant", page_icon="💼")
st.title("AI Career & Interview Preparation Assistant")
st.write("Compare a resume with a job description and generate role-specific interview practice.")

api_key = st.sidebar.text_input("Gemini API key", type="password",
                                value=os.getenv("GEMINI_API_KEY", ""))
resume = st.text_area("Paste resume text", height=220, placeholder="Paste your resume here...")
job = st.text_area("Paste job description", height=220, placeholder="Paste the target job description here...")
role = st.text_input("Target role (optional)", placeholder="e.g. Junior GenAI Developer")
level = st.selectbox("Experience level", ["Fresher / Entry-level", "0–2 years", "2–5 years", "5+ years"])
task = st.radio("What do you want?", ["Resume analysis & skill gaps", "Interview questions", "Preparation plan"])

def call_gemini(prompt, key):
    client = genai.Client(api_key=key)
    response = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
        contents=prompt
    )
    return response.text or "No response returned."

if st.button("Generate", type="primary"):
    if not api_key:
        st.error("Enter a Gemini API key in the sidebar or set GEMINI_API_KEY.")
    elif not resume.strip() or not job.strip():
        st.warning("Please provide both resume text and job description.")
    else:
        instructions = {
            "Resume analysis & skill gaps": """Compare the resume to the job description. Return:
1) skills clearly evidenced in the resume,
2) required skills not evidenced (do not assume the candidate has them),
3) experience/project alignment,
4) specific, honest improvement suggestions,
5) ATS keyword suggestions that are truthful.
Do not fabricate experience, projects, metrics, or skills.""",
            "Interview questions": """Create 12 role-specific interview questions: 4 fundamentals,
4 practical/project questions, and 4 behavioural questions. Give concise answer frameworks,
not fabricated claims about the candidate. Include follow-up questions.""",
            "Preparation plan": """Create a realistic 14-day preparation plan with daily topics,
hands-on tasks, and a final mock interview checklist. Prioritize gaps visible from the supplied
resume and job description."""
        }
        prompt = f"""You are a careful career coach. Be specific, constructive, and honest.
Target role: {role or 'Infer from job description'}
Experience level: {level}

RESUME:
{resume}

JOB DESCRIPTION:
{job}

TASK:
{instructions[task]}
"""
        with st.spinner("Analyzing..."):
            try:
                st.markdown(call_gemini(prompt, api_key))
            except Exception as exc:
                st.error(f"Gemini request failed: {exc}")
