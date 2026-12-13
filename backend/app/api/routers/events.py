from fastapi import APIRouter, Depends

from app.api.deps import get_current_user, get_event_service, require_admin
from app.schemas.event import AddSeats, EventCreate, EventResponse, EventUpdate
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
