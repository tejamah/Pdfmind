import os

from langchain_openai import ChatOpenAI

from app.services.vectorstore import get_vectorstore


SYSTEM_PROMPT = """You are Pdfmind, a helpful assistant that answers only from the provided document context.
If the answer is not in context, say you cannot find it in the uploaded document.
Keep answers concise and factual."""


def ask_document(document_id: str, question: str, k: int = 6) -> tuple[str, list[dict]]:
    vs = get_vectorstore()

    docs = vs.similarity_search(
        question,
        k=k,
        filter={"document_id": document_id},
    )

    context = "\n\n".join(d.page_content for d in docs)

    model_name = os.getenv("OPENAI_CHAT_MODEL", "gpt-4.1-mini")
    llm = ChatOpenAI(model=model_name, temperature=0)

    user_prompt = f"Context:\n{context}\n\nQuestion: {question}\nAnswer from context only."
    response = llm.invoke(
        [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ]
    )

    sources = [
        {
            "page": d.metadata.get("page"),
            "snippet": d.page_content[:240],
        }
        for d in docs
    ]

    return response.content, sources
