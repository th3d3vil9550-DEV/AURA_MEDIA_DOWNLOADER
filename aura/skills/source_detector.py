from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class SourceDetectorSkill(BaseSkill):
    name = "SourceDetector"
    priority = 97

    async def run(
        self,
        *,
        url: str,
        browser_context: dict
    ) -> SkillResult:
        result = self.create_result()

        page = browser_context.get(
            "page"
        )

        if not page:
            result.success = False
            return result

        try:
            sources = await page.evaluate(
                """
                () => {
                    const discovered = [];

                    document
                        .querySelectorAll(
                            "video, audio, source"
                        )
                        .forEach(element => {
                            const src =
                                element.src ||
                                element.currentSrc ||
                                "";

                            if (src) {
                                discovered.push({
                                    tag:
                                        element.tagName,
                                    src: src
                                });
                            }
                        });

                    return discovered;
                }
                """
            )

            for source in sources:
                media_url = source.get(
                    "src",
                    ""
                )

                if not media_url:
                    continue

                result.media_assets.append(
                    MediaAsset(
                        url=media_url,
                        source="source_detector",
                        media_type=self._detect_type(
                            media_url
                        ),
                        confidence=90.0
                    )
                )

            result.success = True

            result.findings[
                "sources_found"
            ] = len(
                sources
            )

            result.findings[
                "sources"
            ] = sources

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result

    def _detect_type(
        self,
        url: str
    ) -> str:
        url = url.lower()

        if ".m3u8" in url:
            return "hls"

        if ".mpd" in url:
            return "dash"

        if ".mp4" in url:
            return "mp4"

        if ".webm" in url:
            return "webm"

        if ".mp3" in url:
            return "audio"

        return "unknown"