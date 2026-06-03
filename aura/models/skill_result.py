from dataclasses import dataclass
from dataclasses import field

from models.media_asset import MediaAsset


@dataclass
class SkillResult:
    skill_name: str

    success: bool = False

    confidence: float = 0.0

    execution_time: float = 0.0

    media_assets: list[MediaAsset] = field(
        default_factory=list
    )

    findings: dict = field(
        default_factory=dict
    )

    errors: list[str] = field(
        default_factory=list
    )

    warnings: list[str] = field(
        default_factory=list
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

    def add_error(
        self,
        error: str
    ) -> None:
        self.errors.append(
            error
        )

    def add_warning(
        self,
        warning: str
    ) -> None:
        self.warnings.append(
            warning
        )

    def to_dict(
        self
    ) -> dict:
        return {
            "skill_name": self.skill_name,
            "success": self.success,
            "confidence": self.confidence,
            "execution_time": self.execution_time,
            "media_assets": [
                media.to_dict()
                for media in self.media_assets
            ],
            "findings": self.findings,
            "errors": self.errors,
            "warnings": self.warnings,
            "metadata": self.metadata
        }