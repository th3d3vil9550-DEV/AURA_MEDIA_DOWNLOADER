from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.logging_config import setup_logging, get_logger

logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    from browser.browser_manager import BrowserManager
    from database.database import Database
    from app.config import settings

    setup_logging()

    logger.info("=" * 40)
    logger.info("AURA Media Downloader Starting...")
    logger.info("=" * 40)

    browser_manager = BrowserManager()
    await browser_manager.start()

    database = Database(settings.DATABASE_URL)
    database.connect()

    app.state.browser_manager = browser_manager
    app.state.database = database
    app.state.scan_tasks = {}
    app.state.download_tasks = {}

    logger.info("Browser engine ready")
    logger.info("Database ready")
    logger.info("AURA running at http://localhost:8000")

    try:
        yield
    finally:
        logger.info("AURA shutting down...")
        await browser_manager.stop()
        database.close()
        app.state.scan_tasks.clear()
        app.state.download_tasks.clear()
