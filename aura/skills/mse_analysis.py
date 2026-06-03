from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class MSEAnalysisSkill(BaseSkill):
    name = "MSEAnalysis"
    priority = 96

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
            mse_data = await page.evaluate(
                """
                () => {
                    const result = {
                        mediaSourceAvailable: false,
                        sourceBufferAvailable: false,
                        blobVideoCount: 0,
                        videoCount: 0
                    };

                    try {
                        result.mediaSourceAvailable =
                            typeof MediaSource !==
                            "undefined";
                    } catch(e){}

                    try {
                        result.sourceBufferAvailable =
                            typeof SourceBuffer !==
                            "undefined";
                    } catch(e){}

                    try {
                        const videos =
                            document.querySelectorAll(
                                "video"
                            );

                        result.videoCount =
                            videos.length;

                        videos.forEach(video => {
                            const src =
                                video.currentSrc ||
                                video.src ||
                                "";

                            if(
                                src.startsWith(
                                    "blob:"
                                )
                            ){
                                result.blobVideoCount++;
                            }
                        });
                    } catch(e){}

                    return result;
                }
                """
            )

            confidence = 0.0

            if mse_data.get(
                "mediaSourceAvailable"
            ):
                confidence += 40

            if mse_data.get(
                "sourceBufferAvailable"
            ):
                confidence += 30

            if mse_data.get(
                "blobVideoCount",
                0
            ) > 0:
                confidence += 30

            if confidence > 0:
                result.media_assets.append(
                    MediaAsset(
                        url=url,
                        source="mse",
                        media_type="stream",
                        confidence=min(
                            confidence,
                            100.0
                        )
                    )
                )

            result.success = True

            result.findings[
                "mse_data"
            ] = mse_data

            result.findings[
                "mse_detected"
            ] = confidence > 0

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result