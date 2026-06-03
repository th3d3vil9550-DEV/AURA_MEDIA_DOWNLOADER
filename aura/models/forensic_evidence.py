from dataclasses import dataclass
from dataclasses import field
from datetime import timezone
from datetime import datetime


@dataclass
class ForensicEvidence:
    evidence_id: str

    source_url: str

    evidence_type: str

    timestamp: str = field(
        default_factory=lambda: (
            datetime.now(timezone.utc).isoformat()
        )
    )

    sha256_hash: str | None = None

    file_path: str | None = None

    file_size: int | None = None

    content_type: str | None = None

    metadata: dict = field(
        default_factory=dict
    )

    chain_of_custody: list[dict] = field(
        default_factory=list
    )

    verified: bool = False

    def add_custody_entry(
        self,
        action: str,
        actor: str,
        details: dict | None = None
    ) -> None:
        self.chain_of_custody.append(
            {
                "timestamp": datetime.now(
                    timezone.utc
                ).isoformat(),
                "action": action,
                "actor": actor,
                "details": details or {}
            }
        )

    def set_hash(
        self,
        sha256_hash: str
    ) -> None:
        self.sha256_hash = sha256_hash

    def mark_verified(
        self
    ) -> None:
        self.verified = True

    def to_dict(
        self
    ) -> dict:
        return {
            "evidence_id": self.evidence_id,
            "source_url": self.source_url,
            "evidence_type": self.evidence_type,
            "timestamp": self.timestamp,
            "sha256_hash": self.sha256_hash,
            "file_path": self.file_path,
            "file_size": self.file_size,
            "content_type": self.content_type,
            "metadata": self.metadata,
            "chain_of_custody":
                self.chain_of_custody,
            "verified": self.verified
        }