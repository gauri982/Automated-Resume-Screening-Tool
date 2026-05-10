import os
import re
import pandas as pd
from PyPDF2 import PdfReader
from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# ---------------------------------
# Extract text from PDF
# ---------------------------------
def extract_pdf_text(pdf_path):

    text = ""

    try:
        reader = PdfReader(pdf_path)

        for page in reader.pages:

            extracted = page.extract_text()

            if extracted:
                text += extracted

    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")

    return text


# ---------------------------------
# Extract text from DOCX
# ---------------------------------
def extract_docx_text(docx_path):

    text = ""

    try:
        doc = Document(docx_path)

        for para in doc.paragraphs:
            text += para.text + " "

    except Exception as e:
        print(f"Error reading DOCX {docx_path}: {e}")

    return text


# ---------------------------------
# Clean text
# ---------------------------------
def clean_text(text):

    text = text.lower()

    text = re.sub(r'[^a-zA-Z0-9\s]', '', text)

    text = re.sub(r'\s+', ' ', text)

    return text


# ---------------------------------
# Load Job Description
# ---------------------------------
with open("data/job_description.txt", "r", encoding="utf-8") as f:
    job_description = f.read()

job_description = clean_text(job_description)


# ---------------------------------
# Load Required Skills
# ---------------------------------
with open("data/skills.txt", "r", encoding="utf-8") as f:

    skills = [line.strip().lower() for line in f.readlines()]


# ---------------------------------
# Read Resume Files
# ---------------------------------
resume_folder = "resumes"

resume_data = []

for file in os.listdir(resume_folder):

    # Ignore temporary Word files
    if file.startswith("~$"):
        continue

    file_path = os.path.join(resume_folder, file)

    text = ""

    if file.endswith(".pdf"):

        text = extract_pdf_text(file_path)

    elif file.endswith(".docx"):

        text = extract_docx_text(file_path)

    else:
        continue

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
        "Resume_Name": file,
        "Resume_Text": cleaned_resume,
        "Matched_Skills": ", ".join(matched_skills),
        "Missing_Skills": ", ".join(missing_skills),
        "Skills_Matched_Count": len(matched_skills)
    })


# ---------------------------------
# TF-IDF Vectorization
# ---------------------------------
documents = [job_description]

for item in resume_data:
    documents.append(item["Resume_Text"])

vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(documents)


# ---------------------------------
# Calculate Similarity Scores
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
# Add Scores and Decisions
# ---------------------------------
for i in range(len(resume_data)):

    resume_data[i]["Score"] = scores[i]

    # Shortlist threshold
    if scores[i] >= 20:
        resume_data[i]["Decision"] = "Shortlisted"

    else:
        resume_data[i]["Decision"] = "Rejected"


# ---------------------------------
# Create DataFrame
# ---------------------------------
df = pd.DataFrame(resume_data)

# Sort by score
df = df.sort_values(by="Score", ascending=False)


# ---------------------------------
# Create outputs folder
# ---------------------------------
os.makedirs("outputs", exist_ok=True)


# ---------------------------------
# Save CSV Report
# ---------------------------------
output_path = "outputs/ranking_report.csv"

df.to_csv(output_path, index=False)


# ---------------------------------
# Display Results
# ---------------------------------
print("\n===================================")
print(" Resume Screening Completed!")
print("===================================\n")

print(df[[
    "Resume_Name",
    "Score",
    "Skills_Matched_Count",
    "Decision"
]])

print(f"\nCSV Report Saved At: {output_path}")