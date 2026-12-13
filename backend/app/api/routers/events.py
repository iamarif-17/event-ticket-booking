from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.api.deps import (
    get_booking_service,
    get_current_user,
    get_event_service,
    require_admin,
)
from app.models.user import User
from app.schemas.booking import BookingResponse
from app.schemas.event import (
    AddSeats,
    BookTickets,
    EventCreate,
    EventFilters,
    EventResponse,
    EventUpdate,
)
from app.services.booking_service import BookingService
from app.services.event_service import EventService

router = APIRouter(prefix="/api/events", tags=["events"])


@router.post(
    "",
    status_code=201,
    response_model=EventResponse,
    dependencies=[Depends(require_admin)],
)
def create_event(
    body: EventCreate, events: EventService = Depends(get_event_service)
):
    return events.create(body.model_dump())


@router.get(
    "", response_model=list[EventResponse], dependencies=[Depends(get_current_user)]
)
def list_events(events: EventService = Depends(get_event_service)):
    return events.list_upcoming()


@router.put(
    "/{event_id}",
    response_model=EventResponse,
    dependencies=[Depends(require_admin)],
)
def update_event(
    event_id: int,
    body: EventUpdate,
    events: EventService = Depends(get_event_service),
):
    return events.update(event_id, body.model_dump())


@router.delete(
    "/{event_id}", status_code=204, dependencies=[Depends(require_admin)]
)
def delete_event(event_id: int, events: EventService = Depends(get_event_service)):
    events.delete(event_id)


@router.post(
    "/{event_id}/add-seats",
    response_model=EventResponse,
    dependencies=[Depends(require_admin)],
)
def add_seats(
    event_id: int,
    body: AddSeats,
    events: EventService = Depends(get_event_service),
):
    return events.add_seats(event_id, body.seats)


@router.post("/{event_id}/book", status_code=201, response_model=BookingResponse)
def book_tickets(
    event_id: int,
    body: BookTickets,
    user: User = Depends(get_current_user),
    bookings: BookingService = Depends(get_booking_service),
):
    return bookings.book(user.id, event_id, body.tickets)


@router.get(
    "/search",
    response_model=list[EventResponse],
    dependencies=[Depends(get_current_user)],
)
def search_events(
    filters: Annotated[EventFilters, Query()],
    events: EventService = Depends(get_event_service),
):
    return events.search(filters)
