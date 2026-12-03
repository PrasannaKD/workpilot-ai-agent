from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import settings
from app.api.health import router as health_router
from app.logging_config import (
    configure_logging,
    get_logger
)


configure_logging()

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info(
        "Starting WorkPilot AI backend"
    )

    logger.info(
        "Environment: %s",
        settings.APP_ENV
    )

    yield

    logger.info(
        "Shutting down WorkPilot AI backend"
    )


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description=(
        "Enterprise Multi-Agent "
        "Business Automation Platform"
    ),
    lifespan=lifespan
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        settings.FRONTEND_URL
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"]
)


app.include_router(health_router)


@app.get("/", tags=["Application"])
def home():

    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "description": (
            "Enterprise Multi-Agent "
            "Business Automation Platform"
        ),
        "status": "running",
        "documentation": "/docs"
    }