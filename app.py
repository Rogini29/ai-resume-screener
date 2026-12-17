import streamlit as st
from pypdf import PdfReader
import docx

st.title("AI Resume Screener")
st.write("Upload your Resume and paste the Job Description to check your match score!")

job_desc = st.text_area("Paste Job Description (JD) here:", height=150)
resume = st.file_uploader("Upload your Resume", type=["pdf", "docx"])

def extract_text(file):
    text = ""
    if file.name.endswith(".pdf"):
        reader = PdfReader(file)
        for page in reader.pages:
            text += page.extract_text() or ""
    elif file.name.endswith(".docx"):
        doc = docx.Document(file)
        for para in doc.paragraphs:
            text += para.text + "\n"
    return text

if st.button("Analyze Resume"):
    if resume and job_desc:
        resume_text = extract_text(resume).lower()
        clean_jd = "".join(c if c.isalnum() or c.isspace() else " " for c in job_desc.lower())
        jd_words = list(set(w for w in clean_jd.split() if len(w) > 3))
        
        matched = [w for w in jd_words if w in resume_text]
        missing = [w for w in jd_words if w not in resume_text]
        
        score = min(100, int((len(matched) / max(1, len(jd_words))) * 100))
        
        st.success(f"Resume Match Score: {score}%")
        st.write("✅ **Matched Keywords:**", ", ".join(matched[:15]) if matched else "None")
        st.write("❌ **Missing Keywords (Add these to improve score):**", ", ".join(missing[:15]) if missing else "None")
        
        with st.expander("View Extracted Resume Text"):
            st.write(resume_text)
    else:
        st.warning("Please upload a Resume AND paste a Job Description first!")