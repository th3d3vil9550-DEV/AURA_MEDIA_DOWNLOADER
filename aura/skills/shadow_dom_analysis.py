from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class ShadowDOMAnalysisSkill(BaseSkill):
    name = "ShadowDOMAnalysis"
    priority = 82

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
            shadow_data = await page.evaluate(
                """
                () => {
                    const results = [];

                    const elements =
                        document.querySelectorAll("*");

                    elements.forEach(element => {
                        if (element.shadowRoot) {
                            results.push({
                                tag:
                                    element.tagName,
                                html:
                                    element.shadowRoot
                                        .innerHTML
                            });
                        }
                    });

                    return results;
                }
                """
            )

            indicators = [
                "video",
                "player",
                "jwplayer",
                "videojs",
                "hls",
                "shaka",
                ".m3u8",
                ".mp4",
                ".mpd"
            ]

            findings = []

            for root in shadow_data:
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
                            "tag":
                                root.get(
                                    "tag"
                                ),
                            "matches":
                                matches
                        }
                    )

                    result.media_assets.append(
                        MediaAsset(
                            url=url,
                            source="shadow_dom",
                            media_type="embedded",
                            confidence=70.0
                        )
                    )

            result.success = True

            result.findings[
                "shadow_roots"
            ] = len(
                shadow_data
            )

            result.findings[
                "shadow_findings"
            ] = findings

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result