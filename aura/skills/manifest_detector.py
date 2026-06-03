from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class ManifestDetectorSkill(BaseSkill):
    name = "ManifestDetector"
    priority = 98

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
            manifests = []

            media_urls = (
                network_monitor.get_media_urls()
            )

            for media_url in media_urls:
                media_url_lower = (
                    media_url.lower()
                )

                manifest_type = None

                if ".m3u8" in media_url_lower:
                    manifest_type = "hls"

                elif ".mpd" in media_url_lower:
                    manifest_type = "dash"

                if not manifest_type:
                    continue

                manifests.append(
                    {
                        "url": media_url,
                        "type": manifest_type
                    }
                )

                result.media_assets.append(
                    MediaAsset(
                        url=media_url,
                        source="manifest_detector",
                        media_type=manifest_type,
                        confidence=98.0
                    )
                )

            result.success = True

            result.findings[
                "manifest_count"
            ] = len(
                manifests
            )

            result.findings[
                "manifests"
            ] = manifests

            result.findings[
                "hls_count"
            ] = len(
                [
                    item
                    for item in manifests
                    if item["type"] == "hls"
                ]
            )

            result.findings[
                "dash_count"
            ] = len(
                [
                    item
                    for item in manifests
                    if item["type"] == "dash"
                ]
            )

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result