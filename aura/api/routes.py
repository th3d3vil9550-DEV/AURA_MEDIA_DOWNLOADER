from fastapi import APIRouter

from app.config import settings

router = APIRouter(
    tags=["Root"]
)


@router.get("/")
async def root():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "status": "running"
    }


@router.get("/ping")
async def ping():
    return {
        "message": "pong"
    }


@router.get("/info")
async def info():
    return {
        "application": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG,
        "max_concurrent_scans": settings.MAX_CONCURRENT_SCANS,
        "max_concurrent_downloads": settings.MAX_CONCURRENT_DOWNLOADS
    }