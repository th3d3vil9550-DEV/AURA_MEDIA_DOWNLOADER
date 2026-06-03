import asyncio
from pathlib import Path
from urllib.parse import urlparse

from app.config import settings
from app.logging_config import get_logger

from downloaders.mp4_downloader import MP4Downloader
from downloaders.hls_downloader import HLSDownloader
from downloaders.dash_downloader import DASHDownloader


logger = get_logger(__name__)


class DownloadEngine:
    def __init__(self) -> None:
        self.mp4_downloader = MP4Downloader()
        self.hls_downloader = HLSDownloader()
        self.dash_downloader = DASHDownloader()

        self.active_downloads: dict = {}
        self.download_queue: asyncio.Queue = asyncio.Queue()

    async def download(
        self,
        *,
        media_url: str,
        output_name: str | None = None
    ) -> dict:
        media_url = media_url.strip()

        if not output_name:
            output_name = self._generate_filename(media_url)

        output_path = settings.DOWNLOAD_DIR / output_name

        downloader = self._select_downloader(media_url)

        result = await downloader.download(
            media_url=media_url,
            output_path=output_path
        )

        return result

    async def enqueue(
        self,
        *,
        media_url: str,
        output_name: str | None = None
    ) -> None:
        await self.download_queue.put(
            {
                "media_url": media_url,
                "output_name": output_name
            }
        )

    async def process_queue(self) -> None:
        while True:
            task = await self.download_queue.get()

            try:
                await self.download(
                    media_url=task["media_url"],
                    output_name=task.get("output_name")
                )
            except Exception as exc:
                logger.exception(
                    "Download failed",
                    exc_info=exc
                )

            self.download_queue.task_done()

    def _select_downloader(self, media_url: str):
        # FIX: use proper URL path parsing instead of naive string search
        try:
            parsed = urlparse(media_url)
            path = parsed.path.lower()
        except Exception:
            path = media_url.lower()

        if path.endswith(".m3u8") or "/hls/" in path:
            return self.hls_downloader

        if path.endswith(".mpd") or "/dash/" in path:
            return self.dash_downloader

        return self.mp4_downloader

    def _generate_filename(self, media_url: str) -> str:
        try:
            parsed = urlparse(media_url)
            filename = parsed.path.split("/")[-1].strip()
        except Exception:
            filename = ""

        if filename:
            return filename

        return "aura_download.bin"

    def get_queue_size(self) -> int:
        return self.download_queue.qsize()

    def get_active_downloads(self) -> dict:
        return self.active_downloads

    def register_download(
        self,
        download_id: str,
        metadata: dict
    ) -> None:
        self.active_downloads[download_id] = metadata

    def unregister_download(
        self,
        download_id: str
    ) -> None:
        self.active_downloads.pop(download_id, None)

    def download_exists(self, file_path: Path) -> bool:
        return file_path.exists()
