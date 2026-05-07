from fastapi import APIRouter
from pydantic import BaseModel, Field

from app.services.rag import ask_document

router = APIRouter()


class ChatRequest(BaseModel):
    document_id: str
    question: str = Field(min_length=2)
    k: int = Field(default=6, ge=1, le=20)


@router.post("")
def chat(req: ChatRequest) -> dict:
    answer, sources = ask_document(
        document_id=req.document_id,
        question=req.question,
        k=req.k,
    )
    return {"answer": answer, "sources": sources}
