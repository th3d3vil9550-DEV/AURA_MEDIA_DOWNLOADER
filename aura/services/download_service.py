from core.download_engine import (
    DownloadEngine
)

from models.download_task import (
    DownloadTask
)


class DownloadService:
    def __init__(self) -> None:
        self.download_engine = (
            DownloadEngine()
        )

        self.downloads = {}

    async def start_download(
        self,
        download_id: str,
        media_url: str,
        filename: str | None = None
    ) -> dict:
        task = DownloadTask(
            download_id=download_id,
            media_url=media_url,
            output_path=filename or ""
        )

        task.mark_started()

        self.downloads[
            download_id
        ] = task

        result = await self.download_engine.download(
            media_url=media_url,
            output_name=filename
        )

        if result.get("success"):
            task.mark_completed()
        else:
            task.mark_failed(
                result.get(
                    "error",
                    "Unknown error"
                )
            )

        return result

    async def get_download_status(
        self,
        download_id: str
    ) -> dict:
        task = self.downloads.get(
            download_id
        )

        if not task:
            return {
                "error":
                    "Download not found"
            }

        return task.to_dict()

    async def get_download_progress(
        self,
        download_id: str
    ) -> dict:
        task = self.downloads.get(
            download_id
        )

        if not task:
            return {
                "progress": 0
            }

        return {
            "download_id":
                download_id,
            "status":
                task.status,
            "progress":
                task.progress
        }

    async def cancel_download(
        self,
        download_id: str
    ) -> dict:
        task = self.downloads.get(
            download_id
        )

        if not task:
            return {
                "cancelled": False
            }

        task.mark_failed(
            "Cancelled by user"
        )

        return {
            "cancelled": True
        }

    async def delete_download(
        self,
        download_id: str
    ) -> dict:
        removed = self.downloads.pop(
            download_id,
            None
        )

        return {
            "deleted":
                removed is not None
        }