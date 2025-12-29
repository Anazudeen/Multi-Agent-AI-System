# backend/tools/rag_retrieval.py -- Simple RAG retrieval using ChromaDB

import chromadb
from core.config import settings


def rag_search(query: str):
    client = chromadb.PersistentClient(path=settings.CHROMA_DB_PATH)
    collection = client.get_or_create_collection(name="documents")

    result = collection.query(
        query_texts=[query],
        n_results=5
    )

    return result
