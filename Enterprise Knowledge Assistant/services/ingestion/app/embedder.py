import json
import os
from functools import lru_cache

from langchain_cohere import CohereEmbeddings
from langchain_community.vectorstores import FAISS

from app.config import settings


@lru_cache
def get_embeddings() -> CohereEmbeddings:
    return CohereEmbeddings(
        model=settings.embed_model,
        cohere_api_key=settings.cohere_api_key,
    )


def build_index(chunks: list[str]) -> FAISS:
    embeddings = get_embeddings()
    vector_store = FAISS.from_texts(chunks, embedding=embeddings)
    vector_store.save_local(settings.index_path)

    os.makedirs(settings.index_path, exist_ok=True)
    with open(os.path.join(settings.index_path, "chunks.json"), "w", encoding="utf-8") as f:
        json.dump(chunks, f, ensure_ascii=False, indent=2)

    return vector_store

