from skills.base_skill import BaseSkill

from models.skill_result import SkillResult


class MetadataExtractorSkill(BaseSkill):
    name = "MetadataExtractor"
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
            result.errors.append(
                "Page unavailable"
            )
            return result

        try:
            metadata = await page.evaluate(
                """
                () => {
                    const data = {
                        title: document.title,
                        videos: [],
                        audios: []
                    };

                    document
                        .querySelectorAll("video")
                        .forEach(video => {
                            data.videos.push({
                                src:
                                    video.currentSrc ||
                                    video.src ||
                                    "",
                                poster:
                                    video.poster ||
                                    "",
                                duration:
                                    video.duration || 0,
                                width:
                                    video.videoWidth || 0,
                                height:
                                    video.videoHeight || 0
                            });
                        });

                    document
                        .querySelectorAll("audio")
                        .forEach(audio => {
                            data.audios.push({
                                src:
                                    audio.currentSrc ||
                                    audio.src ||
                                    "",
                                duration:
                                    audio.duration || 0
                            });
                        });

                    return data;
                }
                """
            )

            result.success = True

            result.findings[
                "metadata"
            ] = metadata

            result.findings[
                "video_count"
            ] = len(
                metadata.get(
                    "videos",
                    []
                )
            )

            result.findings[
                "audio_count"
            ] = len(
                metadata.get(
                    "audios",
                    []
                )
            )

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result