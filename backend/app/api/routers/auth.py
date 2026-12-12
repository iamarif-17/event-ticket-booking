from fastapi import APIRouter, Depends

from app.api.deps import get_auth_service
from app.schemas.auth import RegisterRequest, UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", status_code=201)
def register(
    body: RegisterRequest, auth: AuthService = Depends(get_auth_service)
) -> UserResponse:
    user = auth.register(body.email, body.password)
    return UserResponse(email=user.email, role=user.role)
