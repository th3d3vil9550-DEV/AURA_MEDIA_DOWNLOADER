from datetime import timezone
from datetime import datetime


class Monitoring:
    def __init__(
        self
    ) -> None:
        self.metrics = {
            "scans": 0,
            "downloads": 0,
            "errors": 0,
            "startup_time":
                datetime.now(
                    timezone.utc
                ).isoformat()
        }

    def record_scan(
        self
    ) -> None:
        self.metrics[
            "scans"
        ] += 1

    def record_download(
        self
    ) -> None:
        self.metrics[
            "downloads"
        ] += 1

    def record_error(
        self
    ) -> None:
        self.metrics[
            "errors"
        ] += 1

    def snapshot(
        self
    ) -> dict:
        return dict(
            self.metrics
        )

    def reset(
        self
    ) -> None:
        scans = (
            self.metrics[
                "scans"
            ]
        )

        downloads = (
            self.metrics[
                "downloads"
            ]
        )

        self.metrics.clear()

        self.metrics = {
            "scans": scans,
            "downloads":
                downloads,
            "errors": 0,
            "startup_time":
                datetime.now(
                    timezone.utc
                ).isoformat()
        }