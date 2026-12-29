import streamlit as st
from pypdf import PdfReader

from matcher import compare_skills, similarity

st.title("Resume and Job Description Matcher")
pdf = st.file_uploader("Upload your resume (PDF)", type="pdf")
job = st.text_area("Paste the job description", height=250)

if st.button("Match"):
    if not pdf or not job.strip():
        st.warning("Please add both a resume and a job description.")
        st.stop()
    resume = " ".join(page.extract_text() or "" for page in PdfReader(pdf).pages)
    if not resume.strip():
        st.error("No text found. Is the PDF a scanned image?")
        st.stop()

    matched, missing = compare_skills(resume, job)
    st.metric("Text similarity", f"{max(similarity(resume, job), 0):.0%}")
    if matched or missing:
        st.metric("Skills covered", f"{len(matched)} of {len(matched) + len(missing)}")
    else:
        st.info("No skills from the list were found in the job description.")
    st.write("**Matched:**", ", ".join(matched) or "none")
    st.write("**Missing:**", ", ".join(missing) or "none")
