from playwright.async_api import Page

from app.logging_config import get_logger


logger = get_logger(__name__)


class ShadowDOMHandler:
    async def get_shadow_hosts(
        self,
        page: Page
    ) -> list[dict]:
        try:
            return await page.evaluate(
                """
                () => {
                    const hosts = [];

                    const elements =
                        document.querySelectorAll("*");

                    elements.forEach(element => {
                        if (element.shadowRoot) {
                            hosts.push({
                                tag: element.tagName,
                                id: element.id || "",
                                className:
                                    element.className || ""
                            });
                        }
                    });

                    return hosts;
                }
                """
            )

        except Exception as exc:
            logger.exception(
                "Shadow host detection failed",
                exc_info=exc
            )

            return []

    async def extract_shadow_content(
        self,
        page: Page
    ) -> list[dict]:
        try:
            return await page.evaluate(
                """
                () => {
                    const results = [];

                    const elements =
                        document.querySelectorAll("*");

                    elements.forEach(element => {
                        if (element.shadowRoot) {
                            results.push({
                                tag: element.tagName,
                                html:
                                    element.shadowRoot.innerHTML
                            });
                        }
                    });

                    return results;
                }
                """
            )

        except Exception as exc:
            logger.exception(
                "Shadow content extraction failed",
                exc_info=exc
            )

            return []

    async def search_media_indicators(
        self,
        page: Page
    ) -> list[dict]:
        indicators = [
            "video",
            "audio",
            "player",
            "jwplayer",
            "videojs",
            "hls",
            "shaka",
            "media"
        ]

        findings = []

        try:
            shadow_roots = (
                await self.extract_shadow_content(
                    page
                )
            )

            for root in shadow_roots:
                html = root.get(
                    "html",
                    ""
                ).lower()

                matches = [
                    indicator
                    for indicator in indicators
                    if indicator in html
                ]

                if matches:
                    findings.append(
                        {
                            "tag": root.get(
                                "tag"
                            ),
                            "matches": matches
                        }
                    )

        except Exception as exc:
            logger.exception(
                "Shadow media analysis failed",
                exc_info=exc
            )

        return findings

    async def has_shadow_dom(
        self,
        page: Page
    ) -> bool:
        hosts = await self.get_shadow_hosts(
            page
        )

        return len(hosts) > 0

    async def count_shadow_roots(
        self,
        page: Page
    ) -> int:
        hosts = await self.get_shadow_hosts(
            page
        )

        return len(hosts)