import asyncio

from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class PageLoader:
    async def load(
        self,
        page: Page,
        url: str,
        *,
        wait_until: str = "networkidle",
        extra_wait_ms: int = 2000
    ) -> bool:
        try:
            logger.info(
                "Loading page: %s",
                url
            )

            await page.goto(
                url,
                wait_until=wait_until
            )

            if extra_wait_ms > 0:
                await page.wait_for_timeout(
                    extra_wait_ms
                )

            return True

        except Exception as exc:
            logger.exception(
                "Page load failed",
                exc_info=exc
            )

            return False

    async def scroll_to_bottom(
        self,
        page: Page,
        *,
        delay_ms: int = 1000,
        max_scrolls: int = 20
    ) -> None:
        previous_height = 0

        for _ in range(max_scrolls):
            current_height = await page.evaluate(
                """
                () => document.body.scrollHeight
                """
            )

            if current_height == previous_height:
                break

            previous_height = current_height

            await page.evaluate(
                """
                () => {
                    window.scrollTo(
                        0,
                        document.body.scrollHeight
                    );
                }
                """
            )

            await page.wait_for_timeout(
                delay_ms
            )

    async def trigger_media_playback(
        self,
        page: Page
    ) -> None:
        try:
            await page.evaluate(
                """
                () => {
                    const videos =
                        document.querySelectorAll(
                            "video"
                        );

                    videos.forEach(video => {
                        try {
                            video.muted = true;
                            video.play();
                        } catch (e) {}
                    });
                }
                """
            )

            await page.wait_for_timeout(
                3000
            )

        except Exception:
            pass

    async def wait_for_network_settle(
        self,
        page: Page,
        seconds: int = 3
    ) -> None:
        await asyncio.sleep(seconds)

    async def get_html(
        self,
        page: Page
    ) -> str:
        return await page.content()

    async def get_text(
        self,
        page: Page
    ) -> str:
        try:
            return await page.evaluate(
                """
                () => document.body.innerText
                """
            )
        except Exception:
            return ""

    async def get_title(
        self,
        page: Page
    ) -> str:
        try:
            return await page.title()
        except Exception:
            return ""

    async def get_url(
        self,
        page: Page
    ) -> str:
        return page.url