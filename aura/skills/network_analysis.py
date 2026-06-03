from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class NetworkAnalysisSkill(BaseSkill):
    name = "NetworkAnalysis"
    priority = 100

    MEDIA_PATTERNS = {
        ".mp4": "mp4",
        ".webm": "webm",
        ".m3u8": "hls",
        ".mpd": "dash",
        ".mp3": "audio",
        ".m4a": "audio",
        ".aac": "audio",
        ".ts": "segment",
        ".m4s": "segment"
    }

    async def run(
        self,
        *,
        url: str,
        browser_context: dict
    ) -> SkillResult:
        result = self.create_result()

        monitor = browser_context.get(
            "network_monitor"
        )

        if not monitor:
            result.success = False
            result.errors.append(
                "Network monitor unavailable"
            )
            return result

        try:
            media_urls = (
                monitor.get_media_urls()
            )

            discovered = set()

            for media_url in media_urls:
                media_type = self._detect_type(
                    media_url
                )

                if media_url in discovered:
                    continue

                discovered.add(
                    media_url
                )

                confidence = (
                    self._calculate_confidence(
                        media_url,
                        media_type
                    )
                )

                asset = MediaAsset(
                    url=media_url,
                    source="network",
                    media_type=media_type,
                    confidence=confidence
                )

                result.media_assets.append(
                    asset
                )

            result.success = True

            result.findings[
                "media_found"
            ] = len(
                result.media_assets
            )

            result.findings[
                "unique_urls"
            ] = len(
                discovered
            )

            result.findings[
                "network_summary"
            ] = monitor.summary()

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result

    def _detect_type(
        self,
        url: str
    ) -> str:
        url = url.lower()

        for pattern, media_type in (
            self.MEDIA_PATTERNS.items()
        ):
            if pattern in url:
                return media_type

        return "unknown"

    def _calculate_confidence(
        self,
        media_url: str,
        media_type: str
    ) -> float:
        if media_type == "hls":
            return 95.0

        if media_type == "dash":
            return 95.0

        if media_type == "mp4":
            return 90.0

        if media_type == "webm":
            return 90.0

        if media_type == "audio":
            return 85.0

        if media_type == "segment":
            return 70.0

        return 50.0