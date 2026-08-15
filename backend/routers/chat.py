from fastapi import APIRouter
from pydantic import BaseModel

from rag.pipeline import rag_answer


router = APIRouter()


class Question(BaseModel):
    question: str


@router.post("/chat")
def chat(data: Question):
    try:
        return rag_answer(data.question)
    except Exception as e:
        return {
            "answer": "Error generating response",
            "error": str(e)
        }