from fastapi import FastAPI

from app.routes import chat, documents
from app.services.db import init_db

app = FastAPI(title="Pdfmind API", version="0.2.0")

app.include_router(documents.router, prefix="/api/documents", tags=["documents"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])


@app.on_event("startup")
def on_startup() -> None:
    init_db()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
