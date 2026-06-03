from browser.browser_manager import (
    BrowserManager
)
from browser.page_loader import (
    PageLoader
)
from browser.network_monitor import (
    NetworkMonitor
)
from browser.websocket_monitor import (
    WebSocketMonitor
)


class BrowserService:
    def __init__(self) -> None:
        self.browser_manager = (
            BrowserManager()
        )

        self.page_loader = (
            PageLoader()
        )

    async def open_page(
        self,
        url: str
    ) -> dict:
        context, page = (
            await self.browser_manager
            .create_page()
        )

        network_monitor = (
            NetworkMonitor()
        )

        websocket_monitor = (
            WebSocketMonitor()
        )

        await network_monitor.attach(
            page
        )

        await websocket_monitor.attach(
            page
        )

        loaded = (
            await self.page_loader.load(
                page,
                url
            )
        )

        return {
            "context": context,
            "page": page,
            "loaded": loaded,
            "network_monitor":
                network_monitor,
            "websocket_monitor":
                websocket_monitor
        }

    async def close_page(
        self,
        context
    ) -> None:
        await self.browser_manager\
            .close_context(
                context
            )

    async def shutdown(
        self
    ) -> None:
        await self.browser_manager\
            .stop()