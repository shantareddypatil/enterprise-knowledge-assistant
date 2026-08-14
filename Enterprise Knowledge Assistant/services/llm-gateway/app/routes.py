from fastapi import APIRouter
from pydantic import BaseModel

from app.llm import generate


router = APIRouter()


class GenerateRequest(BaseModel):
    prompt: str


class GenerateResponse(BaseModel):
    answer: str


@router.get("/health")
def health():
    return {"status": "ok"}


@router.post("/generate", response_model=GenerateResponse)
def generate_answer(request: GenerateRequest):
    answer = generate(request.prompt)
    return GenerateResponse(answer=answer)

