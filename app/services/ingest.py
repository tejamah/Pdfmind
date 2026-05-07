from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.services.vectorstore import get_vectorstore


def ingest_pdf(document_id: str, file_path: Path) -> int:
    loader = PyPDFLoader(str(file_path))
    docs = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1200,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""],
    )

    chunks = splitter.split_documents(docs)

    ids = []
    for i, chunk in enumerate(chunks):
        chunk.metadata["document_id"] = document_id
        chunk.metadata["chunk_index"] = i
        ids.append(f"{document_id}:{i}")

    vs = get_vectorstore()
    vs.add_documents(chunks, ids=ids)

    return len(chunks)
