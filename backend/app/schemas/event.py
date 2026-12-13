from datetime import datetime
from decimal import Decimal
from enum import StrEnum
from typing import Annotated

from pydantic import (
    AwareDatetime,
    BaseModel,
    ConfigDict,
    Field,
    StrictInt,
    StringConstraints,
    model_validator,
)


class Category(StrEnum):
    CONCERT = "concert"
    CONFERENCE = "conference"
    SPORTS = "sports"
    THEATRE = "theatre"
    OTHER = "other"


def text(max_length: int):
    return Annotated[
        str,
        StringConstraints(strip_whitespace=True, min_length=1, max_length=max_length),
    ]


class EventUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    code: text(32)
    name: text(200)
    venue: text(200)
    category: Category
    starts_at: AwareDatetime
    price: Decimal = Field(ge=0, max_digits=10, decimal_places=2)


class EventCreate(EventUpdate):
    seats_available: StrictInt = Field(ge=0, le=1_000_000)


class EventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    name: str
    venue: str
    category: Category
    starts_at: datetime
    price: Decimal
    seats_available: int


class AddSeats(BaseModel):
    seats: StrictInt = Field(ge=1, le=1_000_000)


class BookTickets(BaseModel):
    tickets: StrictInt = Field(ge=1)


class EventFilters(BaseModel):
    name: str | None = None
    venue: str | None = None
    category: Category | None = None
    date_from: AwareDatetime | None = None
    date_to: AwareDatetime | None = None
    price_min: Decimal | None = Field(default=None, ge=0)
    price_max: Decimal | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def ranges_are_ordered(self):
        for low, high in (
            (self.date_from, self.date_to),
            (self.price_min, self.price_max),
        ):
            if low is not None and high is not None and low > high:
                raise ValueError("Range start must not be after its end")
        return self
