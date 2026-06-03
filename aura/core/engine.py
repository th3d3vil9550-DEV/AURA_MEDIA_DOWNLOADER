import asyncio
from typing import Any

from app.logging_config import get_logger

from core.skill_manager import SkillManager
from models.scan_result import ScanResult


logger = get_logger(__name__)


class AuraEngine:
    def __init__(self) -> None:
        self.skill_manager = SkillManager()

    async def analyze(
        self,
        url: str,
        browser_context: dict[str, Any]
    ) -> ScanResult:
        logger.info("Starting analysis: %s", url)

        scan_result = ScanResult(
            url=url
        )

        skills = self.skill_manager.get_enabled_skills()

        tasks = [
            skill.run(
                url=url,
                browser_context=browser_context
            )
            for skill in skills
        ]

        results = await asyncio.gather(
            *tasks,
            return_exceptions=True
        )

        for result in results:
            if isinstance(result, Exception):
                logger.exception(
                    "Skill execution failed",
                    exc_info=result
                )
                continue

            scan_result.skill_results.append(result)

            for media in result.media_assets:
                scan_result.add_media(media)

        scan_result.calculate_confidence()
        scan_result.calculate_statistics()

        logger.info(
            "Analysis completed. Media Found: %s",
            len(scan_result.media_assets)
        )

        return scan_result

    async def analyze_with_selected_skills(
        self,
        url: str,
        browser_context: dict[str, Any],
        skill_names: list[str]
    ) -> ScanResult:
        logger.info(
            "Running selected skills: %s",
            skill_names
        )

        scan_result = ScanResult(
            url=url
        )

        skills = self.skill_manager.get_skills_by_name(
            skill_names
        )

        tasks = [
            skill.run(
                url=url,
                browser_context=browser_context
            )
            for skill in skills
        ]

        results = await asyncio.gather(
            *tasks,
            return_exceptions=True
        )

        for result in results:
            if isinstance(result, Exception):
                continue

            scan_result.skill_results.append(result)

            for media in result.media_assets:
                scan_result.add_media(media)

        scan_result.calculate_confidence()
        scan_result.calculate_statistics()

        return scan_result

    async def shutdown(self) -> None:
        logger.info(
            "Shutting down AURA Engine"
        )