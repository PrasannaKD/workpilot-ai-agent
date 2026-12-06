from datetime import datetime, timezone

from fastapi import APIRouter

from app.config import settings


router = APIRouter(
    tags=["Health"]
)


@router.get("/health")
def health_check():

    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "environment": settings.APP_ENV,
        "timestamp": datetime.now(
            timezone.utc
        ).isoformat()
    }


@router.get("/ready")
def readiness_check():

    return {
        "status": "ready",
        "service": settings.APP_NAME
    }