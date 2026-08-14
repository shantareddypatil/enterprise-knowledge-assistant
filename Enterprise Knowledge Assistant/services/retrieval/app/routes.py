from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.retriever import search


router = APIRouter()


class SearchRequest(BaseModel):
    query: str


class SearchResponse(BaseModel):
    results: list[str]


@router.post("/search", response_model=SearchResponse)
def search_route(request: SearchRequest):
    try:
        results = search(request.query)
        return SearchResponse(results=results)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Search failed: {exc}") from exc


@router.get("/health")
def health():
    return {"status": "ok"}

