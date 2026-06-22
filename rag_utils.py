# Environment variables
import os

# Load .env file
from dotenv import load_dotenv

# Gemini LLM
from langchain_google_genai import ChatGoogleGenerativeAI

# Local Embeddings
from langchain_community.embeddings import HuggingFaceEmbeddings

# Vector Database
from langchain_community.vectorstores import FAISS

# Text Splitter
from langchain_text_splitters import RecursiveCharacterTextSplitter

# Prompt Templates
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

# /Initialize Gemini and Embeddings/
# Gemini Model

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0
)

# HuggingFace Embeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

DB_PATH = "faiss_store"

# /Load FAISS Database/
# ==========================================================
# LOAD VECTOR DATABASE
# ==========================================================

def load_vectorstore():

    faiss_index = os.path.join(
        DB_PATH,
        "index.faiss"
    )

    # Check whether FAISS index exists

    if os.path.exists(faiss_index):

        return FAISS.load_local(

            DB_PATH,

            embeddings,

            allow_dangerous_deserialization=True
        )

    return None

# /Save FAISS Database/
# Save vector database

def save_vectorstore(
        vectorstore
):

    vectorstore.save_local(
        DB_PATH
    )


# /Store Resume/
# Convert resume into chunks
# Convert chunks into vectors
# Store vectors inside FAISS

def store_resume(
        user_id,
        text
):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    chunks = splitter.split_text(
        text
    )

    metadata = [
        {"user_id": user_id}
        for _ in chunks
    ]

    vectorstore = load_vectorstore()

    if vectorstore is None:

        vectorstore = FAISS.from_texts(
            chunks,
            embeddings,
            metadatas=metadata
        )

    else:

        vectorstore.add_texts(
            chunks,
            metadatas=metadata
        )

    save_vectorstore(
        vectorstore
    )

# /Retrieve Resume Context/
# Find relevant chunks

def retrieve_context(
        user_id,
        query
):

    vectorstore = load_vectorstore()

    if vectorstore is None:
        return ""

    results = vectorstore.similarity_search(
        query,
        k=5
    )

    context = []

    for result in results:

        if result.metadata.get(
            "user_id"
        ) == user_id:

            context.append(
                result.page_content
            )

    return "\n".join(context)

# /Resume Question Answering/
# Ask questions about resume

def ask_resume_question(
        user_id,
        question
):

    context = retrieve_context(
        user_id,
        question
    )

    if not context:

        return "Upload resume first."

    prompt = ChatPromptTemplate.from_template(
        """
You are an expert AI Career Coach.

Resume:
{context}

Question:
{question}

Give detailed answer.
"""
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "context": context,
            "question": question
        }
    )

    return response.content

# /ATS Score Function/
# Compare resume with job description

def ats_score(
        resume,
        jd
):

    prompt = ChatPromptTemplate.from_template(
        """
Analyze the resume.

Resume:
{resume}

Job Description:
{jd}

Return:

1. ATS Score out of 100

2. Matching Skills

3. Missing Skills

4. Suggestions
"""
    )

    chain = prompt | llm

    response = chain.invoke(
        {
            "resume": resume,
            "jd": jd
        }
    )

    return response.content