from dataclasses import dataclass
from dataclasses import field


@dataclass
class WebsiteProfile:
    url: str

    domain: str

    signature: str = ""

    framework: str | None = None

    player: str | None = None

    contains_iframes: bool = False

    contains_video: bool = False

    contains_audio: bool = False

    uses_hls: bool = False

    uses_dash: bool = False

    uses_mse: bool = False

    uses_blob_urls: bool = False

    uses_websockets: bool = False

    dynamic_ui: bool = False

    confidence: float = 0.0

    metadata: dict = field(
        default_factory=dict
    )

    successful_skills: list[str] = field(
        default_factory=list
    )

    failed_skills: list[str] = field(
        default_factory=list
    )

    def add_successful_skill(
        self,
        skill_name: str
    ) -> None:
        if skill_name not in self.successful_skills:
            self.successful_skills.append(
                skill_name
            )

    def add_failed_skill(
        self,
        skill_name: str
    ) -> None:
        if skill_name not in self.failed_skills:
            self.failed_skills.append(
                skill_name
            )

    def to_dict(
        self
    ) -> dict:
        return {
            "url": self.url,
            "domain": self.domain,
            "signature": self.signature,
            "framework": self.framework,
            "player": self.player,
            "contains_iframes": self.contains_iframes,
            "contains_video": self.contains_video,
            "contains_audio": self.contains_audio,
            "uses_hls": self.uses_hls,
            "uses_dash": self.uses_dash,
            "uses_mse": self.uses_mse,
            "uses_blob_urls": self.uses_blob_urls,
            "uses_websockets": self.uses_websockets,
            "dynamic_ui": self.dynamic_ui,
            "confidence": self.confidence,
            "metadata": self.metadata,
            "successful_skills": self.successful_skills,
            "failed_skills": self.failed_skills
        }