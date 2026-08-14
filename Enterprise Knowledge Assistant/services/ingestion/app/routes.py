import httpx
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from app.chunker import chunk_text
from app.config import settings
from app.embedder import build_index


router = APIRouter()


class IngestRequest(BaseModel):
    text: str


class IngestResponse(BaseModel):
    chunks_indexed: int


def verify_user(authorization: str | None) -> dict:
    if not authorization:
        raise HTTPException(status_code=401, detail="Login required")

    try:
        response = httpx.get(
            f"{settings.auth_url}/me",
            headers={"Authorization": authorization},
            timeout=10,
        )
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=503, detail="Auth service unavailable") from exc

    if response.status_code == 401:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    if response.status_code >= 400:
        raise HTTPException(status_code=response.status_code, detail=response.text)

    return response.json()


@router.post("/ingest", response_model=IngestResponse)
def ingest(request: IngestRequest, authorization: str | None = Header(default=None)):
    verify_user(authorization)
    try:
        chunks = chunk_text(request.text)
        build_index(chunks)
        return IngestResponse(chunks_indexed=len(chunks))
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"Indexing failed: {exc}") from exc


@router.get("/health")
def health():
    return {"status": "ok"}
