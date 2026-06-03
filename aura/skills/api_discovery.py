from skills.base_skill import BaseSkill

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


class APIDiscoverySkill(BaseSkill):
    name = "APIDiscovery"
    priority = 89

    API_KEYWORDS = [
        "/api/",
        "/graphql",
        "/v1/",
        "/v2/",
        "/video",
        "/media",
        "/stream",
        "/playlist",
        "/manifest"
    ]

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
            requests = (
                network_monitor.get_requests()
            )

            discovered_apis = []

            for request in requests:
                request_url = request.get(
                    "url",
                    ""
                )

                matches = [
                    keyword
                    for keyword in self.API_KEYWORDS
                    if keyword.lower()
                    in request_url.lower()
                ]

                if not matches:
                    continue

                discovered_apis.append(
                    {
                        "url": request_url,
                        "matches": matches,
                        "method": request.get(
                            "method"
                        )
                    }
                )

                if any(
                    keyword in request_url.lower()
                    for keyword in [
                        "/video",
                        "/media",
                        "/stream",
                        "/playlist",
                        "/manifest"
                    ]
                ):
                    result.media_assets.append(
                        MediaAsset(
                            url=request_url,
                            source="api_discovery",
                            media_type="api",
                            confidence=75.0
                        )
                    )

            result.success = True

            result.findings[
                "apis_discovered"
            ] = len(
                discovered_apis
            )

            result.findings[
                "api_endpoints"
            ] = discovered_apis

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result