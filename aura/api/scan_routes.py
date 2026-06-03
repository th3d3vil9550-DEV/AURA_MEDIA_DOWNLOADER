from uuid import uuid4

from fastapi import APIRouter, BackgroundTasks, HTTPException
from pydantic import BaseModel, HttpUrl

from services.scan_service import ScanService


router = APIRouter(
    prefix="/scan",
    tags=["Scan"]
)

scan_service = ScanService()


class ScanRequest(BaseModel):
    url: HttpUrl


class ScanResponse(BaseModel):
    scan_id: str
    status: str


@router.post(
    "/start",
    response_model=ScanResponse
)
async def start_scan(
    payload: ScanRequest,
    background_tasks: BackgroundTasks
):
    """Start a non-blocking scan in the background."""
    scan_id = str(uuid4())

    # FIX: run scan as background task so endpoint returns immediately
    background_tasks.add_task(
        scan_service.start_scan,
        scan_id=scan_id,
        url=str(payload.url)
    )

    return ScanResponse(
        scan_id=scan_id,
        status="scanning"
    )


@router.get("/{scan_id}")
async def get_scan_result(scan_id: str):
    result = await scan_service.get_scan_result(
        scan_id=scan_id
    )

    if "error" in result:
        # Return 202 if still scanning, 404 if truly not found
        return {"scan_id": scan_id, "status": "scanning"}

    return result


@router.get("/{scan_id}/media")
async def get_detected_media(scan_id: str):
    return await scan_service.get_detected_media(
        scan_id=scan_id
    )


@router.delete("/{scan_id}")
async def delete_scan(scan_id: str):
    return await scan_service.delete_scan(
        scan_id=scan_id
    )
