import os
import uuid
from pathlib import Path

from fastapi import APIRouter, File, HTTPException, UploadFile

from app.services.db import get_conn
from app.services.ingest import ingest_pdf
from app.services.vectorstore import delete_document_vectors

router = APIRouter()


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)) -> dict:
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are supported")

    upload_dir = Path(os.getenv("UPLOAD_DIR", "./data/uploads"))
    upload_dir.mkdir(parents=True, exist_ok=True)

    document_id = str(uuid.uuid4())
    safe_name = file.filename or f"{document_id}.pdf"
    target_path = upload_dir / f"{document_id}__{safe_name}"

    content = await file.read()
    target_path.write_bytes(content)

    chunks_indexed = ingest_pdf(document_id=document_id, file_path=target_path)

    with get_conn() as conn:
        conn.execute(
            "INSERT INTO documents (id, filename, filepath, chunks_count) VALUES (?, ?, ?, ?)",
            (document_id, safe_name, str(target_path), chunks_indexed),
        )
        conn.commit()

    return {
        "document_id": document_id,
        "filename": safe_name,
        "chunks_indexed": chunks_indexed,
    }


@router.get("")
def list_documents() -> dict:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT id, filename, chunks_count, created_at FROM documents ORDER BY created_at DESC"
        ).fetchall()
    return {"documents": [dict(r) for r in rows]}


@router.delete("/{document_id}")
def delete_document(document_id: str) -> dict:
    with get_conn() as conn:
        row = conn.execute("SELECT filepath FROM documents WHERE id = ?", (document_id,)).fetchone()
        if not row:
            raise HTTPException(status_code=404, detail="Document not found")

        conn.execute("DELETE FROM documents WHERE id = ?", (document_id,))
        conn.commit()

    delete_document_vectors(document_id)

    file_path = Path(row["filepath"])
    if file_path.exists():
        file_path.unlink()

    return {"deleted": True, "document_id": document_id}
