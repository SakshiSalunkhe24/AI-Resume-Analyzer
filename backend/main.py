from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from utils import extract_text_from_pdf, extract_skills
import tempfile
import os


app = FastAPI()


# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load AI Model
model = SentenceTransformer('all-MiniLM-L6-v2')


@app.get("/")
def home():
    return {
        "message": "AI Resume Analyzer Backend Running"
    }


@app.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):

    try:

        # Save uploaded PDF
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp:

            content = await resume.read()

            temp.write(content)

            temp_path = temp.name

        # Extract text
        resume_text = extract_text_from_pdf(temp_path)

        os.remove(temp_path)

        if not resume_text:

            return {
                "success": False,
                "error": "Could not extract text from PDF"
            }

        # Extract skills
        resume_skills = extract_skills(resume_text)

        job_skills = extract_skills(job_description)

        # Missing skills
        missing_skills = [
            skill for skill in job_skills
            if skill not in resume_skills
        ]

        # AI similarity
        resume_embedding = model.encode([resume_text])

        job_embedding = model.encode([job_description])

        similarity_score = float(
            cosine_similarity(
            resume_embedding,
            job_embedding
        )[0][0]
        )
        match_percentage = round(
            similarity_score * 100,
            2
        )

        return {
            "success": True,
            "match_score": match_percentage,
            "resume_skills": resume_skills,
            "job_skills": job_skills,
            "missing_skills": missing_skills,
            "suggestions": missing_skills
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }
    
    