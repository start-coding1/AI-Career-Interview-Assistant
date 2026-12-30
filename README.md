# AI Career & Interview Preparation Assistant

Streamlit app for resume/job-description comparison, evidence-based skill-gap analysis, interview question generation, and a preparation plan.

## Run
```bash
python -m venv .venv
pip install -r requirements.txt
# set GEMINI_API_KEY as an environment variable
streamlit run app.py
```

Paste resume text and a job description. The app deliberately tells the model not to invent skills, experience, or achievements. Treat generated feedback as a draft and verify it before using it.
