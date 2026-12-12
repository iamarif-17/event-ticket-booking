from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_auth_service
from app.domain.errors import EmailAlreadyRegistered
from app.schemas.auth import RegisterRequest, UserResponse
from app.services.auth_service import AuthService

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", status_code=201)
def register(
    body: RegisterRequest, auth: AuthService = Depends(get_auth_service)
) -> UserResponse:
    try:
        user = auth.register(body.email, body.password)
    except EmailAlreadyRegistered as error:
        raise HTTPException(409, str(error))
    return UserResponse(email=user.email)
