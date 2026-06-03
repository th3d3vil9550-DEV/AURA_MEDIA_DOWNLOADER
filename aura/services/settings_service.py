from app.config import settings


class SettingsService:
    async def get_settings(
        self
    ) -> dict:
        return {
            "app_name":
                settings.APP_NAME,
            "app_version":
                settings.APP_VERSION,
            "debug":
                settings.DEBUG,
            "download_dir":
                str(
                    settings.DOWNLOAD_DIR
                ),
            "report_dir":
                str(
                    settings.REPORT_DIR
                ),
            "playwright_headless":
                settings.PLAYWRIGHT_HEADLESS,
            "playwright_timeout":
                settings.PLAYWRIGHT_TIMEOUT,
            "max_concurrent_downloads":
                settings.MAX_CONCURRENT_DOWNLOADS,
            "request_timeout":
                settings.REQUEST_TIMEOUT
        }

    async def update_settings(
        self,
        payload: dict
    ) -> dict:
        updated = {}

        for key, value in (
            payload.items()
        ):
            if hasattr(
                settings,
                key
            ):
                setattr(
                    settings,
                    key,
                    value
                )

                updated[key] = value

        return {
            "updated":
                updated
        }

    async def reset_settings(
        self
    ) -> dict:
        return {
            "success": True,
            "message":
                "Settings reset requires restart"
        }