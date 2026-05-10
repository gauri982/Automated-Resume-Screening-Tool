import os
import re
import pandas as pd
import streamlit as st

from PyPDF2 import PdfReader
from docx import Document

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------
# Page Title
# ---------------------------------
st.set_page_config(page_title="Resume Screening Tool")

st.title("📄 Automated Resume Screening Tool")

st.write("Upload resumes and compare them with job description.")


# ---------------------------------
# Extract PDF Text
# ---------------------------------
def extract_pdf_text(pdf_file):

    text = ""

    reader = PdfReader(pdf_file)

    for page in reader.pages:

        extracted = page.extract_text()

        if extracted:
            text += extracted

    return text


# ---------------------------------
# Extract DOCX Text
# ---------------------------------
def extract_docx_text(docx_file):

    text = ""

    doc = Document(docx_file)

    for para in doc.paragraphs:
        text += para.text + " "

    return text


# ---------------------------------
# Clean Text
# ---------------------------------
def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    text = re.sub(r'\s+', ' ', text)

    return text


# ---------------------------------
# Skills List
# ---------------------------------
skills = [
    "python",
    "machine learning",
    "pandas",
    "numpy",
    "sql",
    "data analysis",
    "scikit-learn",
    "api development",
    "excel",
    "tensorflow",
    "flask",
    "git"
]


# ---------------------------------
# Upload Job Description
# ---------------------------------
st.header("Upload Job Description")

job_description = st.text_area(
    "Paste Job Description Here"
)


# ---------------------------------
# Upload Resumes
# ---------------------------------
st.header("Upload Resume Files")

uploaded_files = st.file_uploader(
    "Upload PDF or DOCX resumes",
    type=["pdf", "docx"],
    accept_multiple_files=True
)


# ---------------------------------
# Process Button
# ---------------------------------
if st.button("Screen Resumes"):

    if not job_description:
        st.warning("Please enter job description.")

    elif not uploaded_files:
        st.warning("Please upload resumes.")

    else:

        resume_data = []

        cleaned_jd = clean_text(job_description)

        # ---------------------------------
        # Read Uploaded Resumes
        # ---------------------------------
        for file in uploaded_files:

            text = ""

            if file.name.endswith(".pdf"):
                text = extract_pdf_text(file)

            elif file.name.endswith(".docx"):
                text = extract_docx_text(file)

            cleaned_resume = clean_text(text)

            # ---------------------------------
            # Skill Matching
            # ---------------------------------
            matched_skills = []

            missing_skills = []

            for skill in skills:

                if skill in cleaned_resume:
                    matched_skills.append(skill)

                else:
                    missing_skills.append(skill)

            resume_data.append({
                "Resume_Name": file.name,
                "Resume_Text": cleaned_resume,
                "Matched_Skills": ", ".join(matched_skills),
                "Missing_Skills": ", ".join(missing_skills),
                "Skills_Matched_Count": len(matched_skills)
            })

        # ---------------------------------
        # TF-IDF
        # ---------------------------------
        documents = [cleaned_jd]

        for item in resume_data:
            documents.append(item["Resume_Text"])

        vectorizer = TfidfVectorizer()

        tfidf_matrix = vectorizer.fit_transform(documents)

        # ---------------------------------
        # Similarity Scores
        # ---------------------------------
        job_vector = tfidf_matrix[0]

        scores = []

        for i in range(1, len(documents)):

            similarity = cosine_similarity(
                job_vector,
                tfidf_matrix[i]
            )[0][0]

            score = round(similarity * 100, 2)

            scores.append(score)

        # ---------------------------------
        # Add Scores
        # ---------------------------------
        for i in range(len(resume_data)):

            resume_data[i]["Score"] = scores[i]

            if scores[i] >= 20:
                resume_data[i]["Decision"] = "Shortlisted"

            else:
                resume_data[i]["Decision"] = "Rejected"

        # ---------------------------------
        # DataFrame
        # ---------------------------------
        df = pd.DataFrame(resume_data)

        df = df.sort_values(
            by="Score",
            ascending=False
        )

        # ---------------------------------
        # Display Results
        # ---------------------------------
        st.success("Resume Screening Completed!")

        st.dataframe(df[[
            "Resume_Name",
            "Score",
            "Skills_Matched_Count",
            "Decision"
        ]])

        # ---------------------------------
        # Save CSV
        # ---------------------------------
        os.makedirs("outputs", exist_ok=True)

        output_path = "outputs/ranking_report.csv"

        df.to_csv(output_path, index=False)

        st.success("CSV Report Saved!")

        # ---------------------------------
        # Download Button
        # ---------------------------------
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV Report",
            data=csv,
            file_name="ranking_report.csv",
            mime="text/csv"
        )