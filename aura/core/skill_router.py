from typing import Any

from app.logging_config import get_logger


logger = get_logger(__name__)


class SkillRouter:
    def __init__(self) -> None:
        self.default_skill_order = [
            "NetworkAnalysis",
            "DOMAnalysis",
            "UITreeAnalysis",
            "IframeAnalysis",
            "PlayerFingerprint"
        ]

    def route(
        self,
        url: str,
        website_profile: dict[str, Any] | None = None
    ) -> list[str]:
        if not website_profile:
            return self.default_skill_order.copy()

        selected_skills = []

        if website_profile.get("contains_iframes"):
            selected_skills.append(
                "IframeAnalysis"
            )

        if website_profile.get("video_player_detected"):
            selected_skills.append(
                "PlayerFingerprint"
            )

        if website_profile.get("network_media_detected"):
            selected_skills.append(
                "NetworkAnalysis"
            )

        if website_profile.get("dynamic_ui"):
            selected_skills.append(
                "UITreeAnalysis"
            )

        selected_skills.extend(
            [
                skill
                for skill in self.default_skill_order
                if skill not in selected_skills
            ]
        )

        logger.info(
            "Selected skills for %s: %s",
            url,
            selected_skills
        )

        return selected_skills

    def prioritize(
        self,
        skill_names: list[str]
    ) -> list[str]:
        ordered = []

        for skill in self.default_skill_order:
            if skill in skill_names:
                ordered.append(skill)

        for skill in skill_names:
            if skill not in ordered:
                ordered.append(skill)

        return ordered
    