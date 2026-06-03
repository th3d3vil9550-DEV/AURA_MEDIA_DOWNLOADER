from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str = "AURA Media Downloader"
    APP_VERSION: str = "1.0.0"

    DEBUG: bool = False

    BASE_DIR: Path = Path(__file__).resolve().parent.parent

    DOWNLOAD_DIR: Path = BASE_DIR / "downloads"
    REPORT_DIR: Path = BASE_DIR / "reports"
    LOG_DIR: Path = BASE_DIR / "logs"
    FINGERPRINT_DIR: Path = BASE_DIR / "fingerprints"

    DATABASE_URL: str = "sqlite:///./aura_media.db"

    PLAYWRIGHT_HEADLESS: bool = True
    PLAYWRIGHT_TIMEOUT: int = 30000

    MAX_CONCURRENT_DOWNLOADS: int = 5
    MAX_CONCURRENT_SCANS: int = 5

    DEFAULT_USER_AGENT: str = (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/137.0.0.0 Safari/537.36"
    )

    REQUEST_TIMEOUT: int = 60

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )


settings = Settings()

settings.DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)
settings.REPORT_DIR.mkdir(parents=True, exist_ok=True)
settings.LOG_DIR.mkdir(parents=True, exist_ok=True)
settings.FINGERPRINT_DIR.mkdir(parents=True, exist_ok=True)