from dataclasses import dataclass
from dataclasses import field

from models.media_asset import MediaAsset
from models.skill_result import SkillResult


@dataclass
class ScanResult:
    url: str

    title: str | None = None

    confidence: float = 0.0

    media_assets: list[MediaAsset] = field(
        default_factory=list
    )

    skill_results: list[SkillResult] = field(
        default_factory=list
    )

    statistics: dict = field(
        default_factory=dict
    )

    metadata: dict = field(
        default_factory=dict
    )

    def add_media(
        self,
        media: MediaAsset
    ) -> None:
        self.media_assets.append(
            media
        )

    def add_skill_result(
        self,
        result: SkillResult
    ) -> None:
        self.skill_results.append(
            result
        )

    def calculate_confidence(
        self
    ) -> None:
        if not self.media_assets:
            self.confidence = 0.0
            return

        self.confidence = round(
            sum(
                media.confidence
                for media in self.media_assets
            )
            /
            len(self.media_assets),
            2
        )

    def calculate_statistics(
        self
    ) -> None:
        self.statistics = {
            "media_count": len(
                self.media_assets
            ),
            "skill_count": len(
                self.skill_results
            ),
            "successful_skills": len(
                [
                    result
                    for result in self.skill_results
                    if result.success
                ]
            )
        }

    def to_dict(
        self
    ) -> dict:
        return {
            "url": self.url,
            "title": self.title,
            "confidence": self.confidence,
            "media_assets": [
                media.to_dict()
                for media in self.media_assets
            ],
            "skill_results": [
                result.to_dict()
                for result in self.skill_results
            ],
            "statistics": self.statistics,
            "metadata": self.metadata
        }