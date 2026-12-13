from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict


class EventCreate(BaseModel):
    code: str
    name: str
    venue: str
    category: str
    starts_at: datetime
    price: Decimal
    seats_available: int


class EventResponse(EventCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
