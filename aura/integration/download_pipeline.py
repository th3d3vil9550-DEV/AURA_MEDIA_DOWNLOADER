from pathlib import Path

from integration.media_pipeline import (
    MediaPipeline
)

from services.download_service import (
    DownloadService
)

from models.scan_result import (
    ScanResult
)


class DownloadPipeline:
    def __init__(
        self
    ) -> None:
        self.media_pipeline = (
            MediaPipeline()
        )

        self.download_service = (
            DownloadService()
        )

    async def execute(
        self,
        scan_result: ScanResult,
        download_id: str,
        output_directory: str
    ) -> dict:
        processed = (
            await self.media_pipeline
            .process(
                scan_result
            )
        )

        candidate = (
            self.media_pipeline
            .best_candidate(
                processed
            )
        )

        if not candidate:
            return {
                "success": False,
                "error":
                    "No media found"
            }

        filename = (
            Path(
                output_directory
            )
            /
            "downloaded_media"
        )

        return await self.download_service\
            .start_download(
                download_id=
                    download_id,
                media_url=
                    candidate.url,
                filename=
                    str(filename)
            )