import json

from database.database import Database


class BaseRepository:
    def __init__(
        self,
        database: Database
    ) -> None:
        self.database = database


class ScanRepository(
    BaseRepository
):
    def save(
        self,
        scan_id: str,
        url: str,
        created_at: str,
        data: dict
    ) -> None:
        self.database.execute(
            """
            INSERT OR REPLACE
            INTO scans (
                scan_id,
                url,
                created_at,
                data
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                scan_id,
                url,
                created_at,
                json.dumps(data)
            )
        )

    def get(
        self,
        scan_id: str
    ) -> dict | None:
        row = self.database.execute(
            """
            SELECT *
            FROM scans
            WHERE scan_id = ?
            """,
            (
                scan_id,
            )
        ).fetchone()

        if not row:
            return None

        return dict(row)


class DownloadRepository(
    BaseRepository
):
    def save(
        self,
        download_id: str,
        media_url: str,
        created_at: str,
        data: dict
    ) -> None:
        self.database.execute(
            """
            INSERT OR REPLACE
            INTO downloads (
                download_id,
                media_url,
                created_at,
                data
            )
            VALUES (?, ?, ?, ?)
            """,
            (
                download_id,
                media_url,
                created_at,
                json.dumps(data)
            )
        )

    def get(
        self,
        download_id: str
    ) -> dict | None:
        row = self.database.execute(
            """
            SELECT *
            FROM downloads
            WHERE download_id = ?
            """,
            (
                download_id,
            )
        ).fetchone()

        if not row:
            return None

        return dict(row)


class EvidenceRepository(
    BaseRepository
):
    def save(
        self,
        evidence_id: str,
        created_at: str,
        data: dict
    ) -> None:
        self.database.execute(
            """
            INSERT OR REPLACE
            INTO evidence (
                evidence_id,
                created_at,
                data
            )
            VALUES (?, ?, ?)
            """,
            (
                evidence_id,
                created_at,
                json.dumps(data)
            )
        )

    def get(
        self,
        evidence_id: str
    ) -> dict | None:
        row = self.database.execute(
            """
            SELECT *
            FROM evidence
            WHERE evidence_id = ?
            """,
            (
                evidence_id,
            )
        ).fetchone()

        if not row:
            return None

        return dict(row)