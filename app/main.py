from fastapi import FastAPI
from pydantic import BaseModel

from app.vectorstore import load_vectorstore
from app.rag_pipeline import run_rag

app = FastAPI()

# Load vector DB
vectorstore = load_vectorstore()


class QueryRequest(BaseModel):
    question: str
    department: str = None


@app.post("/ask")
def ask_question(req: QueryRequest):
    answer = run_rag(vectorstore, req.question)
    return {"answer": answer}