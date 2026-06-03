from pathlib import Path
from uuid import uuid4

from core.evidence_engine import (
    EvidenceEngine
)

from models.forensic_evidence import (
    ForensicEvidence
)


class EvidenceService:
    def __init__(self) -> None:
        self.engine = (
            EvidenceEngine()
        )

        self.evidence_store = {}

    async def create_evidence(
        self,
        source_url: str,
        evidence_type: str,
        metadata: dict | None = None
    ) -> ForensicEvidence:
        evidence = (
            ForensicEvidence(
                evidence_id=str(
                    uuid4()
                ),
                source_url=source_url,
                evidence_type=
                    evidence_type,
                metadata=
                    metadata or {}
            )
        )

        evidence.add_custody_entry(
            action="created",
            actor="AURA"
        )

        self.evidence_store[
            evidence.evidence_id
        ] = evidence

        return evidence

    async def attach_file(
        self,
        evidence_id: str,
        file_path: str
    ) -> dict:
        evidence = (
            self.evidence_store.get(
                evidence_id
            )
        )

        if not evidence:
            return {
                "error":
                    "Evidence not found"
            }

        path = Path(file_path)

        if not path.exists():
            return {
                "error":
                    "File not found"
            }

        evidence.file_path = (
            str(path)
        )

        evidence.file_size = (
            path.stat().st_size
        )

        evidence.sha256_hash = (
            self.engine
            .generate_sha256(
                str(path)
            )
        )

        evidence.add_custody_entry(
            action=
                "file_attached",
            actor="AURA"
        )

        return {
            "success": True
        }

    async def verify_evidence(
        self,
        evidence_id: str
    ) -> dict:
        evidence = (
            self.evidence_store.get(
                evidence_id
            )
        )

        if not evidence:
            return {
                "verified":
                    False
            }

        evidence.mark_verified()

        evidence.add_custody_entry(
            action="verified",
            actor="AURA"
        )

        return {
            "verified": True
        }

    async def get_evidence(
        self,
        evidence_id: str
    ) -> dict:
        evidence = (
            self.evidence_store.get(
                evidence_id
            )
        )

        if not evidence:
            return {
                "error":
                    "Evidence not found"
            }

        return evidence.to_dict()

    async def delete_evidence(
        self,
        evidence_id: str
    ) -> dict:
        removed = (
            self.evidence_store.pop(
                evidence_id,
                None
            )
        )

        return {
            "deleted":
                removed is not None
        }