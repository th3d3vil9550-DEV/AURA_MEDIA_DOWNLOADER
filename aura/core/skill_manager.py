from skills.dom_analysis import DOMAnalysisSkill
from skills.ui_tree_analysis import UITreeAnalysisSkill
from skills.iframe_analysis import IframeAnalysisSkill
from skills.network_analysis import NetworkAnalysisSkill
from skills.player_fingerprint import PlayerFingerprintSkill


class SkillManager:
    def __init__(self) -> None:
        self.skills = [
            NetworkAnalysisSkill(),
            DOMAnalysisSkill(),
            UITreeAnalysisSkill(),
            IframeAnalysisSkill(),
            PlayerFingerprintSkill()
        ]

    def get_enabled_skills(self):
        return [
            skill
            for skill in self.skills
            if getattr(skill, "enabled", True)
        ]

    def get_skills_by_name(
        self,
        skill_names: list[str]
    ):
        skill_names = {
            name.lower()
            for name in skill_names
        }

        return [
            skill
            for skill in self.skills
            if skill.name.lower() in skill_names
        ]

    def register_skill(
        self,
        skill
    ) -> None:
        self.skills.append(skill)

    def unregister_skill(
        self,
        skill_name: str
    ) -> bool:
        original_count = len(self.skills)

        self.skills = [
            skill
            for skill in self.skills
            if skill.name.lower() != skill_name.lower()
        ]

        return len(self.skills) != original_count

    def get_skill(
        self,
        skill_name: str
    ):
        for skill in self.skills:
            if skill.name.lower() == skill_name.lower():
                return skill

        return None

    def list_skills(self):
        return [
            {
                "name": skill.name,
                "enabled": getattr(
                    skill,
                    "enabled",
                    True
                ),
                "priority": getattr(
                    skill,
                    "priority",
                    0
                )
            }
            for skill in self.skills
        ]