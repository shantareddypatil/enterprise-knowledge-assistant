from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from pydantic import BaseModel

from app.pii import mask_pii
from app.rbac import get_current_user, require_role
from app.security import create_token, hash_password, verify_password


router = APIRouter()

FAKE_USERS = {
    "alice": {"password": hash_password("alice123"), "role": "admin"},
    "bob": {"password": hash_password("bob123"), "role": "viewer"},
}


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"


@router.post("/login", response_model=TokenResponse)
def login(form: OAuth2PasswordRequestForm = Depends()):
    user = FAKE_USERS.get(form.username)
    if not user or not verify_password(form.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_token(form.username, user["role"])
    return TokenResponse(access_token=token)


@router.get("/me")
def me(user: dict = Depends(get_current_user)):
    return {"username": user["sub"], "role": user["role"]}


@router.get("/admin")
def admin_only(user: dict = Depends(require_role("admin"))):
    return {"message": f"Welcome admin {user['sub']}"}


@router.get("/mask")
def mask_demo(text: str, user: dict = Depends(get_current_user)):
    return {"masked": mask_pii(text)}


@router.get("/health")
def health():
    return {"status": "ok"}

