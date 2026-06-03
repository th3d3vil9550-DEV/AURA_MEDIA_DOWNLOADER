from pathlib import Path

from app.config import settings


class HealthCheck:
    def run(
        self
    ) -> dict:
        checks = {
            "data_directory":
                self._check_directory(
                    settings.DATA_DIR
                ),
            "download_directory":
                self._check_directory(
                    settings.DOWNLOAD_DIR
                ),
            "report_directory":
                self._check_directory(
                    settings.REPORT_DIR
                ),
            "database":
                self._check_database()
        }

        overall_status = all(
            checks.values()
        )

        return {
            "healthy":
                overall_status,
            "checks":
                checks
        }

    def _check_directory(
        self,
        path: Path
    ) -> bool:
        try:
            path.mkdir(
                parents=True,
                exist_ok=True
            )

            return path.exists()

        except Exception:
            return False

    def _check_database(
        self
    ) -> bool:
        try:
            database_file = (
                settings.DATA_DIR
                /
                "aura_media_downloader.db"
            )

            return (
                database_file.exists()
                or
                settings.DATA_DIR.exists()
            )

        except Exception:
            return False