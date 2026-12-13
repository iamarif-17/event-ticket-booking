from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.api.error_handlers import register_error_handlers
from app.api.routers import auth, bookings, events
from app.db.base import Base
from app.db.session import engine


@asynccontextmanager
async def lifespan(_: FastAPI):
    # create_all instead of migrations: a deliberate trade-off for a kata.
    Base.metadata.create_all(engine)
    yield


def create_app() -> FastAPI:
    app = FastAPI(title="Event Ticket Booking API", lifespan=lifespan)
    app.include_router(auth.router)
    app.include_router(events.router)
    app.include_router(bookings.router)
    register_error_handlers(app)
    return app


app = create_app()
