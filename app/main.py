from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from app import models  # noqa: F401  (registers the tables)
from app.config import settings
from app.database import Base, engine
from app.routers import bids, live, lots, users


@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield


app = FastAPI(title=settings.app_name, lifespan=lifespan)


@app.exception_handler(IntegrityError)
async def integrity_error(request: Request, exc: IntegrityError) -> JSONResponse:
    return JSONResponse(status_code=409, content={"detail": "Conflict with existing data"})


app.include_router(users.router)
app.include_router(lots.router)
app.include_router(bids.router)
app.include_router(live.router)


@app.get("/health")
def health():
    return {"status": "ok"}
