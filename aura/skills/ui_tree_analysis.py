from skills.base_skill import BaseSkill

from models.skill_result import SkillResult


class UITreeAnalysisSkill(BaseSkill):
    name = "UITreeAnalysis"
    priority = 80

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
            analysis = await page.evaluate(
                """
                () => {
                    const indicators = {
                        playButtons: 0,
                        progressBars: 0,
                        volumeControls: 0,
                        fullscreenButtons: 0,
                        videoContainers: 0
                    };

                    const elements =
                        document.querySelectorAll("*");

                    elements.forEach(element => {
                        const text =
                            (
                                element.innerText || ""
                            ).toLowerCase();

                        const className =
                            (
                                element.className || ""
                            ).toString().toLowerCase();

                        const id =
                            (
                                element.id || ""
                            ).toLowerCase();

                        const combined =
                            text + " " +
                            className + " " +
                            id;

                        if (
                            combined.includes(
                                "play"
                            )
                        ) {
                            indicators.playButtons++;
                        }

                        if (
                            combined.includes(
                                "progress"
                            )
                        ) {
                            indicators.progressBars++;
                        }

                        if (
                            combined.includes(
                                "volume"
                            )
                        ) {
                            indicators.volumeControls++;
                        }

                        if (
                            combined.includes(
                                "fullscreen"
                            )
                        ) {
                            indicators.fullscreenButtons++;
                        }

                        if (
                            combined.includes(
                                "player"
                            )
                            ||
                            combined.includes(
                                "video"
                            )
                        ) {
                            indicators.videoContainers++;
                        }
                    });

                    return indicators;
                }
                """
            )

            score = 0

            score += (
                analysis["playButtons"] * 5
            )

            score += (
                analysis["progressBars"] * 10
            )

            score += (
                analysis["volumeControls"] * 10
            )

            score += (
                analysis["fullscreenButtons"] * 10
            )

            score += (
                analysis["videoContainers"] * 15
            )

            result.success = True

            result.findings[
                "ui_analysis"
            ] = analysis

            result.findings[
                "ui_confidence_score"
            ] = min(
                score,
                100
            )

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result