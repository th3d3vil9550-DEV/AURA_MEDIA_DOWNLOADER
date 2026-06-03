from skills.base_skill import BaseSkill

from models.skill_result import SkillResult


class StreamClassifierSkill(BaseSkill):
    name = "StreamClassifier"
    priority = 99

    async def run(
        self,
        *,
        url: str,
        browser_context: dict
    ) -> SkillResult:
        result = self.create_result()

        network_monitor = browser_context.get(
            "network_monitor"
        )

        if not network_monitor:
            result.success = False
            result.errors.append(
                "Network monitor unavailable"
            )
            return result

        try:
            classifications = []

            media_urls = (
                network_monitor.get_media_urls()
            )

            for media_url in media_urls:
                stream_type = self._classify(
                    media_url
                )

                classifications.append(
                    {
                        "url": media_url,
                        "type": stream_type
                    }
                )

            result.success = True

            result.findings[
                "streams"
            ] = classifications

            result.findings[
                "total_streams"
            ] = len(
                classifications
            )

            result.findings[
                "hls_streams"
            ] = len(
                [
                    item
                    for item in classifications
                    if item["type"] == "hls"
                ]
            )

            result.findings[
                "dash_streams"
            ] = len(
                [
                    item
                    for item in classifications
                    if item["type"] == "dash"
                ]
            )

            result.findings[
                "direct_streams"
            ] = len(
                [
                    item
                    for item in classifications
                    if item["type"] == "direct"
                ]
            )

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result

    def _classify(
        self,
        media_url: str
    ) -> str:
        media_url = media_url.lower()

        if ".m3u8" in media_url:
            return "hls"

        if ".mpd" in media_url:
            return "dash"

        if any(
            ext in media_url
            for ext in [
                ".mp4",
                ".webm",
                ".mp3",
                ".m4a"
            ]
        ):
            return "direct"

        if any(
            ext in media_url
            for ext in [
                ".ts",
                ".m4s"
            ]
        ):
            return "segment"

        return "unknown"