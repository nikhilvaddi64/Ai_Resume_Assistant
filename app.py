from fastapi import FastAPI
from fastapi import UploadFile
from fastapi import File
from fastapi import Form

from pydantic import BaseModel

from resume_utils import extract_text

from rag_utils import (
    store_resume,
    ask_resume_question,
    ats_score
)

app = FastAPI(
    title="AI Resume Assistant",

    description="Resume Screening and Career Assistant",

    version="1.0"
)

# /Create Request Model/
# Input model

class QuestionRequest(
        BaseModel
):

    user_id: str

    question: str

# /Upload Resume API/

@app.post("/upload_resume")

async def upload_resume(

        user_id: str = Form(...),

        file: UploadFile = File(...)
):

    text = extract_text(
        file
    )

    store_resume(
        user_id,
        text
    )

    return {
        "message":
        "Resume uploaded successfully"
    }

# /Ask Question API/

@app.post("/ask_question")

def ask_question(
        request:
        QuestionRequest
):

    answer = ask_resume_question(
        request.user_id,
        request.question
    )

    return {
        "answer": answer
    }

# /ATS Score API/

@app.post("/ats_score")

async def ats(

        file:
        UploadFile = File(...),

        job_description:
        str = Form(...)
):

    resume_text = extract_text(
        file
    )

    analysis = ats_score(
        resume_text,
        job_description
    )

    return {
        "analysis":
        analysis
    }

# /Home Route/

@app.get("/")

def home():

    return {
        "message":
        "AI Resume Assistant Running"
    }