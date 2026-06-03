import asyncio
from collections import deque


class DownloadQueue:
    def __init__(self) -> None:
        self.queue = deque()
        self.active_downloads = {}
        self.completed_downloads = {}
        self.failed_downloads = {}

        self._lock = asyncio.Lock()

    async def add(
        self,
        download_id: str,
        payload: dict
    ) -> None:
        async with self._lock:
            self.queue.append(
                {
                    "download_id": download_id,
                    "payload": payload
                }
            )

    async def get_next(
        self
    ) -> dict | None:
        async with self._lock:
            if not self.queue:
                return None

            return self.queue.popleft()

    async def mark_active(
        self,
        download_id: str,
        metadata: dict
    ) -> None:
        async with self._lock:
            self.active_downloads[
                download_id
            ] = metadata

    async def mark_completed(
        self,
        download_id: str,
        metadata: dict
    ) -> None:
        async with self._lock:
            self.active_downloads.pop(
                download_id,
                None
            )

            self.completed_downloads[
                download_id
            ] = metadata

    async def mark_failed(
        self,
        download_id: str,
        metadata: dict
    ) -> None:
        async with self._lock:
            self.active_downloads.pop(
                download_id,
                None
            )

            self.failed_downloads[
                download_id
            ] = metadata

    async def remove(
        self,
        download_id: str
    ) -> bool:
        async with self._lock:
            original_size = len(
                self.queue
            )

            self.queue = deque(
                item
                for item in self.queue
                if item["download_id"]
                != download_id
            )

            return (
                len(self.queue)
                != original_size
            )

    def size(
        self
    ) -> int:
        return len(
            self.queue
        )

    def stats(
        self
    ) -> dict:
        return {
            "queued": len(
                self.queue
            ),
            "active": len(
                self.active_downloads
            ),
            "completed": len(
                self.completed_downloads
            ),
            "failed": len(
                self.failed_downloads
            )
        }

    def clear(
        self
    ) -> None:
        self.queue.clear()
        self.active_downloads.clear()
        self.completed_downloads.clear()
        self.failed_downloads.clear()