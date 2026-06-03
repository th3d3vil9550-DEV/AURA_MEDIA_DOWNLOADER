from uuid import uuid4

from fastapi import APIRouter
from pydantic import BaseModel


from services.download_service import DownloadService


router = APIRouter(
    prefix="/download",
    tags=["Download"]
)

download_service = DownloadService()


class DownloadRequest(BaseModel):
    media_url: str
    filename: str | None = None


class DownloadResponse(BaseModel):
    download_id: str
    status: str


@router.post(
    "/start",
    response_model=DownloadResponse
)
async def start_download(payload: DownloadRequest):
    download_id = str(uuid4())

    await download_service.start_download(
        download_id=download_id,
        media_url=payload.media_url,
        filename=payload.filename
    )

    return DownloadResponse(
        download_id=download_id,
        status="started"
    )


@router.get("/{download_id}")
async def get_download_status(download_id: str):
    return await download_service.get_download_status(
        download_id=download_id
    )


@router.get("/{download_id}/progress")
async def get_download_progress(download_id: str):
    return await download_service.get_download_progress(
        download_id=download_id
    )


@router.post("/{download_id}/cancel")
async def cancel_download(download_id: str):
    return await download_service.cancel_download(
        download_id=download_id
    )


@router.delete("/{download_id}")
async def delete_download(download_id: str):
    return await download_service.delete_download(
        download_id=download_id
    )