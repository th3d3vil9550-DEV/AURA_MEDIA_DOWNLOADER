from datetime import timezone
from datetime import datetime
from typing import Any
import hashlib


class EvidenceEngine:
    def create_evidence_record(
        self,
        *,
        source_url: str,
        evidence_type: str,
        metadata: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        timestamp = datetime.now(
            timezone.utc
        ).isoformat()

        evidence_id = hashlib.sha256(
            f"{source_url}{timestamp}".encode(
                "utf-8"
            )
        ).hexdigest()

        return {
            "evidence_id": evidence_id,
            "source_url": source_url,
            "evidence_type": evidence_type,
            "timestamp": timestamp,
            "metadata": metadata or {}
        }

    def create_media_evidence(
        self,
        *,
        media_url: str,
        content_type: str | None = None,
        headers: dict | None = None,
        size: int | None = None
    ) -> dict[str, Any]:
        return self.create_evidence_record(
            source_url=media_url,
            evidence_type="media",
            metadata={
                "content_type": content_type,
                "headers": headers or {},
                "size": size
            }
        )

    def generate_sha256(
        self,
        file_path: str
    ) -> str:
        sha256 = hashlib.sha256()

        with open(file_path, "rb") as file:
            while True:
                chunk = file.read(
                    1024 * 1024
                )

                if not chunk:
                    break

                sha256.update(chunk)

        return sha256.hexdigest()

    def attach_hash(
        self,
        evidence: dict[str, Any],
        sha256_hash: str
    ) -> dict[str, Any]:
        evidence["sha256"] = sha256_hash
        return evidence

    def build_chain_entry(
        self,
        *,
        action: str,
        actor: str,
        details: dict[str, Any] | None = None
    ) -> dict[str, Any]:
        return {
            "timestamp": datetime.now(
                timezone.utc
            ).isoformat(),
            "action": action,
            "actor": actor,
            "details": details or {}
        }