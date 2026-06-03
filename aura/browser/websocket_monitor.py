from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class WebSocketMonitor:
    def __init__(self) -> None:
        self.websockets = []
        self.messages = []

    async def attach(
        self,
        page: Page
    ) -> None:
        page.on(
            "websocket",
            self._handle_websocket
        )

    def _handle_websocket(
        self,
        websocket
    ) -> None:
        try:
            socket_data = {
                "url": websocket.url
            }

            self.websockets.append(
                socket_data
            )

            websocket.on(
                "framereceived",
                lambda payload:
                self._record_message(
                    websocket.url,
                    "received",
                    payload
                )
            )

            websocket.on(
                "framesent",
                lambda payload:
                self._record_message(
                    websocket.url,
                    "sent",
                    payload
                )
            )

        except Exception as exc:
            logger.exception(
                "WebSocket monitoring failed",
                exc_info=exc
            )

    def _record_message(
        self,
        url: str,
        direction: str,
        payload
    ) -> None:
        try:
            self.messages.append(
                {
                    "url": url,
                    "direction": direction,
                    "payload": str(payload)
                }
            )

        except Exception:
            pass

    def get_websockets(
        self
    ) -> list[dict]:
        return self.websockets

    def get_messages(
        self
    ) -> list[dict]:
        return self.messages

    def find_media_related(
        self
    ) -> list[dict]:
        keywords = [
            "video",
            "stream",
            "media",
            "playlist",
            "manifest",
            "m3u8",
            "mpd"
        ]

        matches = []

        for message in self.messages:
            payload = message[
                "payload"
            ].lower()

            if any(
                keyword in payload
                for keyword in keywords
            ):
                matches.append(
                    message
                )

        return matches

    def clear(
        self
    ) -> None:
        self.websockets.clear()
        self.messages.clear()

    def summary(
        self
    ) -> dict:
        return {
            "websockets": len(
                self.websockets
            ),
            "messages": len(
                self.messages
            ),
            "media_related": len(
                self.find_media_related()
            )
        }