import json
import os
from functools import lru_cache

from langchain_classic.retrievers import EnsembleRetriever
from langchain_cohere import CohereEmbeddings
from langchain_community.retrievers import BM25Retriever
from langchain_community.vectorstores import FAISS

from app.config import settings


@lru_cache
def get_embeddings() -> CohereEmbeddings:
    return CohereEmbeddings(
        model=settings.embed_model,
        cohere_api_key=settings.cohere_api_key,
    )


@lru_cache
def get_retriever() -> EnsembleRetriever:
    embeddings = get_embeddings()
    vector_store = FAISS.load_local(
        settings.index_path,
        embeddings,
        allow_dangerous_deserialization=True,
    )
    faiss_retriever = vector_store.as_retriever(search_kwargs={"k": settings.top_k})

    chunks_file = os.path.join(settings.index_path, "chunks.json")
    with open(chunks_file, encoding="utf-8") as f:
        raw_chunks = json.load(f)

    bm25_retriever = BM25Retriever.from_texts(raw_chunks)
    bm25_retriever.k = settings.top_k

    return EnsembleRetriever(
        retrievers=[faiss_retriever, bm25_retriever],
        weights=[0.5, 0.5],
    )


def search(query: str) -> list[str]:
    retriever = get_retriever()
    docs = retriever.invoke(query)
    return [doc.page_content for doc in docs]

