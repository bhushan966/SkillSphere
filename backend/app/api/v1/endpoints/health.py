"""
Health check endpoints.
"""

from fastapi import APIRouter
from app.core.config import settings


from app.core.constants import HEALTH_STATUS

router = APIRouter(tags=["Health"])


@router.get("/health")
async def health_check():
    """
    Health check endpoint.

    Returns:
        Basic application health status.
    """

    return {
    "status": HEALTH_STATUS,
    "service": settings.APP_NAME,
    "version": settings.APP_VERSION,
    "environment": settings.APP_ENV,
}