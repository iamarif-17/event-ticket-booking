from fastapi import APIRouter

from app.schemas.auth import RegisterRequest, UserResponse

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", status_code=201)
def register(body: RegisterRequest) -> UserResponse:
    return UserResponse(email=body.email)
