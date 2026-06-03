from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class ResponseInterceptor:
    def __init__(self) -> None:
        self.responses = []
        self.media_responses = []

    async def attach(
        self,
        page: Page
    ) -> None:
        page.on(
            "response",
            self._handle_response
        )

    async def _handle_response(
        self,
        response
    ) -> None:
        try:
            headers = await response.all_headers()

            content_type = headers.get(
                "content-type",
                ""
            )

            response_data = {
                "url": response.url,
                "status": response.status,
                "content_type": content_type,
                "headers": headers
            }

            self.responses.append(
                response_data
            )

            if self._is_media_response(
                response.url,
                content_type
            ):
                self.media_responses.append(
                    response_data
                )

        except Exception as exc:
            logger.exception(
                "Response interception failed",
                exc_info=exc
            )

    def _is_media_response(
        self,
        url: str,
        content_type: str
    ) -> bool:
        url = url.lower()
        content_type = content_type.lower()

        media_patterns = [
            ".mp4",
            ".webm",
            ".m3u8",
            ".mpd",
            ".ts",
            ".m4s",
            ".aac",
            ".mp3",
            ".m4a"
        ]

        media_content_types = [
            "video/",
            "audio/",
            "application/vnd.apple.mpegurl",
            "application/x-mpegurl",
            "application/dash+xml"
        ]

        return (
            any(
                pattern in url
                for pattern in media_patterns
            )
            or
            any(
                media_type in content_type
                for media_type in media_content_types
            )
        )

    def get_all(
        self
    ) -> list[dict]:
        return self.responses

    def get_media(
        self
    ) -> list[dict]:
        return self.media_responses

    def get_by_status(
        self,
        status_code: int
    ) -> list[dict]:
        return [
            response
            for response in self.responses
            if response["status"] == status_code
        ]

    def clear(
        self
    ) -> None:
        self.responses.clear()
        self.media_responses.clear()

    def summary(
        self
    ) -> dict:
        return {
            "responses": len(
                self.responses
            ),
            "media_responses": len(
                self.media_responses
            )
        }