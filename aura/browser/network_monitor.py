from collections import defaultdict

from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class NetworkMonitor:
    def __init__(self) -> None:
        self.requests = []
        self.responses = []

        self.media_requests = []
        self.media_responses = []

        self.content_type_map = defaultdict(list)

    async def attach(
        self,
        page: Page
    ) -> None:
        page.on(
            "request",
            self._handle_request
        )

        page.on(
            "response",
            self._handle_response
        )

    async def _handle_request(
        self,
        request
    ) -> None:
        try:
            request_data = {
                "url": request.url,
                "method": request.method,
                "resource_type": request.resource_type,
                "headers": request.headers
            }

            self.requests.append(
                request_data
            )

            if self._is_media_url(
                request.url
            ):
                self.media_requests.append(
                    request_data
                )

        except Exception as exc:
            logger.exception(
                "Request monitoring failed",
                exc_info=exc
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
                "headers": headers,
                "content_type": content_type
            }

            self.responses.append(
                response_data
            )

            self.content_type_map[
                content_type
            ].append(response.url)

            if (
                self._is_media_url(
                    response.url
                )
                or self._is_media_content_type(
                    content_type
                )
            ):
                self.media_responses.append(
                    response_data
                )

        except Exception as exc:
            logger.exception(
                "Response monitoring failed",
                exc_info=exc
            )

    def _is_media_url(
        self,
        url: str
    ) -> bool:
        url = url.lower()

        patterns = [
            ".mp4",
            ".webm",
            ".m3u8",
            ".mpd",
            ".ts",
            ".m4s",
            ".aac",
            ".mp3",
            ".m4a",
            "/playlist",
            "/manifest",
            "/stream",
            "/video"
        ]

        return any(
            pattern in url
            for pattern in patterns
        )

    def _is_media_content_type(
        self,
        content_type: str
    ) -> bool:
        content_type = content_type.lower()

        media_types = [
            "video/",
            "audio/",
            "application/vnd.apple.mpegurl",
            "application/x-mpegurl",
            "application/dash+xml"
        ]

        return any(
            media_type in content_type
            for media_type in media_types
        )

    def get_media_urls(
        self
    ) -> list[str]:
        urls = set()

        for item in self.media_requests:
            urls.add(
                item["url"]
            )

        for item in self.media_responses:
            urls.add(
                item["url"]
            )

        return list(urls)

    def get_media_responses(
        self
    ) -> list[dict]:
        return self.media_responses

    def get_requests(
        self
    ) -> list[dict]:
        return self.requests

    def get_responses(
        self
    ) -> list[dict]:
        return self.responses

    def clear(self) -> None:
        self.requests.clear()
        self.responses.clear()

        self.media_requests.clear()
        self.media_responses.clear()

        self.content_type_map.clear()

    def summary(
        self
    ) -> dict:
        return {
            "requests": len(self.requests),
            "responses": len(self.responses),
            "media_requests": len(
                self.media_requests
            ),
            "media_responses": len(
                self.media_responses
            ),
            "unique_media_urls": len(
                self.get_media_urls()
            )
        }