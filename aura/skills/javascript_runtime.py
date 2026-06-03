from skills.base_skill import BaseSkill

from models.skill_result import SkillResult


class JavaScriptRuntimeSkill(BaseSkill):
    name = "JavaScriptRuntime"
    priority = 88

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
            runtime_data = await page.evaluate(
                """
                () => {
                    const data = {
                        mediaSource: false,
                        sourceBuffer: false,
                        videoCount: 0,
                        audioCount: 0,
                        scripts: [],
                        frameworks: []
                    };

                    try {
                        data.mediaSource =
                            typeof MediaSource !==
                            "undefined";
                    } catch(e){}

                    try {
                        data.sourceBuffer =
                            typeof SourceBuffer !==
                            "undefined";
                    } catch(e){}

                    try {
                        data.videoCount =
                            document.querySelectorAll(
                                "video"
                            ).length;
                    } catch(e){}

                    try {
                        data.audioCount =
                            document.querySelectorAll(
                                "audio"
                            ).length;
                    } catch(e){}

                    try {
                        document
                            .querySelectorAll(
                                "script"
                            )
                            .forEach(script => {
                                const src =
                                    script.src || "";

                                if(src){
                                    data.scripts.push(
                                        src
                                    );
                                }
                            });
                    } catch(e){}

                    try {
                        if(window.React)
                            data.frameworks.push(
                                "React"
                            );
                    } catch(e){}

                    try {
                        if(window.Vue)
                            data.frameworks.push(
                                "Vue"
                            );
                    } catch(e){}

                    try {
                        if(window.angular)
                            data.frameworks.push(
                                "Angular"
                            );
                    } catch(e){}

                    return data;
                }
                """
            )

            result.success = True

            result.findings[
                "runtime"
            ] = runtime_data

            result.findings[
                "uses_mse"
            ] = (
                runtime_data.get(
                    "mediaSource",
                    False
                )
            )

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result