from abc import ABC
from abc import abstractmethod

from models.skill_result import SkillResult


class BaseSkill(ABC):
    name: str = "BaseSkill"
    priority: int = 0
    enabled: bool = True

    @abstractmethod
    async def run(
        self,
        *,
        url: str,
        browser_context: dict
    ) -> SkillResult:
        raise NotImplementedError

    def create_result(
        self
    ) -> SkillResult:
        return SkillResult(
            skill_name=self.name
        )

    def supports(
        self,
        website_profile: dict | None = None
    ) -> bool:
        return True

    def configure(
        self,
        **kwargs
    ) -> None:
        for key, value in kwargs.items():
            setattr(
                self,
                key,
                value
            )