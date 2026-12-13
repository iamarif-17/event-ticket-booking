from fastapi import APIRouter, Depends

from app.api.deps import get_event_service, require_admin
from app.schemas.event import EventCreate, EventResponse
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
