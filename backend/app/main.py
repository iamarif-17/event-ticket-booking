from fastapi import FastAPI

from app.api.routers import auth


def create_app() -> FastAPI:
    app = FastAPI(title="Event Ticket Booking API")
    app.include_router(auth.router)
    return app


app = create_app()
