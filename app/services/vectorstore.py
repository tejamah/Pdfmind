import os

from langchain_community.vectorstores import Chroma
from langchain_openai import OpenAIEmbeddings


def get_vectorstore() -> Chroma:
    persist_dir = os.getenv("CHROMA_PERSIST_DIR", "./data/chroma")
    embedding_model = os.getenv("OPENAI_EMBEDDING_MODEL", "text-embedding-3-large")

    embeddings = OpenAIEmbeddings(model=embedding_model)
    return Chroma(
        collection_name="pdfmind",
        embedding_function=embeddings,
        persist_directory=persist_dir,
    )


def delete_document_vectors(document_id: str) -> None:
    vs = get_vectorstore()
    vs.delete(where={"document_id": document_id})
