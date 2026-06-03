from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class IframeAnalysisSkill(BaseSkill):
    name = "IframeAnalysis"
    priority = 85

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
            iframe_data = []

            for frame in page.frames:
                if frame == page.main_frame:
                    continue

                try:
                    frame_url = frame.url

                    html = await frame.content()

                    indicators = [
                        "video",
                        "player",
                        "jwplayer",
                        "videojs",
                        "hls.js",
                        "shaka",
                        ".m3u8",
                        ".mp4",
                        ".mpd"
                    ]

                    matches = [
                        indicator
                        for indicator in indicators
                        if indicator.lower()
                        in html.lower()
                    ]

                    iframe_data.append(
                        {
                            "url": frame_url,
                            "matches": matches,
                            "score": len(matches)
                        }
                    )

                    if matches:
                        result.media_assets.append(
                            MediaAsset(
                                url=frame_url,
                                source="iframe",
                                media_type="embedded",
                                confidence=min(
                                    50 + (
                                        len(matches)
                                        * 5
                                    ),
                                    95
                                )
                            )
                        )

                except Exception:
                    continue

            result.success = True

            result.findings[
                "iframe_count"
            ] = len(
                page.frames
            ) - 1

            result.findings[
                "iframe_analysis"
            ] = iframe_data

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result