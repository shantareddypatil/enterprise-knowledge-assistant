from functools import lru_cache

from langchain_cohere import ChatCohere

from app.config import settings


@lru_cache()
def get_llm() -> ChatCohere:
    return ChatCohere(
        model=settings.model_name,
        cohere_api_key=settings.cohere_api_key,
        temperature=settings.temperature,
    )


def generate(prompt: str) -> str:
    llm = get_llm()
    try:
        response = llm.invoke(prompt)
        return response.content
    except Exception as exc:
        raise RuntimeError(f"LLM call failed: {exc}") from exc

