from fastapi import APIRouter, Depends

from app.api.deps import get_booking_service, get_current_user
from app.models.user import User
from app.schemas.booking import BookingResponse
from app.services.booking_service import BookingService

router = APIRouter(prefix="/api/bookings", tags=["bookings"])


@router.get("/me", response_model=list[BookingResponse])
def my_bookings(
    user: User = Depends(get_current_user),
    bookings: BookingService = Depends(get_booking_service),
):
    return bookings.list_for_user(user.id)


@router.post("/{booking_id}/cancel", response_model=BookingResponse)
def cancel_booking(
    booking_id: int,
    user: User = Depends(get_current_user),
    bookings: BookingService = Depends(get_booking_service),
):
    return bookings.cancel(user.id, booking_id)
