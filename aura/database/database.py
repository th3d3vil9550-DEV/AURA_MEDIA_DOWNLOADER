import sqlite3
from pathlib import Path

from app.logging_config import get_logger


logger = get_logger(__name__)


class Database:
    def __init__(self, db_url: str = "sqlite:///./aura_media.db") -> None:
        # Extract file path from sqlite URL
        db_path = db_url.replace("sqlite:///", "")
        self.db_path = Path(db_path).resolve()
        self._connection: sqlite3.Connection | None = None

    def connect(self) -> None:
        self._connection = sqlite3.connect(
            str(self.db_path),
            check_same_thread=False
        )
        self._connection.row_factory = sqlite3.Row
        self._initialize_schema()
        logger.info("Database connected: %s", self.db_path)

    def _initialize_schema(self) -> None:
        self._connection.executescript("""
            CREATE TABLE IF NOT EXISTS scans (
                scan_id TEXT PRIMARY KEY,
                url TEXT NOT NULL,
                created_at TEXT NOT NULL,
                data TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS downloads (
                download_id TEXT PRIMARY KEY,
                media_url TEXT NOT NULL,
                created_at TEXT NOT NULL,
                data TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS evidence (
                evidence_id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                data TEXT NOT NULL
            );
        """)
        self._connection.commit()

    def execute(
        self,
        query: str,
        params: tuple = ()
    ) -> sqlite3.Cursor:
        if not self._connection:
            self.connect()
        cursor = self._connection.execute(query, params)
        self._connection.commit()
        return cursor

    def close(self) -> None:
        if self._connection:
            self._connection.close()
            self._connection = None
            logger.info("Database connection closed")

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, *args):
        self.close()
