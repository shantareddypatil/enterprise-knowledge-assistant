import httpx
from fastapi import APIRouter, Header, HTTPException
from pydantic import BaseModel

from app.config import settings
from app.graph.workflow import agent_graph


router = APIRouter()


class AskRequest(BaseModel):
    query: str


class AskResponse(BaseModel):
    answer: str
    context: list[str]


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


@router.post("/ask", response_model=AskResponse)
def ask(request: AskRequest, authorization: str | None = Header(default=None)):
    verify_user(authorization)
    try:
        result = agent_graph.invoke({"query": request.query})
        return AskResponse(answer=result["answer"], context=result["context"])
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Agent failed: {exc}") from exc


@router.get("/health")
def health():
    return {"status": "ok"}
