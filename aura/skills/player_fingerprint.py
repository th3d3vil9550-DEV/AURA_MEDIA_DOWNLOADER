from skills.base_skill import BaseSkill

from models.skill_result import SkillResult


class PlayerFingerprintSkill(BaseSkill):
    name = "PlayerFingerprint"
    priority = 95

    PLAYER_SIGNATURES = {
        "videojs": "Video.js",
        "jwplayer": "JW Player",
        "hls.js": "HLS.js",
        "shaka": "Shaka Player",
        "dashjs": "Dash.js",
        "plyr": "Plyr",
        "clappr": "Clappr",
        "mediaelement": "MediaElement.js"
    }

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
            html = await page.content()

            detected_players = []

            html_lower = html.lower()

            for signature, player_name in (
                self.PLAYER_SIGNATURES.items()
            ):
                if signature in html_lower:
                    detected_players.append(
                        player_name
                    )

            runtime_detection = (
                await page.evaluate(
                    """
                    () => {
                        const detected = [];

                        try {
                            if (window.videojs)
                                detected.push("Video.js");
                        } catch(e){}

                        try {
                            if (window.jwplayer)
                                detected.push("JW Player");
                        } catch(e){}

                        try {
                            if (window.Hls)
                                detected.push("HLS.js");
                        } catch(e){}

                        try {
                            if (window.shaka)
                                detected.push("Shaka Player");
                        } catch(e){}

                        try {
                            if (window.dashjs)
                                detected.push("Dash.js");
                        } catch(e){}

                        return detected;
                    }
                    """
                )
            )

            for player in runtime_detection:
                if player not in detected_players:
                    detected_players.append(
                        player
                    )

            result.success = True

            result.findings[
                "players_detected"
            ] = detected_players

            result.findings[
                "player_count"
            ] = len(
                detected_players
            )

            result.findings[
                "has_player"
            ] = (
                len(
                    detected_players
                ) > 0
            )

        except Exception as exc:
            result.success = False
            result.errors.append(
                str(exc)
            )

        return result