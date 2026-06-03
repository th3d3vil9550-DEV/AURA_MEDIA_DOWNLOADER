from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class DOMAnalysisSkill(BaseSkill):
    name = "DOMAnalysis"
    priority = 90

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
            media_elements = await page.evaluate(
                """
                () => {
                    const assets = [];

                    document
                        .querySelectorAll(
                            "video, audio, source"
                        )
                        .forEach(element => {
                            assets.push({
                                tag: element.tagName,
                                src:
                                    element.src ||
                                    element.currentSrc ||
                                    ""
                            });
                        });

                    return assets;
                }
                """
            )

            for item in media_elements:
                src = item.get(
                    "src",
                    ""
                )

                if not src:
                    continue

                asset = MediaAsset(
                    url=src,
                    source="dom",
                    media_type="unknown",
                    confidence=75.0
                )

                result.media_assets.append(
                    asset
                )

            result.success = True
            result.findings[
                "media_elements_found"
            ] = len(media_elements)

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result