import json
import re

from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class VariableHunterSkill(BaseSkill):
    name = "VariableHunter"
    priority = 87

    TARGET_VARIABLES = [
        "videoUrl",
        "videoURL",
        "streamUrl",
        "streamURL",
        "mediaUrl",
        "mediaURL",
        "playlistUrl",
        "playlistURL",
        "manifestUrl",
        "manifestURL",
        "sources",
        "source",
        "playerConfig",
        "videoConfig",
        "__INITIAL_STATE__",
        "__NEXT_DATA__"
    ]

    MEDIA_PATTERNS = [
        r'https?://[^\s"\'<>]+\.mp4[^\s"\'<>]*',
        r'https?://[^\s"\'<>]+\.m3u8[^\s"\'<>]*',
        r'https?://[^\s"\'<>]+\.mpd[^\s"\'<>]*',
        r'https?://[^\s"\'<>]+\.webm[^\s"\'<>]*',
        r'https?://[^\s"\'<>]+\.m4a[^\s"\'<>]*',
    ]

    async def run(
        self,
        *,
        url: str,
        browser_context: dict
    ) -> SkillResult:
        result = self.create_result()

        page = browser_context.get("page")

        if not page:
            result.success = False
            return result

        try:
            findings = await page.evaluate(
                """
                (targets) => {
                    const results = [];

                    targets.forEach(name => {
                        try {
                            const value = window[name];

                            if (
                                value !== undefined &&
                                value !== null
                            ) {
                                results.push({
                                    variable: name,
                                    type: typeof value,
                                    value: JSON.stringify(
                                        value
                                    ).slice(0, 10000)
                                });
                            }
                        } catch (e) {}
                    });

                    return results;
                }
                """,
                self.TARGET_VARIABLES
            )

            discovered_urls = set()

            for finding in findings:
                content = finding.get("value", "")

                # FIX: extract actual media URLs from variable content
                # instead of adding the page URL as a placeholder
                for pattern in self.MEDIA_PATTERNS:
                    matches = re.findall(
                        pattern,
                        content,
                        re.IGNORECASE
                    )

                    for match in matches:
                        # clean up JSON escaping
                        clean_url = match.replace(
                            "\\u002F", "/"
                        ).replace("\\/", "/")

                        if clean_url in discovered_urls:
                            continue

                        discovered_urls.add(clean_url)

                        media_type = self._infer_type(
                            clean_url
                        )

                        result.media_assets.append(
                            MediaAsset(
                                url=clean_url,
                                source="variable_hunter",
                                media_type=media_type,
                                confidence=80.0
                            )
                        )

            result.success = True

            result.findings[
                "variables_found"
            ] = len(findings)

            result.findings[
                "media_urls_extracted"
            ] = len(discovered_urls)

            result.findings[
                "variables"
            ] = findings

        except Exception as exc:
            result.success = False
            result.errors.append(str(exc))

        return result

    def _infer_type(self, url: str) -> str:
        url_lower = url.lower()
        if ".m3u8" in url_lower:
            return "hls"
        if ".mpd" in url_lower:
            return "dash"
        if ".mp4" in url_lower:
            return "mp4"
        if ".webm" in url_lower:
            return "webm"
        if ".m4a" in url_lower or ".aac" in url_lower:
            return "audio"
        return "unknown"
