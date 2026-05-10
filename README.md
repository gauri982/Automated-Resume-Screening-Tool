# Automated Resume Screening Tool

## Overview

The Automated Resume Screening Tool is an AI/NLP-based application that helps recruiters automatically screen and rank resumes based on job descriptions.

This project simulates how modern ATS (Applicant Tracking Systems) work in companies by extracting resume content, matching skills, calculating similarity scores, and generating candidate rankings.

The project supports PDF and DOCX resumes and provides an interactive Streamlit dashboard for recruiters.

---

# Features

- Resume parsing from PDF and DOCX files
- Job description matching
- Skill extraction and matching
- TF-IDF vectorization
- Cosine similarity scoring
- Resume ranking system
- Shortlisted and rejected candidate detection
- CSV report generation
- Streamlit dashboard interface
- Recruiter analytics charts

---

# Tech Stack

## Programming Language
- Python

## Libraries Used
- Pandas
- NumPy
- Scikit-learn
- PyPDF2
- python-docx
- Streamlit
- Matplotlib
- Regex

---

# Project Workflow

```text
Resume Upload
      ↓
Text Extraction
      ↓
Text Cleaning
      ↓
Skill Matching
      ↓
TF-IDF Vectorization
      ↓
Cosine Similarity
      ↓
Resume Ranking
      ↓
Shortlist / Reject Decision
      ↓
CSV Report Generation
```

---

# Folder Structure

```text
Automated-Resume-Screening-Tool/
│
├── resumes/
├── data/
├── outputs/
├── images/
├── main.py
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/gauri982/Automated-Resume-Screening-Tool
```

## Move into Project Folder

```bash
cd Automated-Resume-Screening-Tool
```

## Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

# Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Run Python Version

```bash
python main.py
```

---

# Run Streamlit Dashboard

```bash
streamlit run app.py
```

---

# Sample Job Description

```text
We are hiring a Python Developer.

Required Skills:
Python
Machine Learning
Pandas
NumPy
SQL
Scikit-learn
Data Analysis
```

---

# Sample Output

| Resume Name | Score | Skills Matched | Decision |
|---|---|---|---|
| candidate1.docx | 37.79 | 9 | Shortlisted |
| candidate2.docx | 25.53 | 6 | Shortlisted |
| candidate3.docx | 4.34 | 1 | Rejected |

---

# Dashboard Features

- Upload resumes
- Upload/paste job description
- Resume ranking table
- Skill matching analysis
- Candidate score visualization
- Shortlisted vs rejected chart
- CSV report download

---

# Screenshots

## Dashboard Output

Add image here:
```markdown
![Dashboard](images/dashboardop.png)
```

## CSV Output

```markdown
![CSV Output](images/csvop.png)
```

## Terminal Output

```markdown
![Terminal Output](images/terminalop.png)
```

---

# Industry Relevance

This project demonstrates:
- NLP concepts
- ATS system simulation
- Resume parsing
- Machine learning basics
- Text similarity analysis
- Data visualization
- Recruiter automation systems

This type of project is useful for:
- Python Developer roles
- Data Analyst roles
- NLP/AI roles
- HR Tech applications
- Automation projects

---

# Learning Outcomes

- Text preprocessing
- TF-IDF vectorization
- Cosine similarity
- Resume extraction
- Streamlit dashboard creation
- CSV report generation
- GitHub project management

---

# Future Improvements

- FastAPI backend
- Next.js frontend
- MongoDB/PostgreSQL integration
- User authentication
- Resume keyword highlighting
- AI-based recommendation system
- BERT embeddings for advanced matching

---

# Author

Gauri

GitHub:
https://github.com/gauri982

---

# License

This project is created for educational and learning purposes.