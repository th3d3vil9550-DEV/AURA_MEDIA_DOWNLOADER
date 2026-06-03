import shutil

from production.healthcheck import (
    HealthCheck
)


class StartupChecks:
    def __init__(
        self
    ) -> None:
        self.healthcheck = (
            HealthCheck()
        )

    def run(
        self
    ) -> dict:
        results = {
            "health":
                self.healthcheck.run(),
            "ffmpeg":
                self._check_ffmpeg(),
            "ffprobe":
                self._check_ffprobe(),
            "python":
                self._check_python()
        }

        results["ready"] = all(
            [
                results["health"][
                    "healthy"
                ],
                results["ffmpeg"],
                results["ffprobe"],
                results["python"]
            ]
        )

        return results

    def _check_ffmpeg(
        self
    ) -> bool:
        return (
            shutil.which(
                "ffmpeg"
            )
            is not None
        )

    def _check_ffprobe(
        self
    ) -> bool:
        return (
            shutil.which(
                "ffprobe"
            )
            is not None
        )

    def _check_python(
        self
    ) -> bool:
        return True