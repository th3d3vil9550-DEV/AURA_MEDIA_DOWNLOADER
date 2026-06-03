from skills.dom_analysis import (
    DOMAnalysisSkill
)
from skills.ui_tree_analysis import (
    UITreeAnalysisSkill
)
from skills.iframe_analysis import (
    IframeAnalysisSkill
)
from skills.shadow_dom_analysis import (
    ShadowDOMAnalysisSkill
)
from skills.network_analysis import (
    NetworkAnalysisSkill
)
from skills.player_fingerprint import (
    PlayerFingerprintSkill
)
from skills.javascript_runtime import (
    JavaScriptRuntimeSkill
)
from skills.variable_hunter import (
    VariableHunterSkill
)
from skills.websocket_analysis import (
    WebSocketAnalysisSkill
)
from skills.blob_analysis import (
    BlobAnalysisSkill
)
from skills.mse_analysis import (
    MSEAnalysisSkill
)
from skills.api_discovery import (
    APIDiscoverySkill
)
from skills.source_detector import (
    SourceDetectorSkill
)
from skills.manifest_detector import (
    ManifestDetectorSkill
)
from skills.stream_classifier import (
    StreamClassifierSkill
)
from skills.metadata_extractor import (
    MetadataExtractorSkill
)


class SkillRegistry:
    def __init__(
        self
    ) -> None:
        self.skills = []

    def initialize(
        self
    ) -> None:
        self.skills = [
            NetworkAnalysisSkill(),
            ManifestDetectorSkill(),
            SourceDetectorSkill(),
            StreamClassifierSkill(),
            MSEAnalysisSkill(),
            PlayerFingerprintSkill(),
            APIDiscoverySkill(),
            VariableHunterSkill(),
            JavaScriptRuntimeSkill(),
            ShadowDOMAnalysisSkill(),
            IframeAnalysisSkill(),
            DOMAnalysisSkill(),
            UITreeAnalysisSkill(),
            WebSocketAnalysisSkill(),
            BlobAnalysisSkill(),
            MetadataExtractorSkill()
        ]

        self.skills.sort(
            key=lambda skill:
            skill.priority,
            reverse=True
        )

    def get_all(
        self
    ) -> list:
        return self.skills

    def register(
        self,
        skill
    ) -> None:
        self.skills.append(
            skill
        )

        self.skills.sort(
            key=lambda item:
            item.priority,
            reverse=True
        )

    def count(
        self
    ) -> int:
        return len(
            self.skills
        )