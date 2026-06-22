# AI-Powered Resume Screening & Career Assistant

## Project Overview

AI-Powered Resume Screening & Career Assistant is a Generative AI application that helps users analyze resumes, answer resume-related questions, and evaluate resumes against job descriptions using ATS-style analysis.

The system uses Retrieval-Augmented Generation (RAG), Vector Databases, Embeddings, and Google's Gemini model to provide intelligent responses.

---

## Features

### Resume Upload

Supports:

* PDF
* DOCX
* TXT

The uploaded resume is converted into text and stored in a vector database.

---

### Resume Question Answering

Users can ask questions such as:

* What are my strengths?
* What technical skills do I have?
* What projects are mentioned in my resume?
* What AI skills are present?

The system retrieves relevant resume information and generates answers using Gemini.

---

### ATS Score Analysis

Users can upload a resume and provide a job description.

The system generates:

* ATS Score
* Matching Skills
* Missing Skills
* Resume Improvement Suggestions
* Hiring Recommendation

---

### Skill Gap Analysis

The system identifies missing skills required for a target role and suggests areas for improvement.

---

## Technologies Used

### Backend

* FastAPI
* Uvicorn

### Generative AI

* Gemini 2.5 Flash

### Framework

* LangChain

### Embeddings

* HuggingFace Embeddings
* sentence-transformers/all-MiniLM-L6-v2

### Vector Database

* FAISS

### File Processing

* PyPDF
* Python-DOCX

---

## Project Architecture

Resume Upload

↓

Text Extraction

↓

Chunking

↓

Embeddings

↓

FAISS Vector Database

↓

Question / Job Description

↓

Retriever

↓

Relevant Resume Chunks

↓

Gemini

↓

Answer / ATS Analysis

---

## Folder Structure

AI_Resume_Assistant

│

├── app.py

├── rag_utils.py

├── resume_utils.py

├── requirements.txt

├── .env

│

├── uploads/

│

└── faiss_store/

---

## API Endpoints

### GET /

Health Check Endpoint

### POST /upload_resume

Uploads and stores resume in FAISS.

### POST /ask_question

Answers questions based on uploaded resume.

### POST /ats_score

Compares resume with job description and generates ATS analysis.

---

## How To Run

### Create Virtual Environment

python3 -m venv venv

source venv/bin/activate

### Install Dependencies

pip install -r requirements.txt

### Run Application

uvicorn app:app --reload

### Open Swagger

http://127.0.0.1:8000/docs

---

## Future Enhancements

* Multiple Resume Ranking
* Resume Summarization
* Career Roadmap Generation
* Interview Question Generation
* Resume Improvement Suggestions
* Streamlit Frontend
* Cloud Deployment

---

## Author

Nikhil Vaddi
