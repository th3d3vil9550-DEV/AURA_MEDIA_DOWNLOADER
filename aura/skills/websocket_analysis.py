from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class WebSocketAnalysisSkill(BaseSkill):
    name = "WebSocketAnalysis"
    priority = 75

    MEDIA_KEYWORDS = [
        "video",
        "stream",
        "media",
        "playlist",
        "manifest",
        "m3u8",
        "mpd",
        ".mp4",
        ".webm"
    ]

    async def run(
        self,
        *,
        url: str,
        browser_context: dict
    ) -> SkillResult:
        result = self.create_result()

        websocket_monitor = browser_context.get(
            "websocket_monitor"
        )

        if not websocket_monitor:
            result.success = False
            result.errors.append(
                "WebSocket monitor unavailable"
            )
            return result

        try:
            messages = (
                websocket_monitor.get_messages()
            )

            matches = []

            for message in messages:
                payload = (
                    message.get(
                        "payload",
                        ""
                    )
                    .lower()
                )

                found_keywords = [
                    keyword
                    for keyword in self.MEDIA_KEYWORDS
                    if keyword in payload
                ]

                if found_keywords:
                    matches.append(
                        {
                            "url": message.get(
                                "url"
                            ),
                            "keywords": found_keywords,
                            "direction": message.get(
                                "direction"
                            )
                        }
                    )

                    result.media_assets.append(
                        MediaAsset(
                            url=message.get(
                                "url",
                                url
                            ),
                            source="websocket",
                            media_type="stream",
                            confidence=65.0
                        )
                    )

            result.success = True

            result.findings[
                "websocket_count"
            ] = len(
                websocket_monitor.get_websockets()
            )

            result.findings[
                "message_count"
            ] = len(
                messages
            )

            result.findings[
                "matches"
            ] = matches

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result