from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class BlobAnalysisSkill(BaseSkill):
    name = "BlobAnalysis"
    priority = 92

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
            blob_data = await page.evaluate(
                """
                () => {
                    const findings = [];

                    const videos =
                        document.querySelectorAll(
                            "video"
                        );

                    videos.forEach(video => {
                        const source =
                            video.currentSrc ||
                            video.src ||
                            "";

                        if (
                            source.startsWith(
                                "blob:"
                            )
                        ) {
                            findings.push({
                                type: "video",
                                src: source
                            });
                        }
                    });

                    const audios =
                        document.querySelectorAll(
                            "audio"
                        );

                    audios.forEach(audio => {
                        const source =
                            audio.currentSrc ||
                            audio.src ||
                            "";

                        if (
                            source.startsWith(
                                "blob:"
                            )
                        ) {
                            findings.push({
                                type: "audio",
                                src: source
                            });
                        }
                    });

                    return findings;
                }
                """
            )

            for item in blob_data:
                result.media_assets.append(
                    MediaAsset(
                        url=item["src"],
                        source="blob",
                        media_type=item["type"],
                        confidence=85.0
                    )
                )

            result.success = True

            result.findings[
                "blob_objects"
            ] = len(
                blob_data
            )

            result.findings[
                "blob_data"
            ] = blob_data

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result