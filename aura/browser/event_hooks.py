from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class EventHooks:
    def __init__(self) -> None:
        self.events = []

    async def attach(
        self,
        page: Page
    ) -> None:
        page.on(
            "domcontentloaded",
            lambda: self._record_event(
                "domcontentloaded"
            )
        )

        page.on(
            "load",
            lambda: self._record_event(
                "load"
            )
        )

        page.on(
            "framenavigated",
            lambda frame: self._record_event(
                "framenavigated",
                {
                    "url": frame.url
                }
            )
        )

        page.on(
            "console",
            lambda message: self._record_event(
                "console",
                {
                    "type": message.type,
                    "text": message.text
                }
            )
        )

        page.on(
            "pageerror",
            lambda error: self._record_event(
                "pageerror",
                {
                    "error": str(error)
                }
            )
        )

    def _record_event(
        self,
        event_name: str,
        data: dict | None = None
    ) -> None:
        self.events.append(
            {
                "event": event_name,
                "data": data or {}
            }
        )

    def get_events(
        self
    ) -> list[dict]:
        return self.events

    def get_event_count(
        self
    ) -> int:
        return len(
            self.events
        )

    def get_console_messages(
        self
    ) -> list[dict]:
        return [
            event
            for event in self.events
            if event["event"] == "console"
        ]

    def get_errors(
        self
    ) -> list[dict]:
        return [
            event
            for event in self.events
            if event["event"] == "pageerror"
        ]

    def clear(
        self
    ) -> None:
        self.events.clear()

    def summary(
        self
    ) -> dict:
        return {
            "total_events": len(
                self.events
            ),
            "console_messages": len(
                self.get_console_messages()
            ),
            "errors": len(
                self.get_errors()
            )
        }