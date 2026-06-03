from dataclasses import dataclass
from dataclasses import field
from datetime import timezone
from datetime import datetime


@dataclass
class DownloadTask:
    download_id: str

    media_url: str

    output_path: str

    status: str = "queued"

    progress: float = 0.0

    downloaded_bytes: int = 0

    total_bytes: int = 0

    speed_bytes_per_second: float = 0.0

    created_at: str = field(
        default_factory=lambda: (
            datetime.now(timezone.utc).isoformat()
        )
    )

    started_at: str | None = None

    completed_at: str | None = None

    error: str | None = None

    metadata: dict = field(
        default_factory=dict
    )

    def mark_started(
        self
    ) -> None:
        self.status = "downloading"

        self.started_at = (
            datetime.now(timezone.utc).isoformat()
        )

    def mark_completed(
        self
    ) -> None:
        self.status = "completed"

        self.progress = 100.0

        self.completed_at = (
            datetime.now(timezone.utc).isoformat()
        )

    def mark_failed(
        self,
        error: str
    ) -> None:
        self.status = "failed"

        self.error = error

        self.completed_at = (
            datetime.now(timezone.utc).isoformat()
        )

    def update_progress(
        self,
        downloaded_bytes: int,
        total_bytes: int
    ) -> None:
        self.downloaded_bytes = (
            downloaded_bytes
        )

        self.total_bytes = total_bytes

        if total_bytes > 0:
            self.progress = round(
                (
                    downloaded_bytes
                    / total_bytes
                ) * 100,
                2
            )

    def to_dict(
        self
    ) -> dict:
        return {
            "download_id": self.download_id,
            "media_url": self.media_url,
            "output_path": self.output_path,
            "status": self.status,
            "progress": self.progress,
            "downloaded_bytes": self.downloaded_bytes,
            "total_bytes": self.total_bytes,
            "speed_bytes_per_second":
                self.speed_bytes_per_second,
            "created_at": self.created_at,
            "started_at": self.started_at,
            "completed_at": self.completed_at,
            "error": self.error,
            "metadata": self.metadata
        }