from abc import ABC
from abc import abstractmethod
from pathlib import Path


class BaseDownloader(ABC):
    name: str = "BaseDownloader"

    @abstractmethod
    async def download(
        self,
        *,
        media_url: str,
        output_path: Path
    ) -> dict:
        raise NotImplementedError

    def build_result(
        self,
        *,
        success: bool,
        media_url: str,
        output_path: Path,
        file_size: int = 0,
        error: str | None = None
    ) -> dict:
        return {
            "success": success,
            "media_url": media_url,
            "output_path": str(output_path),
            "file_size": file_size,
            "error": error
        }