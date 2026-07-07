# 🤖 AI Resume Analyzer

An AI-powered Resume Analyzer that compares a candidate's resume with a job description using Natural Language Processing (NLP) and Sentence Transformers. The application calculates a match score, extracts skills, identifies missing skills, and helps candidates improve their resumes for specific job roles.

---

## 📌 Features

- 📄 Upload Resume in PDF format
- 📝 Paste Job Description
- 🤖 AI-based Resume Matching
- 🎯 Match Score Calculation
- 🛠️ Resume Skill Extraction
- 📋 Job Skill Extraction
- ❌ Missing Skills Detection
- 🌐 Interactive Streamlit Frontend
- ⚡ FastAPI Backend

---

## 🛠️ Tech Stack

### Frontend
- Streamlit
- Requests

### Backend
- FastAPI
- Uvicorn
- Python Multipart

### AI & Machine Learning
- Sentence Transformers
- Scikit-learn

### PDF Processing
- PyPDF2

## 🚀 How It Works

1. Upload a PDF resume.
2. Paste the job description.
3. The backend extracts text from the resume.
4. Skills are extracted from both the resume and job description.
5. Sentence Transformer generates embeddings.
6. Cosine Similarity computes the resume-job match score.
7. Missing skills are identified.
8. Results are displayed in the Streamlit interface.

## 📊 Output

The application displays:

- ✅ Resume Match Score
- ✅ Resume Skills
- ✅ Required Job Skills
- ✅ Missing Skills
- ✅ Suggestions for Improvement
