from dataclasses import dataclass
from dataclasses import field
from datetime import timezone
from datetime import datetime


@dataclass
class ApplicationState:
    initialized: bool = False

    running: bool = False

    startup_time: str | None = None

    active_scans: int = 0

    active_downloads: int = 0

    total_scans: int = 0

    total_downloads: int = 0

    metadata: dict = field(
        default_factory=dict
    )

    def mark_initialized(
        self
    ) -> None:
        self.initialized = True

        self.startup_time = (
            datetime.now(
                timezone.utc
            ).isoformat()
        )

    def mark_running(
        self
    ) -> None:
        self.running = True

    def mark_stopped(
        self
    ) -> None:
        self.running = False

    def scan_started(
        self
    ) -> None:
        self.active_scans += 1
        self.total_scans += 1

    def scan_finished(
        self
    ) -> None:
        self.active_scans = max(
            0,
            self.active_scans - 1
        )

    def download_started(
        self
    ) -> None:
        self.active_downloads += 1
        self.total_downloads += 1

    def download_finished(
        self
    ) -> None:
        self.active_downloads = max(
            0,
            self.active_downloads - 1
        )

    def to_dict(
        self
    ) -> dict:
        return {
            "initialized":
                self.initialized,
            "running":
                self.running,
            "startup_time":
                self.startup_time,
            "active_scans":
                self.active_scans,
            "active_downloads":
                self.active_downloads,
            "total_scans":
                self.total_scans,
            "total_downloads":
                self.total_downloads,
            "metadata":
                self.metadata
        }