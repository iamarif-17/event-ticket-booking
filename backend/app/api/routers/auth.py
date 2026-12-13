from fastapi import APIRouter, Depends

from app.api.deps import get_auth_service, get_current_user
from app.models.user import User
from app.schemas.auth import (
    LoginRequest,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", status_code=201)
def register(
    body: RegisterRequest, auth: AuthService = Depends(get_auth_service)
) -> UserResponse:
    user = auth.register(body.email, body.password)
    return UserResponse(email=user.email, role=user.role)


@router.post("/login")
def login(
    body: LoginRequest, auth: AuthService = Depends(get_auth_service)
) -> TokenResponse:
    return TokenResponse(access_token=auth.login(body.email, body.password))


@router.get("/me")
def me(user: User = Depends(get_current_user)) -> UserResponse:
    return UserResponse(email=user.email, role=user.role)
