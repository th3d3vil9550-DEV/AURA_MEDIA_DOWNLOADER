from playwright.async_api import Frame
from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class IframeHandler:
    async def get_all_frames(
        self,
        page: Page
    ) -> list[Frame]:
        try:
            return page.frames
        except Exception as exc:
            logger.exception(
                "Failed to get frames",
                exc_info=exc
            )
            return []

    async def get_frame_urls(
        self,
        page: Page
    ) -> list[str]:
        urls = []

        try:
            for frame in page.frames:
                if frame.url:
                    urls.append(
                        frame.url
                    )

        except Exception as exc:
            logger.exception(
                "Failed to get frame URLs",
                exc_info=exc
            )

        return urls

    async def find_media_frames(
        self,
        page: Page
    ) -> list[dict]:
        media_frames = []

        try:
            for frame in page.frames:
                html = await frame.content()

                indicators = [
                    "<video",
                    ".m3u8",
                    ".mp4",
                    "jwplayer",
                    "videojs",
                    "hls.js",
                    "shaka"
                ]

                score = sum(
                    1
                    for indicator in indicators
                    if indicator.lower()
                    in html.lower()
                )

                if score > 0:
                    media_frames.append(
                        {
                            "url": frame.url,
                            "score": score
                        }
                    )

        except Exception as exc:
            logger.exception(
                "Media frame detection failed",
                exc_info=exc
            )

        return media_frames

    async def get_frame_html(
        self,
        frame: Frame
    ) -> str:
        try:
            return await frame.content()
        except Exception:
            return ""

    async def get_main_frame(
        self,
        page: Page
    ) -> Frame:
        return page.main_frame

    async def count_frames(
        self,
        page: Page
    ) -> int:
        return len(page.frames)

    async def has_iframes(
        self,
        page: Page
    ) -> bool:
        return len(page.frames) > 1