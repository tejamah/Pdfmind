# Pdfmind (AI PDF Chatbot)

Updated backend to be closer to a practical AI PDF chatbot architecture:

- Upload PDF, parse, split, embed, and index chunks
- Ask questions against a specific uploaded PDF
- Return grounded answer + source snippets
- Persist uploaded document metadata in SQLite
- List and delete documents (including vector cleanup)

## Endpoints

- `POST /api/documents/upload`
- `GET /api/documents`
- `DELETE /api/documents/{document_id}`
- `POST /api/chat`
- `GET /health`

## Run

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

## Environment

- `OPENAI_API_KEY`
- `OPENAI_CHAT_MODEL` (default `gpt-4.1-mini`)
- `OPENAI_EMBEDDING_MODEL` (default `text-embedding-3-large`)
- `CHROMA_PERSIST_DIR`
- `UPLOAD_DIR`
- `APP_DB_PATH`

## Next upgrades to fully match the referenced project

- Add frontend (Next.js + streaming chat UI)
- Add auth and per-user data boundaries
- Add cloud object storage and pgvector in Postgres
- Add background processing queue for large PDFs
