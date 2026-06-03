from fastapi import APIRouter

from app.config import settings
from services.settings_service import SettingsService


router = APIRouter(
    prefix="/settings",
    tags=["Settings"]
)

settings_service = SettingsService()


@router.get("/")
async def get_settings():
    return await settings_service.get_settings()


@router.put("/")
async def update_settings(payload: dict):
    return await settings_service.update_settings(
        payload=payload
    )


@router.get("/application")
async def get_application_info():
    return {
        "name": settings.APP_NAME,
        "version": settings.APP_VERSION,
        "debug": settings.DEBUG
    }


@router.get("/downloads")
async def get_download_settings():
    return {
        "download_directory": str(settings.DOWNLOAD_DIR),
        "max_concurrent_downloads": settings.MAX_CONCURRENT_DOWNLOADS,
        "request_timeout": settings.REQUEST_TIMEOUT
    }


@router.get("/browser")
async def get_browser_settings():
    return {
        "headless": settings.PLAYWRIGHT_HEADLESS,
        "timeout": settings.PLAYWRIGHT_TIMEOUT,
        "user_agent": settings.DEFAULT_USER_AGENT
    }


@router.post("/reset")
async def reset_settings():
    return await settings_service.reset_settings()