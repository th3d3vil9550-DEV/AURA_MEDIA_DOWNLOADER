from fastapi import APIRouter
from fastapi import Query

from services.history_service import HistoryService


router = APIRouter(
    prefix="/history",
    tags=["History"]
)

history_service = HistoryService()


@router.get("/scans")
async def get_scan_history(
    limit: int = Query(default=50, ge=1, le=1000),
    offset: int = Query(default=0, ge=0)
):
    return await history_service.get_scan_history(
        limit=limit,
        offset=offset
    )


@router.get("/downloads")
async def get_download_history(
    limit: int = Query(default=50, ge=1, le=1000),
    offset: int = Query(default=0, ge=0)
):
    return await history_service.get_download_history(
        limit=limit,
        offset=offset
    )


@router.get("/scans/{scan_id}")
async def get_scan_record(scan_id: str):
    return await history_service.get_scan_record(
        scan_id=scan_id
    )


@router.get("/downloads/{download_id}")
async def get_download_record(download_id: str):
    return await history_service.get_download_record(
        download_id=download_id
    )


@router.delete("/scans/{scan_id}")
async def delete_scan_record(scan_id: str):
    return await history_service.delete_scan_record(
        scan_id=scan_id
    )


@router.delete("/downloads/{download_id}")
async def delete_download_record(download_id: str):
    return await history_service.delete_download_record(
        download_id=download_id
    )


@router.delete("/clear")
async def clear_history():
    return await history_service.clear_history()