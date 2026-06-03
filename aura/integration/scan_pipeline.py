from core.engine import AuraEngine

from integration.media_pipeline import (
    MediaPipeline
)

from services.browser_service import (
    BrowserService
)


class ScanPipeline:
    def __init__(
        self
    ) -> None:
        self.engine = AuraEngine()

        self.browser_service = (
            BrowserService()
        )

        self.media_pipeline = (
            MediaPipeline()
        )

    async def execute(
        self,
        url: str
    ):
        browser_session = (
            await self.browser_service
            .open_page(url)
        )

        try:
            browser_context = {
                "page":
                    browser_session[
                        "page"
                    ],
                "context":
                    browser_session[
                        "context"
                    ],
                "network_monitor":
                    browser_session[
                        "network_monitor"
                    ],
                "websocket_monitor":
                    browser_session[
                        "websocket_monitor"
                    ]
            }

            scan_result = (
                await self.engine.analyze(
                    url=url,
                    browser_context=
                        browser_context
                )
            )

            scan_result = (
                await self.media_pipeline
                .process(
                    scan_result
                )
            )

            return scan_result

        finally:
            await self.browser_service\
                .close_page(
                    browser_session[
                        "context"
                    ]
                )